// Configuration channel for the LD2450. Normal target frames resume after each transaction.
#pragma once
namespace RadarHardware {
constexpr unsigned rates[]{9600,19200,38400,57600,115200,230400,256000,460800};
static uint8_t trackingSpeed = 7, presenceSpeed = 7;
static bool idleHigh;
static uint8_t trackingFrame[24]{};
static uint8_t presenceFrame[48]{};
static uint8_t presenceLength;
static uint32_t presenceTime;
bool occupied(){return !(profile.hardware & 8) && ((digitalRead(presencePin)==HIGH)!=idleHigh);}

void readPresence(){
  static uint8_t bytes[64]; static size_t used=0,total=0;
  static const uint8_t marker[]{0xf4,0xf3,0xf2,0xf1}, ending[]{0xf8,0xf7,0xf6,0xf5};
  while(Serial0.available()){
    uint8_t b=Serial0.read();
    if(used<4 && b!=marker[used]){used=b==marker[0]?1:0;continue;}
    bytes[used++]=b;
    if(used==6){total=10+bytes[4]+256*bytes[5];if(total<23||total>sizeof(bytes)){used=0;continue;}}
    if(used>=23 && used==total){
      if(bytes[7]==0xaa && !memcmp(bytes+total-4,ending,4) && total-10<=sizeof(presenceFrame)){
        presenceLength=total-10;memcpy(presenceFrame,bytes+6,presenceLength);presenceTime=millis();
      }
      used=0;
    }
  }
}
constexpr uint8_t head[]{0xfd,0xfc,0xfb,0xfa}, tail[]{4,3,2,1};

int transact(HardwareSerial &serial,uint8_t op,const uint8_t *data,size_t n,uint8_t *reply) {
  uint8_t hdr[]{0xfd,0xfc,0xfb,0xfa,uint8_t(n+2),0,op,0};
  serial.write(hdr,sizeof(hdr));
  if(n) serial.write(data,n);
  serial.write(tail,sizeof(tail));
  uint8_t buf[80]; size_t used=0, total=0;
  const auto start=millis();
  while(millis()-start<480) {
    if(!serial.available()){delay(1);continue;}
    uint8_t b=serial.read();
    if(used<4 && b!=head[used]) {used=b==head[0]?1:0;continue;}
    buf[used++]=b;
    if(used==6){
      total=10+buf[4]+256*buf[5];
      if(total<14 || total>sizeof(buf)){used=0;continue;}
    }
    if(used>=14 && used==total) {
      if(!memcmp(buf+total-4,tail,4) && buf[6]==op && buf[7]==1){
        if(buf[8]||buf[9])return -1;
        memcpy(reply,buf+10,total-14);return total-14;
      }
      used=0;
    }
  }
  return -1;
}

void begin() {
  presenceSpeed=settings.getUChar("stillbaud",7);
  trackingSpeed=settings.getUChar("radarbaud",7);
  if(presenceSpeed<1||presenceSpeed>8)presenceSpeed=7;
  if(trackingSpeed<1||trackingSpeed>8)trackingSpeed=7;
  idleHigh=settings.getBool("outidle",false);
  Serial0.setRxBufferSize(2048);
  if (!(profile.hardware & 8)) Serial0.begin(rates[presenceSpeed-1],SERIAL_8N1,0,2);
  if (!(profile.hardware & 4)) Serial1.begin(profile.hardware & 1 ? 115200 : rates[trackingSpeed-1],SERIAL_8N1,17,16);
}

const char *handle(const char *cmd,uint64_t &revision,char *result) {
  char token[18]{}, arg[55]{}, extra; unsigned op;
  bool still=!strncmp(cmd,"hs ",3);
  if ((still && (profile.hardware & 8)) || (!still && (profile.hardware & 4))) return "not_fitted";
  if ((profile.hardware & 1) && !still) return "LD2460_uses_vendor_protocol";
  auto &serial=still?Serial0:Serial1;
  uint8_t &speedIndex=still?presenceSpeed:trackingSpeed;
  if(sscanf(cmd+3,"%17s %2x %54s %c",token,&op,arg,&extra)!=3)return "invalid";
  bool read=op==0xa0||op==0xa5||op==0xc1||op==0x91||op==0x01||op==0x02;
  bool write=op==0x80||op==0x90||op==0xc2||op==0xa1||op==0xa2||op==0xa3||op==0xa4;
  if(still){
    read=op==0x61||op==0xab||op==0xae||op==0x1b||op==0xa0||op==0xa5||op==1||op==2;
    write=op==0x60||op==0x64||op==0x62||op==0x63||op==0xaa||op==0xad||op==0x0b||op==0xa1||op==0xa2||op==0xa3||op==0xa4||op==0xa9;
  }
  if(!read&&!write)return "invalid";
  char expected[17];snprintf(expected,sizeof(expected),"%016llx",revision);
  if(write && strcmp(token,expected))return "conflict";
  uint8_t data[26]{}, answer[80]{}, ignore[80]{}, one[]{1,0};
  size_t n=!strcmp(arg,"-")?0:strlen(arg)/2;
  if(n && (strlen(arg)!=n*2 || n>sizeof(data) || chip::Encoding::HexToBytes(arg,strlen(arg),data,n)!=n))return "invalid";
  size_t required=op==0xc2?26:(op==0xa1||op==0xa4?2:0);
  if(still){
    if(op==0x60||op==0x64)required=18;
    if(op==0xad)required=4;
    if(op==0xaa||op==0x0b)required=2;
    if(op==0xa9)required=6;
  }
  if(n!=required || (op==0xa1&&(data[1]||data[0]<1||data[0]>8)) ||
     (op==0xa4&&(data[1]||data[0]>1)) || (op==0xc2&&(data[1]||data[0]>2)))return "invalid";
  if(op==0x01){snprintf(result,3,"%02x",speedIndex);return "ok";}
  if(!still && op==2){
    if(!lastFrameAt || millis()-lastFrameAt>radarFreshMs)return "no_recent_frame";
    for(int i=0;i<24;++i)snprintf(result+2*i,3,"%02x",trackingFrame[i]);
    return "ok";
  }
  if(still && op==2){
    readPresence();
    if(!presenceTime || millis()-presenceTime>1500)return "no_recent_frame";
    for(int i=0;i<presenceLength;++i)snprintf(result+2*i,3,"%02x",presenceFrame[i]);
    return "ok";
  }
  if(write)++revision;
  if(transact(serial,0xff,one,2,ignore)<0)return "no_uart_ack";
  if(op==0xa5){data[0]=1;n=2;}
  int got=transact(serial,op,data,n,answer);
  if(got<0){transact(serial,0xfe,nullptr,0,ignore);return "command_unconfirmed";}
  if(still && (op==0xae||op==0xad||op==0xa2)){
    bool high=op==0xad?data[2]!=0:op==0xae&&got>=3?answer[2]!=0:false;
    if(high!=idleHigh){idleHigh=high;settings.putBool("outidle",high);}
  }
  bool reboot=op==0xa1||op==0xa2||op==0xa4||(still&&(op==0xaa||op==0xad));
  if(reboot) {
    uint8_t next=op==0xa2?7:op==0xa1?data[0]:speedIndex;
    if(transact(serial,0xa3,nullptr,0,ignore)<0)return "restart_unconfirmed";
    serial.updateBaudRate(rates[next-1]); speedIndex=next;
    if(settings.putUChar(still?"stillbaud":"radarbaud",next)!=1)return "storage";
  }else if(op!=0xa3 && transact(serial,0xfe,nullptr,0,ignore)<0)return "exit_unconfirmed";
  if(got>32)return "invalid_reply";
  for(int i=0;i<got;++i)snprintf(result+2*i,3,"%02x",answer[i]);
  return "ok";
}
}
