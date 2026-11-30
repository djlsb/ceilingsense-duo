#include <Arduino.h>
#include <Matter.h>
#include <Preferences.h>
#include <Adafruit_BMP280.h>
#include <Wire.h>
#include <esp_ota_ops.h>
#include <esp_mac.h>
#include <esp_wifi.h>
#include <esp_openthread.h>
#include <openthread/thread.h>
#include <openthread/link.h>
#include <openthread/ip6.h>
#include <app/server/Server.h>
#include <platform/ThreadStackManager.h>
#include <lib/support/BytesToHex.h>
#include "DeviceProfile.h"
#include "LD2460.h"
TrackReport2460 tracking2460;
DeviceProfile profile{};

#if !CONFIG_ENABLE_MATTER_OVER_THREAD || !CONFIG_ENABLE_CHIPOBLE
#error Build with the ESP32-C6 Matter-over-Thread and BLE commissioning libraries
#endif

class HallwayIlluminance : public MatterEndPoint {
public:
  bool begin() {
    esp_matter::endpoint::light_sensor::config_t config;
    config.illuminance_measurement.measured_value = nullptr;
    auto *ep = esp_matter::endpoint::light_sensor::create(esp_matter::node::get(), &config, ENDPOINT_FLAG_NONE, this);
    if (!ep) return false;
    setEndPointId(esp_matter::endpoint::get_id(ep));
    return true;
  }
  bool attributeChangeCB(uint16_t, uint32_t, uint32_t, esp_matter_attr_val_t *) override { return true; }
  void publish(float lux) {
    namespace LuxCluster = chip::app::Clusters::IlluminanceMeasurement;
    uint16_t encoded = lux < 1 ? 0 : (uint16_t) constrain(lroundf(10000 * log10f(lux)) + 1, 1L, 65534L);
    esp_matter_attr_val_t value = esp_matter_nullable_uint16(encoded);
    updateAttributeVal(LuxCluster::Id, LuxCluster::Attributes::MeasuredValue::Id, &value);
  }
};

class HallwayPressure : public MatterEndPoint {
public:
  bool begin() {
    esp_matter::endpoint::pressure_sensor::config_t config;
    auto *ep = esp_matter::endpoint::pressure_sensor::create(esp_matter::node::get(), &config, ENDPOINT_FLAG_NONE, this);
    if (!ep) return false;
    setEndPointId(esp_matter::endpoint::get_id(ep));
    return true;
  }
  bool attributeChangeCB(uint16_t, uint32_t, uint32_t, esp_matter_attr_val_t *) override { return true; }
  void publish(float hpa) {
    namespace Pressure = chip::app::Clusters::PressureMeasurement;
    // Matter measured value is kPa times 10, numerically equal to hPa.
    auto value = esp_matter_nullable_int16(nullable<int16_t>((int16_t)lroundf(hpa)));
    updateAttributeVal(Pressure::Id, Pressure::Attributes::MeasuredValue::Id, &value);
  }
};

HallwayPressure pressure;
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

MatterOccupancySensor entrance, pirMotion;
MatterTemperatureSensor temperature;
MatterHumiditySensor humidity;
HallwayIlluminance light;
Preferences settings;
struct Rect { int x1, y1, x2, y2; };
Rect zone{-6000, 0, 6000, 6000};

// D1 is the optional 3.3 V OUT signal from the LD2410C.
constexpr int presencePin = 1;
constexpr uint32_t radarFreshMs = 1500;
constexpr uint32_t stationaryHoldMs = 90000;
bool hadZoneFix = false;
bool latestFixInside = false;
bool lightInstalled = false;
uint32_t lastFrameAt = 0;
uint32_t lastInsideAt = 0;
bool streamTargets = false;
bool endpointsReady = false;
uint32_t lastTargetReport;

#include "RadarHardware.h"
#include "RadarCalibration.h"

int decodeMm(const uint8_t *bytes) {
  int value = bytes[0] + ((bytes[1] & 0x7f) << 8);
  return bytes[1] & 0x80 ? value : -value;
}

