// Private, on-demand Thread calibration. The per-board AES key is set over USB.
#pragma once
#include <openthread/udp.h>
#include <lwip/sockets.h>
#include <mbedtls/gcm.h>
#include <esp_random.h>

namespace Calibration {
constexpr uint16_t port = 49371;
static uint8_t key[32];
static bool keyed, listening;
static uint64_t revision;
static uint32_t rebootAfter;
const char *armUpdate(const char *command,const otMessageInfo &info,otInstance *instance){
  unsigned long long expected;unsigned hostPort;char extra;
  if(sscanf(command,"ota %llx %u %c",&expected,&hostPort,&extra)!=2||hostPort<1024||hostPort>65535)return "invalid";
  if(expected!=revision)return "conflict";
  const auto *slot=esp_partition_find_first(ESP_PARTITION_TYPE_APP,ESP_PARTITION_SUBTYPE_APP_OTA_1,"recovery");
  otOperationalDatasetTlvs dataset{};
  if(!slot||otDatasetGetActiveTlvs(instance,&dataset)!=OT_ERROR_NONE)return "recovery_unavailable";
  bool saved=settings.putBytes("otahost",info.mPeerAddr.mFields.m8,16)==16 &&
    settings.putUShort("otaport",hostPort)==2 && settings.putBytes("otadataset",dataset.mTlvs,dataset.mLength)==dataset.mLength;
  explicit_bzero(&dataset,sizeof(dataset));
  if(!saved||esp_ota_set_boot_partition(slot)!=ESP_OK)return "recovery_not_ready";
  ++revision;rebootAfter=millis()+600;return "accepted";
}
static otUdpSocket socket{};
static int points[5][2], count;
static uint8_t packet[160];
static volatile uint16_t pending;
static otMessageInfo peer;

void start() {
  keyed = settings.getBytesLength("calkey") == sizeof(key) &&
          settings.getBytes("calkey", key, sizeof(key)) == sizeof(key);
  esp_fill_random(&revision, sizeof(revision));
}
void setKey(const char *hex) {
  uint8_t bytes[32];
  if (strlen(hex) == 64 && chip::Encoding::HexToBytes(hex, 64, bytes, 32) == 32 &&
      settings.putBytes("calkey", bytes, 32) == 32) {
    memcpy(key, bytes, 32);
    keyed = true;
    Serial.println("Calibration key stored");
  }
  explicit_bzero(bytes, sizeof(bytes));
}
void receive(void *, otMessage *msg, const otMessageInfo *info) {
  int length = otMessageGetLength(msg) - otMessageGetOffset(msg);
  if (pending || length < 29 || length >= sizeof(packet)) return;
  if (otMessageRead(msg, otMessageGetOffset(msg), packet, length) == length) {
    peer = *info;
    pending = length;
  }
}
int respond(otInstance *instance, uint8_t *reply) {
    int responseLength = 0;
    unsigned n = pending - 28;
    char command[160]{};
    mbedtls_gcm_context aes;
    mbedtls_gcm_init(&aes);
    const unsigned char req[] = "hallway-request-v1", res[] = "hallway-reply-v1";
    if (mbedtls_gcm_setkey(&aes, MBEDTLS_CIPHER_ID_AES, key, 256) == 0 &&
        mbedtls_gcm_auth_decrypt(&aes,n,packet,12,req,sizeof(req)-1,packet+12+n,16,packet+12,(uint8_t*)command)==0) {
      Rect next{};
      unsigned long long expected;
      const char *status = "ok";
      char hardwareReply[100]{};
      bool hardware = !strncmp(command,"hw ",3)||!strncmp(command,"hs ",3);
      if (!strncmp(command,"ota ",4)){
        status=instance ? armUpdate(command,peer,instance) : "thread_only";
      } else if (hardware) {
        if (instance) chip::DeviceLayer::ThreadStackMgr().UnlockThreadStack();
        status = RadarHardware::handle(command,revision,hardwareReply);
        if (instance) chip::DeviceLayer::ThreadStackMgr().LockThreadStack();
      } else if (strcmp(command,"read") != 0) {
        if (sscanf(command,"save %llx %d %d %d %d",&expected,&next.x1,&next.y1,&next.x2,&next.y2)!=5 ||
            next.x1 < -6000 || next.x1 >= next.x2 || next.x2>6000 || next.y1<((profile.hardware&1)?-6000:0) || next.y1>=next.y2 || next.y2>6000) status="invalid";
        else if (revision != expected) status="conflict";
        else if (memcmp(&zone,&next,sizeof(next))) {
          if (settings.putBytes("rect",&next,sizeof(next)) != sizeof(next)) status="storage";
          else { zone=next; ++revision; latestFixInside=hadZoneFix=false; }
        }
      }
      char body[256], id[25];
      for (int i=0;i<12;++i) snprintf(id+i*2,3,"%02x",packet[i]);
      char targets[80]="";
      if (millis()-lastFrameAt < radarFreshMs && lastFrameAt)
        for(int i=0;i<count;++i) snprintf(targets+strlen(targets),sizeof(targets)-strlen(targets),"%s[%d,%d]",i?",":"",points[i][0],points[i][1]);
      int len=snprintf(body,sizeof(body),"{\"id\":\"%s\",\"status\":\"%s\",\"rev\":\"%016llx\",\"zone\":[%d,%d,%d,%d],\"targets\":[%s],\"fresh\":%d,\"hold\":%d,\"occupied\":%d}",id,status,revision,zone.x1,zone.y1,zone.x2,zone.y2,targets,lastFrameAt && millis()-lastFrameAt<radarFreshMs,RadarHardware::occupied(),hadZoneFix);
      if(hardware)len=snprintf(body,sizeof(body),"{\"id\":\"%s\",\"status\":\"%s\",\"rev\":\"%016llx\",\"value\":\"%s\"}",id,status,revision,hardwareReply);
      if(!strcmp(command,"image")){
        uint8_t sha[32];char digest[65]{};
        const esp_partition_t *running=esp_ota_get_running_partition();
        if(esp_partition_get_sha256(running,sha)==ESP_OK)for(int i=0;i<32;++i)snprintf(digest+i*2,3,"%02x",sha[i]);
        esp_ota_img_states_t state=ESP_OTA_IMG_UNDEFINED;
        esp_ota_get_state_partition(running,&state);
        len=snprintf(body,sizeof(body),"{\"id\":\"%s\",\"status\":\"ok\",\"rev\":\"%016llx\",\"digest\":\"%s\",\"boot_state\":%d}",id,revision,digest,(int)state);
      }

      esp_fill_random(reply,12);
      if (len>0 && len<(int)sizeof(body) && mbedtls_gcm_crypt_and_tag(&aes,MBEDTLS_GCM_ENCRYPT,len,reply,12,res,sizeof(res)-1,(uint8_t*)body,reply+12,16,reply+12+len)==0) {
        responseLength = len + 28;
      }
    }
    mbedtls_gcm_free(&aes);
    return responseLength;
}
void tick() {
  if(rebootAfter && int32_t(millis()-rebootAfter)>=0)ESP.restart();
  static uint32_t attempt;
  if (!keyed || (!pending && listening)) return;
  if (!listening && millis() - attempt < 1000) return;
  auto &manager = chip::DeviceLayer::ThreadStackMgr();
  manager.LockThreadStack();
  auto *instance = esp_openthread_get_instance();
  if (!listening && instance) {
    attempt = millis();
    otSockAddr addr{};
    addr.mPort = port;
    if (otUdpOpen(instance, &socket, receive, nullptr) == OT_ERROR_NONE) {
      listening = otUdpBind(instance, &socket, &addr, OT_NETIF_THREAD_INTERNAL) == OT_ERROR_NONE;
      if (!listening) otUdpClose(instance, &socket);
    }
  }
  if (pending && instance) {
    uint8_t reply[288];
    int length = respond(instance, reply);
    if (length > 0) {
      otMessage *out = otUdpNewMessage(instance, nullptr);
      if (out && (otMessageAppend(out, reply, length) != OT_ERROR_NONE ||
          otUdpSend(instance, &socket, out, &peer) != OT_ERROR_NONE)) otMessageFree(out);
    }
    pending=0;
  }
  manager.UnlockThreadStack();
}

void wifiTick() {
  static int fd = -1;
  static uint32_t retry = 0;
  if (!keyed) return;
  if (fd == -1) {
    if (millis() - retry < 1000) return;
    retry = millis();
    fd = ::socket(AF_INET, SOCK_DGRAM, IPPROTO_UDP);
    if (fd < 0) return;
    sockaddr_in bindAddress{};
    bindAddress.sin_family = AF_INET;
    bindAddress.sin_port = htons(port);
    if (bind(fd, (sockaddr *)&bindAddress, sizeof(bindAddress)) < 0) {
      close(fd); fd = -1; return;
    }
    listening = true;
  }
  sockaddr_in from{};
  socklen_t size = sizeof(from);
  auto n = recvfrom(fd, packet, sizeof(packet), MSG_DONTWAIT, (sockaddr *)&from, &size);
  if (n < 29 || n >= sizeof(packet)) return;
  pending = n;
  uint8_t response[288];
  int length = respond(nullptr, response);
  pending = 0;
  if (length) sendto(fd, response, length, 0, (sockaddr *)&from, size);
}
}
