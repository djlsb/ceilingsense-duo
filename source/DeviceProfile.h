#pragma once
#include <esp_partition.h>
#include <stddef.h>

// Populated locally by the installer. No identity is compiled into the binary.
struct DeviceProfile {
  char magic[8];
  uint32_t mode;  // 1 Thread, 2 Wi-Fi, 3 Bluetooth
  uint32_t passcode;
  uint32_t discriminator;
  char name[32];
  uint8_t key[32];
  uint32_t hardware; // bit 0 LD2460, bit 1 optional PIR, bit 2 omit tracker, bit 3 omit LD2410C
  uint32_t checksum;
};
static_assert(sizeof(DeviceProfile) == 92);
inline bool readProfile(DeviceProfile &p) {
  const auto *slot = esp_partition_find_first(ESP_PARTITION_TYPE_DATA, static_cast<esp_partition_subtype_t>(0x40), "profile");
  if (!slot || esp_partition_read(slot, 0, &p, sizeof(p)) != ESP_OK) return false;
  uint32_t hash = 2166136261u;
  for (size_t i = 0; i < offsetof(DeviceProfile, checksum); ++i)
    hash = (hash ^ reinterpret_cast<const uint8_t *>(&p)[i]) * 16777619u;
  return memcmp(p.magic, "CSDUO001", 8) == 0 && p.name[0] && memchr(p.name, 0, 32)
      && p.hardware < 16 && p.mode >= 1 && p.mode <= 3 && p.discriminator < 4096 && hash == p.checksum;
}