void readRadar() {
  static uint8_t frame[30];
  static size_t used = 0;
  static const uint8_t header[] = {0xaa, 0xff, 0x03, 0x00};
  while (Serial1.available()) {
    uint8_t next = Serial1.read();
    if (profile.hardware & 1) {
      if (!tracking2460.feed(next)) continue;
      Calibration::count = tracking2460.count;
      latestFixInside = false;
      for (int i=0; i<Calibration::count; ++i) {
        int x=tracking2460.xy[i][0], y=tracking2460.xy[i][1];
        Calibration::points[i][0]=x; Calibration::points[i][1]=y;
        latestFixInside |= x>=zone.x1 && x<=zone.x2 && y>=zone.y1 && y<=zone.y2;
      }
      lastFrameAt = millis();
      if (latestFixInside) { lastInsideAt=lastFrameAt; hadZoneFix=true; }
      continue;
    }
    if (used < sizeof(header) && next != header[used]) {
      used = (next == header[0]) ? 1 : 0;
      if (used) frame[0] = next;
      continue;
    }
    frame[used++] = next;
    if (used != sizeof(frame)) continue;
    used = 0;
    if (frame[28] != 0x55 || frame[29] != 0xcc) continue;
    memcpy(RadarHardware::trackingFrame, frame+4, 24);
    bool inside = false;
    Calibration::count = 0;
    bool print = streamTargets && millis() - lastTargetReport >= 500;
    if (print) Serial.print("Targets (mm):");
    for (int offset = 4; offset < 28; offset += 8) {
      int x = decodeMm(frame + offset);
      int y = decodeMm(frame + offset + 2);
      if (x == 0 && y == 0) continue;
      Calibration::points[Calibration::count][0] = x;
      Calibration::points[Calibration::count++][1] = y;
      if (print) Serial.printf(" (%d,%d)", x, y);
      if (x >= zone.x1 && x <= zone.x2 && y >= zone.y1 && y <= zone.y2) inside = true;
    }
    if (print) { Serial.println(); lastTargetReport = millis(); }
    lastFrameAt = millis();
    latestFixInside = inside;
    if (inside) {
      lastInsideAt = lastFrameAt;
      hadZoneFix = true;
    }
  }
}

void updatePresence() {
  const uint32_t now = millis();
  if (now - lastInsideAt >= stationaryHoldMs) hadZoneFix = false;
  const bool tracked = hadZoneFix && latestFixInside && now - lastFrameAt < radarFreshMs;
  const bool held = hadZoneFix && RadarHardware::occupied();
  if (!tracked && !held) hadZoneFix = false;
  bool standalone = (profile.hardware & 4) && !(profile.hardware & 8) && RadarHardware::occupied();
  bool pirOnly = (profile.hardware & 12) == 12 && digitalRead(21);
  entrance.setOccupancy(tracked || held || standalone || pirOnly);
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
        humidity.setHumidity(roomRH);
        temperature.setTemperature(roomC);
      }
    }
  }
  if (!bmpAddress) findBarometer();
  if (bmpAddress && bmp.takeForcedMeasurement()) {
    float hpa = bmp.readPressure() / 100.0f;
    if (isfinite(hpa) && hpa >= 300 && hpa <= 1100) {
      pressureHpa = hpa;
      bmpAt = millis();
      pressure.publish(hpa);
    }
  }
  if (lightInstalled && Wire.requestFrom(0x23, 2) == 2) {
    uint16_t raw = uint16_t(Wire.read()) << 8;
    raw |= Wire.read();
    light.publish(raw / 1.2f);
  }
}

// Local USB onboarding for this bench unit. Secrets are never printed.
void provisionThread(const char *hex) {
  if (Matter.isDeviceCommissioned()) {
    Serial.println("Existing fabric; dataset preserved");
    return;
  }
  uint8_t dataset[254];
  size_t chars = strlen(hex);
  if (!chars || chars % 2 || chars / 2 > sizeof(dataset) ||
      chip::Encoding::HexToBytes(hex, chars, dataset, sizeof(dataset)) != chars / 2) {
    Serial.println("Invalid dataset");
    return;
  }
  auto &mgr = chip::DeviceLayer::ThreadStackMgr();
  chip::DeviceLayer::PlatformMgr().LockChipStack();
  CHIP_ERROR result = mgr.SetThreadProvision(chip::ByteSpan(dataset, chars / 2));
  if (result == CHIP_NO_ERROR) result = mgr.SetThreadEnabled(true);
  chip::DeviceLayer::PlatformMgr().UnlockChipStack();
  explicit_bzero(dataset, sizeof(dataset));
  Serial.printf("Thread provisioning result=%ld\n", (long)result.AsInteger());
}

void openNetworkWindow(intptr_t) {
  auto &manager = chip::Server::GetInstance().GetCommissioningWindowManager();
  CHIP_ERROR result = CHIP_NO_ERROR;
  if (!manager.IsCommissioningWindowOpen()) {
    result = manager.OpenBasicCommissioningWindow(chip::System::Clock::Seconds16(300),
        chip::CommissioningWindowAdvertisement::kDnssdOnly);
  }
  Serial.printf("Network pairing window result=%ld\n", (long)result.AsInteger());
}

void indicateTransport() {
  // Two short flashes while ready for commissioning.
  bool lit = false;
  if (endpointsReady && !Matter.isDeviceCommissioned()) {
    uint32_t phase = millis() % 2700;
    lit = phase < 160 || (phase >= 340 && phase < 500);
  }
  digitalWrite(LED_BUILTIN, lit ? LOW : HIGH);
}

