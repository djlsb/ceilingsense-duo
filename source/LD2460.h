#pragma once
#include <stdint.h>
#include <string.h>

// Hi-Link LD2460 serial protocol v1.0, target report 0x04. Units are 100 mm.
struct TrackReport2460 {
  int count = 0;
  int xy[5][2]{};
  bool feed(uint8_t b) {
    constexpr uint8_t header[] = {0xf4,0xf3,0xf2,0xf1,0x04};
    constexpr uint8_t tail[] = {0xf8,0xf7,0xf6,0xf5};
    if (used < 5 && b != header[used]) { used = b == header[0] ? 1 : 0; return false; }
    frame[used++] = b;
    if (used < 7) return false;
    unsigned len = frame[5] | (frame[6]<<8);
    if (len < 11 || len > sizeof(frame) || (len-11)%4) { used=0; return false; }
    if (used != len) return false;
    used=0;
    if (memcmp(frame+len-4,tail,4)) return false;
    count=(len-11)/4;
    for (int i=0; i<count; ++i)
      for (int axis=0; axis<2; ++axis) {
        const uint8_t *p=frame+7+i*4+axis*2;
        xy[i][axis]=int16_t(p[0]|(p[1]<<8))*100;
      }
    return true;
  }
private:
  uint8_t frame[31]{};
  unsigned used=0;
};
