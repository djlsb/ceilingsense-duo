// This independent OTA slot stays bootable throughout a main application update.
#include <OThread.h>
#include <NetworkClientSecure.h>
#include <Preferences.h>
#include <esp_ota_ops.h>
#include <mbedtls/sha256.h>
#include <openthread/dataset.h>

Preferences prefs;
static uint8_t key[32], peerIp[16];
static uint16_t port;
static bool ready;
static uint8_t buffer[4096];

bool readExact(NetworkClientSecure &link,uint8_t *dest,size_t n) {
  uint32_t last=millis();
  while(n && millis()-last<45000){
    int available=link.available();
    if(available<=0){if(!link.connected())return false;delay(2);continue;}
    int got=link.read(dest,std::min(n,(size_t)available));
    if(got<=0)return false;
    dest+=got;n-=got;last=millis();
  }
  return n==0;
}
void update() {
  IPAddress host(IPv6,peerIp);
  char secret[65];
  for(int i=0;i<32;++i)snprintf(secret+2*i,3,"%02x",key[i]);
  NetworkClientSecure link;
  link.setPreSharedKey("hallway-entrance-update",secret);
  link.setTimeout(30000);link.setHandshakeTimeout(45);
  // The PSK overload in Arduino-ESP32 3.3.12 opens the socket before the handshake.
  link.setPlainStart();
  const auto *slot=esp_partition_find_first(ESP_PARTITION_TYPE_APP,ESP_PARTITION_SUBTYPE_APP_OTA_0,nullptr);
  if(!slot || !link.connect(host,port,20000)||!link.startTLS()){Serial.println("OTA waiting for authenticated sender");return;}
  Serial.println("Authenticated recovery session");
  // TLS authenticates the sender and encrypts the .bin, including commissioning constants.
  uint8_t header[40];
  if(!readExact(link,header,sizeof(header)) || memcmp(header,"HEU1",4))return;
  size_t size=uint32_t(header[4])<<24|uint32_t(header[5])<<16|uint32_t(header[6])<<8|header[7];
  if(size<65536||size>slot->size)return;
  esp_ota_handle_t handle{};
  if(esp_ota_begin(slot,OTA_WITH_SEQUENTIAL_WRITES,&handle)!=ESP_OK)return;
  mbedtls_sha256_context sha;mbedtls_sha256_init(&sha);mbedtls_sha256_starts(&sha,0);
  bool ok=true;
  size_t received=0;
  while(received<size && ok){
    size_t len=std::min(sizeof(buffer),size-received);
    ok=readExact(link,buffer,len)&&esp_ota_write(handle,buffer,len)==ESP_OK && mbedtls_sha256_update(&sha,buffer,len)==0;
    if(ok){received+=len;if(received%131072==0)Serial.printf("OTA bytes %u\n",(unsigned)received);}
  }
  uint8_t digest[32];mbedtls_sha256_finish(&sha,digest);mbedtls_sha256_free(&sha);
  if(!ok||memcmp(digest,header+8,32)){esp_ota_abort(handle);Serial.println("Incomplete image; recovery retained");return;}
  if(esp_ota_end(handle)!=ESP_OK||esp_ota_set_boot_partition(slot)!=ESP_OK)return;
  link.write((const uint8_t*)"VERIFIED",8);link.flush();delay(350);ESP.restart();
}
void setup(){
  Serial.begin(115200);prefs.begin("hallway",true);
  esp_ota_mark_app_valid_cancel_rollback();
  port=prefs.getUShort("otaport",0);
  if(!port||prefs.getBytes("otahost",peerIp,16)!=16||prefs.getBytes("calkey",key,32)!=32)return;
  otOperationalDatasetTlvs dataset{};
  size_t len=prefs.getBytesLength("otadataset");
  if(!len||len>sizeof(dataset.mTlvs)||prefs.getBytes("otadataset",dataset.mTlvs,len)!=len)return;
  dataset.mLength=len;
  pinMode(3,OUTPUT);digitalWrite(3,LOW);pinMode(14,OUTPUT);digitalWrite(14,LOW);
  OThread.begin(false);
  otInstance *ot=OThread.getInstance();
  if(!ot||!esp_openthread_lock_acquire(portMAX_DELAY))return;
  otLinkModeConfig mode{};mode.mRxOnWhenIdle=true;
  otThreadSetLinkMode(ot,mode);
  ready=otDatasetSetActiveTlvs(ot,&dataset)==OT_ERROR_NONE && otIp6SetEnabled(ot,true)==OT_ERROR_NONE && otThreadSetEnabled(ot,true)==OT_ERROR_NONE;
  esp_openthread_lock_release();explicit_bzero(&dataset,sizeof(dataset));
  Serial.printf("Thread recovery ready=%d\n",ready);
}
void loop(){
  if(ready && OThread.otGetDeviceRole()>=OT_ROLE_CHILD)update();
  delay(1200);
}