void printThreadLink() {
  auto &manager = chip::DeviceLayer::ThreadStackMgr();
  manager.LockThreadStack();
  otInstance *instance = esp_openthread_get_instance();
  if (instance) {
    int8_t rssi = 0;
    otError parent = otThreadGetParentAverageRssi(instance, &rssi);
    const otMacCounters *mac = otLinkGetCounters(instance);
    Serial.printf("Thread %s channel=%u ", otThreadDeviceRoleToString(otThreadGetDeviceRole(instance)), otLinkGetChannel(instance));
    if (parent == OT_ERROR_NONE) Serial.printf("parent_rssi=%d dBm ", rssi);
    Serial.printf("tx=%lu retries=%lu acked=%lu\n", (unsigned long)mac->mTxTotal, (unsigned long)mac->mTxRetry, (unsigned long)mac->mTxAcked);
    for (const otNetifAddress *addr = otIp6GetUnicastAddresses(instance); addr; addr = addr->mNext) {
      char text[OT_IP6_ADDRESS_STRING_SIZE];
      otIp6AddressToString(&addr->mAddress, text, sizeof(text));
      Serial.printf("Thread IP %s\n", text);
    }
  }
  manager.UnlockThreadStack();
}

void serialControls() {
  static char command[530];
  static size_t length = 0;
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\r') continue;
    if (c != '\n') {
      if (length < sizeof(command) - 1) command[length++] = c;
      continue;
    }
    command[length] = '\0';
    length = 0;
    Rect next{};
    if (!strcmp(command, "status")) {
      wifi_mode_t mode = WIFI_MODE_NULL;
      esp_err_t wifiResult = esp_wifi_get_mode(&mode);
      Serial.printf("ready=%d transport=Thread attached=%d wifi=%s commissioned=%d\n",
          endpointsReady, Matter.isThreadConnected(),
          wifiResult == ESP_ERR_WIFI_NOT_INIT || (wifiResult == ESP_OK && mode == WIFI_MODE_NULL) ? "off" : "active-or-unknown",
          Matter.isDeviceCommissioned());
    } else if (!strncmp(command, "calkey ", 7)) {
      Calibration::setKey(command + 7);
      explicit_bzero(command, sizeof(command));
    } else if (!strcmp(command, "env")) {
      Serial.printf("AHT20 temp=%.2f C humidity=%.2f pct fresh=%d; BMP280 addr=0x%02x pressure=%.2f hPa fresh=%d\n",
        roomC, roomRH, ahtAt != 0 && millis()-ahtAt < 12000, bmpAddress, pressureHpa, bmpAt != 0 && millis()-bmpAt < 12000);
    } else if (endpointsReady && !strcmp(command, "link")) {
      printThreadLink();
      Serial.printf("LD2410C OUT=%d zoneFix=%d light=%d\n", digitalRead(presencePin), hadZoneFix, lightInstalled);
    } else if (endpointsReady && !strncmp(command, "dataset ", 8)) {
      provisionThread(command + 8);
      explicit_bzero(command, sizeof(command));
    } else if (endpointsReady && !strcmp(command, "window") && Matter.isThreadConnected()) {
      chip::DeviceLayer::PlatformMgr().ScheduleWork(openNetworkWindow, 0);
    } else if (sscanf(command, "zone %d %d %d %d", &next.x1, &next.y1, &next.x2, &next.y2) == 4 &&
        next.x1 >= -6000 && next.x1 < next.x2 && next.x2 <= 6000 &&
        next.y1 >= ((profile.hardware & 1) ? -6000 : 0) && next.y1 < next.y2 && next.y2 <= 6000) {
      if (settings.putBytes("rect", &next, sizeof(next)) == sizeof(next)) { zone = next; ++Calibration::revision; latestFixInside = hadZoneFix = false; }
    } else if (!strcmp(command, "track")) {
      streamTargets = !streamTargets;
    } else if (!strcmp(command, "pair") && !Matter.isDeviceCommissioned()) {
      Serial.println(Matter.getManualPairingCode());
      Serial.println(Matter.getOnboardingQRCodeUrl());
    }
    Serial.printf("Hallway bounds in mm: %d %d %d %d\n", zone.x1, zone.y1, zone.x2, zone.y2);
  }
}

extern "C" bool verifyRollbackLater(){return true;}

