#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_BMP280.h>
#include <BLEDevice.h>
#include "DeviceProfile.h"
#include "LD2460.h"
TrackReport2460 tracking2460;
DeviceProfile profile{};
float lux = NAN;
uint32_t luxAt = 0;
bool lightInstalled = false;
Adafruit_BMP280 bmp;
uint8_t bmpAddress = 0;
float roomC = NAN, roomRH = NAN, pressureHpa = NAN;
uint32_t ahtAt = 0, bmpAt = 0;
void findBarometer() {
  for (uint8_t address : {0x76, 0x77}) {
    if (bmp.begin(address)) {
      bmpAddress = address;
      bmp.setSampling(Adafruit_BMP280::MODE_FORCED, Adafruit_BMP280::SAMPLING_X1,
                      Adafruit_BMP280::SAMPLING_X4, Adafruit_BMP280::FILTER_OFF);
      return;
    }
  }
}

bool sendI2c(uint8_t addr, const uint8_t *bytes, size_t length) {
  Wire.beginTransmission(addr);
  Wire.write(bytes, length);
  return Wire.endTransmission() == 0;
}

void sampleEnvironment() {
  uint8_t sample[7];
  const uint8_t trigger[] = {0xac, 0x33, 0x00};
  if (sendI2c(0x38, trigger, sizeof(trigger))) {
    delay(85);
    if (Wire.requestFrom(0x38, 7) == 7) {
      Wire.readBytes(sample, sizeof(sample));
      uint8_t crc = 0xff;
      for (uint8_t i = 0; i < 6; i++) {
        crc ^= sample[i];
        for (int bit = 0; bit < 8; bit++) crc = (crc & 0x80) ? (crc << 1) ^ 0x31 : crc << 1;
      }
      if (!(sample[0] & 0x80) && crc == sample[6]) {
        uint32_t rh = (uint32_t(sample[1]) << 12) | (sample[2] << 4) | (sample[3] >> 4);
        uint32_t t = (uint32_t(sample[3] & 15) << 16) | (sample[4] << 8) | sample[5];
        roomRH = rh * 100.0 / 1048576.0;
        roomC = t * 200.0 / 1048576.0 - 50.0;
        ahtAt = millis();


      }
    }
  }
  if (!bmpAddress) findBarometer();
  if (bmpAddress && bmp.takeForcedMeasurement()) {
    float hpa = bmp.readPressure() / 100.0f;
    if (isfinite(hpa) && hpa >= 300 && hpa <= 1100) {
      pressureHpa = hpa;
      bmpAt = millis();

    }
  }
  if (lightInstalled && Wire.requestFrom(0x23, 2) == 2) {
    uint16_t raw = uint16_t(Wire.read()) << 8;
    raw |= Wire.read();
    lux = raw / 1.2f; luxAt = millis();
  }
}

uint32_t lastTarget;
bool tracked;
void readTargets() {
  static uint8_t frame[30];
  static unsigned used;
  const uint8_t sync[] = {0xaa, 0xff, 3, 0};
  while (Serial1.available()) {
    uint8_t b = Serial1.read();
    if (profile.hardware & 1) {
      if (tracking2460.feed(b)) { tracked = tracking2460.count > 0; lastTarget = millis(); }
      continue;
    }
    if (used < 4 && b != sync[used]) { used = b == sync[0] ? 1 : 0; continue; }
    frame[used++] = b;
    if (used < sizeof(frame)) continue;
    used = 0;
    if (frame[28] != 0x55 || frame[29] != 0xcc) continue;
    tracked = false;
    for (int i = 4; i < 28; i += 8)
      tracked |= frame[i] || (frame[i+1] & 0x7f) || frame[i+2] || (frame[i+3] & 0x7f);
    lastTarget = millis();
  }
}

void advertise(bool occupied) {
  static uint8_t seq;
  uint8_t payload[24] = {0x40, 0x00, ++seq};
  size_t n = 3;
  auto put = [&](uint8_t field, int32_t value, int bytes) {
    payload[n++] = field;
    for (int i = 0; i < bytes; ++i) payload[n++] = uint32_t(value) >> (8*i);
  };
  if (ahtAt && millis()-ahtAt < 15000) {
    put(0x02, lroundf(roomC*100), 2);
    put(0x03, lroundf(roomRH*100), 2);
  }
  if (bmpAt && millis()-bmpAt < 15000) put(0x04, lroundf(pressureHpa*100), 3);
  if (luxAt && millis()-luxAt < 15000) put(0x05, lroundf(lux*100), 3);
  if (profile.hardware & 2) put(0x21, digitalRead(21), 1);
  put(0x23, occupied, 1);
  BLEAdvertisementData data;
  data.setFlags(6);
  data.setServiceData(BLEUUID(uint16_t(0xfcd2)), String((char *)payload, n));
  auto *adv = BLEDevice::getAdvertising();
  adv->stop();
  adv->setAdvertisementData(data);
  adv->start();
}

void setup() {
  Serial.begin(115200);
  if (!readProfile(profile) || profile.mode != 3) return;
  pinMode(1, INPUT_PULLDOWN);
  if(profile.hardware & 2) pinMode(21, INPUT_PULLDOWN);
  if (!(profile.hardware & 4)) Serial1.begin(profile.hardware & 1 ? 115200 : 256000, SERIAL_8N1, 17, 16);
  Wire.begin(22, 23);
  uint8_t continuous = 0x10;
  lightInstalled = sendI2c(0x23, &continuous, 1);
  uint8_t aht[] = {0xbe,8,0};
  sendI2c(0x38, aht, sizeof(aht));
  BLEDevice::init(profile.name);
  BLEAdvertisementData scan;
  scan.setName(profile.name);
  BLEDevice::getAdvertising()->setScanResponse(true);
  BLEDevice::getAdvertising()->setScanResponseData(scan);
}
void loop() {
  static uint32_t sampled, sent;
  static bool previous, prevPir;
  if (profile.mode != 3 || !BLEDevice::getInitialized()) { delay(50); return; }
  if (!(profile.hardware & 4)) readTargets();
  if (!sampled || millis()-sampled >= 5000) { sampled = millis(); sampleEnvironment(); }
  bool occupied = (tracked && millis()-lastTarget < 1500) || (!(profile.hardware & 8) && digitalRead(1)) || ((profile.hardware & 12) == 12 && digitalRead(21));
  bool pir = (profile.hardware & 2) && digitalRead(21);
  if (!sent || prevPir != pir || previous != occupied || millis()-sent >= 2500) {
    sent = millis(); prevPir = pir; previous = occupied; advertise(occupied);
  }
  delay(2);
}