void verifyUpdatedBoot(){
  static bool checked=false;
  if(checked)return;
  esp_ota_img_states_t state;
  if(esp_ota_get_state_partition(esp_ota_get_running_partition(),&state)!=ESP_OK || state!=ESP_OTA_IMG_PENDING_VERIFY){checked=true;return;}
  if(endpointsReady && Matter.isThreadConnected() && Matter.isDeviceCommissioned() && Calibration::listening){
    checked=esp_ota_mark_app_valid_cancel_rollback()==ESP_OK;
  }else if(millis()>120000)esp_ota_mark_app_invalid_rollback_and_reboot();
}

void setup() {
  Serial.begin(115200);
  pinMode(9, INPUT_PULLUP);
  pinMode(presencePin, INPUT_PULLDOWN);
  pinMode(3, OUTPUT); digitalWrite(3, LOW);
  pinMode(14, OUTPUT); digitalWrite(14, LOW);
  Serial1.setRxBufferSize(2048);
  settings.begin("hallway", false);
  if (!readProfile(profile) || profile.mode == 3) return;
  if (profile.hardware & 2) pinMode(21, INPUT_PULLDOWN);
  if (profile.hardware & 1) zone = {-4000,-4000,4000,4000};
  RadarHardware::begin();
  Wire.begin(22, 23);
  delay(100);
  const uint8_t continuous = 0x10;
  lightInstalled = sendI2c(0x23, &continuous, 1);
  const uint8_t initAht[] = {0xbe, 0x08, 0x00};
  sendI2c(0x38, initAht, sizeof(initAht));
  if (settings.getBytesLength("rect") == sizeof(zone)) settings.getBytes("rect", &zone, sizeof(zone));
  Calibration::start();
  pinMode(LED_BUILTIN, OUTPUT);
  digitalWrite(LED_BUILTIN, HIGH);
  bool configured = Matter.selectNetwork(profile.mode == 1 ? MATTER_NETWORK_THREAD : MATTER_NETWORK_WIFI, false)
      && Matter.setSetupDiscriminator(profile.discriminator)
      && Matter.setSetupPasscode(profile.passcode)
      && Matter.setDeviceName(profile.name)
      && Matter.setProductName("DJLsb CeilingSense Duo");
  if (!Calibration::keyed || memcmp(Calibration::key, profile.key, 32)) {
    settings.putBytes("calkey", profile.key, 32);
    Calibration::start();
  }
  endpointsReady = configured && entrance.begin() && temperature.begin() && humidity.begin() && (!lightInstalled || light.begin()) && pressure.begin() && (!(profile.hardware & 2) || pirMotion.begin());
  if (endpointsReady) {
    auto tempUnknown = esp_matter_nullable_int16(nullable<int16_t>());
    auto rhUnknown = esp_matter_nullable_uint16(nullable<uint16_t>());
    namespace Clusters = chip::app::Clusters;
    temperature.setAttributeVal(Clusters::TemperatureMeasurement::Id, Clusters::TemperatureMeasurement::Attributes::MeasuredValue::Id, &tempUnknown);
    humidity.setAttributeVal(Clusters::RelativeHumidityMeasurement::Id, Clusters::RelativeHumidityMeasurement::Attributes::MeasuredValue::Id, &rhUnknown);
    Matter.begin();
    // The bench sensor is a USB-powered, always-listening Thread end device.
    if (profile.mode == 1) {
    auto &platform = chip::DeviceLayer::PlatformMgr();
    platform.LockChipStack();
    chip::DeviceLayer::ConnectivityMgr().SetThreadDeviceType(chip::DeviceLayer::ConnectivityManager::kThreadDeviceType_MinimalEndDevice);
    platform.UnlockChipStack();
    }
    endpointsReady = Matter.getManualPairingCode().length() > 0;

  }
  Serial.printf("CeilingSense Matter ready=%d. USB commands: pair, track, zone x1 y1 x2 y2 (mm).\n", endpointsReady);
}

void loop() {
  static uint32_t pressedAt = 0, lastSample = 0;
  if (digitalRead(9) == LOW) {
    if (!pressedAt) pressedAt = millis();
  } else if (pressedAt) {
    uint32_t duration = millis() - pressedAt;
    pressedAt = 0;
    if (duration >= 10000 && duration <= 20000 && Matter.isDeviceCommissioned()) Matter.decommission();
  }
  verifyUpdatedBoot();
  serialControls();
  if (profile.mode == 1) indicateTransport();
  if (!(profile.hardware & 8)) RadarHardware::readPresence();
  if (!(profile.hardware & 4)) readRadar();
  if (endpointsReady) { if (profile.hardware & 2) pirMotion.setOccupancy(digitalRead(21)); updatePresence(); if (profile.mode == 1) Calibration::tick(); else Calibration::wifiTick(); }
  if (endpointsReady && millis() - lastSample >= 5000) {
    lastSample = millis();
    sampleEnvironment();
  }
  delay(1);
}
