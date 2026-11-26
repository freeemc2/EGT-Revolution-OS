/*
  teensy_ads1256.ino — ADS1256 read-side instrument + three-coil drive, Teensy 4.1.
  v1 (2026-10-15, tonic). COM10 holds the experiment: this one board drives the
  three-coil set AND reads the taps through an ADS1256 (24-bit delta-sigma, PGA).
  The ADS1256 replaces the AD7606 on the read side — its on-chip PGA is the gain
  stage (no external op-amp), its differential inputs read tapA-tapB directly and
  reject the common-mode DC offset.

  READ SIDE is a DUMB STREAMER (job spec): raw 24-bit counts only, no thresholds,
  no booleans, no on-board phase math. All reduction host-side.

  DRIVE SIDE is ported verbatim from teensy_three_rocks_orig / ad7606 v2 (same
  teensy-only drive): base square per strand + overlay tone, XOR mix, TD knob,
  per-coil offsets, drive mask.

  --- ADS1256 wiring (SPI MODE 1) ---
    Teensy 13 -> SCLK      Teensy 11 -> DIN (MOSI)    Teensy 12 <- DOUT (MISO)
    Teensy 10 -> CS        Teensy  9 <- DRDY          Teensy  8 -> RESET
    Teensy  7 -> PDWN/SYNC (held HIGH; SYNC issued over SPI)
    ADS1256: AVDD/DVDD 5V & 3.3V per board, Vref 2.5V (onboard), GND common w/ Teensy.
    Differential inputs: coil0 = AIN0(+)/AIN1(-), coil1 = AIN2/AIN3, coil2 = AIN4/AIN5.
    NOTE: ADS1256 DOUT swings to DVDD. If the board's DVDD is 5V, protect Teensy
    pin 12 (series R / level shift) — Teensy 4.1 is NOT 5V-tolerant. 3.3V DVDD = direct.

  --- THREE-COIL SET geometry (Brian direct 2026-11-14) ---
    Each coil = a 4-STRAND TWISTED winding, 64 turns, 3.5" PVC former, twist lay 11"
    (one full twist / 11"), with a SENSE WIRE (runner) running UNDER the turns.
    DRIVE: all 4 strands of a coil are in PARALLEL on ONE Teensy pin, through 220R:
      pin 2 -> 220R -> coil0 (4 strands ||), pin 3 -> coil1, pin 4 -> coil2; winding souths -> GND.
    READ: the SENSE RUNNER of each coil -> ADS1256 differential AIN pair (the runner reads
      the axial field = inverse amplification; NOT the winding terminals).
    n=4 strands spread geometric phase 2*pi*k/4 = 90 deg/strand = pi/2 = exactly 4 rungs on
      the pi/8 ladder (inherent in the twist). The 'M 3' stagger (120 deg) is between the 3
      COILS (frustrated triangle 0/120/240), not between strands.

  Serial (115200 framing ignored; native USB):
    P            -> "R PONG ads1256+drive v2 <sps> PGA<g> mode<m>"
    --- read side ---
    G            -> start free-run streaming (round-robin 3 differential coils)
    g            -> stop streaming only (drive survives)
    C            -> one round (one JSON line, all 3 coils)
    PGA <1..64>  -> set PGA (power of two); re-inits ADS1256
    DR <sps>     -> set data rate (e.g. 100 500 1000 2000 7500); re-inits
    Z            -> ADS1256 self-calibrate (SELFCAL)
    I            -> re-init ADS1256 registers
    --- drive side (orig semantics) ---
    L <freq> / M <m> / K <k> / U <deg> / O <k> <deg> / DM <k> <0|1>
    T <freq> / TM <m> / TD <pct>
    x            -> STOP ALL: drive off (pins low) + streaming off

  Output per round (3 coils, each a settled differential read):
    {"t_us":<micros>,"seq":<n>,"ch":[c0,c1,c2]}  raw signed 24-bit counts.
    LSB volts = (2*Vref/PGA)/2^24  (reported in the header; applied host-side).
    Header on boot / G / config change carries sps, pga, vref, lsb_nV, and drive state.
*/

#include <SPI.h>

// ---------- ADS1256 read side ----------
const int PIN_SCLK = 13, PIN_DIN = 11, PIN_DOUT = 12, PIN_CS = 10;
const int PIN_DRDY = 9, PIN_RST = 8, PIN_PDWN = 7;
// ADS1256 SCLK max ~ fCLKIN/4 (~1.92 MHz @ 7.68 MHz). 500 kHz for WREG margin, MODE 1.
SPISettings ADS_SPI(500000, MSBFIRST, SPI_MODE1);

// commands
const uint8_t CMD_WAKEUP=0x00, CMD_RDATA=0x01, CMD_SDATAC=0x0F, CMD_RREG=0x10,
              CMD_WREG=0x50, CMD_SELFCAL=0xF0, CMD_SYNC=0xFC, CMD_RESET=0xFE;
// registers
const uint8_t REG_STATUS=0x00, REG_MUX=0x01, REG_ADCON=0x02, REG_DRATE=0x03;
// the 3 coil differential MUX bytes: (AINp<<4)|AINn
const uint8_t MUX_COIL[3] = {0x01, 0x23, 0x45};   // coil0 AIN0-1, coil1 AIN2-3, coil2 AIN4-5
const float VREF = 2.5f;

uint8_t pga_code(int g){ switch(g){case 1:return 0;case 2:return 1;case 4:return 2;
  case 8:return 3;case 16:return 4;case 32:return 5;case 64:return 6;} return 6; }
uint8_t drate_code(long sps){ // nearest standard code
  if(sps>=30000)return 0xF0; if(sps>=15000)return 0xE0; if(sps>=7500)return 0xD0;
  if(sps>=3750)return 0xC0; if(sps>=2000)return 0xB0; if(sps>=1000)return 0xA1;
  if(sps>=500)return 0x92; if(sps>=100)return 0x82; if(sps>=60)return 0x72;
  if(sps>=50)return 0x63; if(sps>=30)return 0x53; return 0x23; }

int pga = 64;
long sps = 1000;
bool streaming = false;
uint32_t seq = 0;

// --- drive-referenced I/Q lock-in (v2) ---
// Correlate each coil's samples against the DRIVE's own base-phase accumulator
// (same Teensy clock as the drive ISR -> no async clock smear). Integrate over a
// window; a long window = tight bandwidth = rejects 60 Hz mains for free.
bool   lockin_stream = false;
double liI[3] = {0,0,0}, liQ[3] = {0,0,0};
long   liN[3] = {0,0,0};
uint32_t li_window_ms = 1000;      // integration window (set with 'IW <ms>')
elapsedMillis li_since;
uint32_t li_seq = 0;

void ads_wait_drdy(uint32_t to_us=100000){ elapsedMicros t; while(digitalReadFast(PIN_DRDY)){ if(t>to_us) return; } }

void ads_wreg(uint8_t reg, uint8_t val){
  ads_wait_drdy();                     // DRDY low before a register write, or the chip drops it
  SPI.beginTransaction(ADS_SPI); digitalWriteFast(PIN_CS,LOW);
  SPI.transfer(CMD_WREG|reg); SPI.transfer(0x00); SPI.transfer(val);
  digitalWriteFast(PIN_CS,HIGH); SPI.endTransaction();
  delayMicroseconds(50);
}

void ads_cmd(uint8_t c){
  SPI.beginTransaction(ADS_SPI); digitalWriteFast(PIN_CS,LOW);
  SPI.transfer(c); digitalWriteFast(PIN_CS,HIGH); SPI.endTransaction();
  delayMicroseconds(10);
}

uint8_t ads_rreg(uint8_t reg){
  ads_wait_drdy();                       // DRDY must be LOW before RREG (same as WREG)
  SPI.beginTransaction(ADS_SPI); digitalWriteFast(PIN_CS,LOW);
  SPI.transfer(CMD_RREG|reg); SPI.transfer(0x00);
  delayMicroseconds(10);                 // t6 before data
  uint8_t v=SPI.transfer(0x00);
  digitalWriteFast(PIN_CS,HIGH); SPI.endTransaction();
  delayMicroseconds(10);
  return v;
}

void ads_diag(){
  // RREG STATUS(0),MUX(1),ADCON(2),DRATE(3); STATUS top nibble = chip ID (ADS1256 = 0x3)
  uint8_t st=ads_rreg(0x00), mx=ads_rreg(0x01), ad=ads_rreg(0x02), dr=ads_rreg(0x03);
  Serial.print("{\"diag\":1,\"STATUS\":"); Serial.print(st);
  Serial.print(",\"chip_id\":"); Serial.print(st>>4);
  Serial.print(",\"MUX\":"); Serial.print(mx);
  Serial.print(",\"ADCON\":"); Serial.print(ad);
  Serial.print(",\"DRATE\":"); Serial.print(dr);
  Serial.print(",\"DRDY_pin\":"); Serial.print(digitalReadFast(PIN_DRDY));
  Serial.println("}");
}

void ads_reset(){
  digitalWriteFast(PIN_RST,LOW); delayMicroseconds(10);
  digitalWriteFast(PIN_RST,HIGH); delay(30);
  // flush: clock out 10 dummy bytes with CS HIGH to clear any half-shifted SPI state
  SPI.beginTransaction(ADS_SPI);
  for(int i=0; i<10; i++) SPI.transfer(0xFF);
  SPI.endTransaction();
  delay(5);
  ads_wait_drdy();
}

void ads_init(){
  // strategy: check if chip is already alive before resetting (reset can knock a flaky bus offline)
  ads_cmd(CMD_SDATAC);
  delay(10);
  bool alive = ((ads_rreg(REG_STATUS)>>4)==3);

  if(!alive){
    // chip not responding — try resets until it answers
    for(int pass=0; pass<10; pass++){
      ads_reset();
      delay(50);
      ads_cmd(CMD_SDATAC);
      delay(10);
      if((ads_rreg(REG_STATUS)>>4)==3){ alive=true; break; }
      delay(100);
    }
  }
  if(!alive) return;    // bail — host can retry with 'I'

  // bulk WREG: write STATUS(0x00), MUX(0x01), ADCON(0x02), DRATE(0x03) in ONE SPI transaction
  delay(10);
  for(int tries=0; tries<5; tries++){
    ads_wait_drdy();
    SPI.beginTransaction(ADS_SPI); digitalWriteFast(PIN_CS,LOW);
    SPI.transfer(CMD_WREG | 0x00);       // start at register 0
    SPI.transfer(0x03);                   // write 4 registers (n-1=3)
    SPI.transfer(0x04);                   // STATUS: MSB first, auto-cal ON
    SPI.transfer(MUX_COIL[0]);            // MUX: AIN0-AIN1
    SPI.transfer(pga_code(pga));          // ADCON: PGA (CLK bits = 00 = no CLKOUT)
    SPI.transfer(drate_code(sps));        // DRATE
    digitalWriteFast(PIN_CS,HIGH); SPI.endTransaction();
    delay(20);
    // verify: check ADCON (the stubborn one)
    uint8_t ad = ads_rreg(REG_ADCON);
    uint8_t dr = ads_rreg(REG_DRATE);
    if(ad==pga_code(pga) && dr==drate_code(sps)) break;
    delay(20);
  }
  ads_cmd(CMD_SELFCAL);
  ads_wait_drdy(500000);
}

// read one settled differential sample on coil index ci (changes MUX, SYNC/WAKEUP, waits DRDY)
int32_t ads_read_coil(int ci){
  ads_wait_drdy();
  ads_wreg(REG_MUX, MUX_COIL[ci]);
  ads_cmd(CMD_SYNC);
  ads_cmd(CMD_WAKEUP);
  ads_wait_drdy();                     // settled conversion ready
  SPI.beginTransaction(ADS_SPI); digitalWriteFast(PIN_CS,LOW);
  SPI.transfer(CMD_RDATA);
  delayMicroseconds(7);                // t6 ~ 50 tCLKIN before data
  uint32_t v = ((uint32_t)SPI.transfer(0)<<16)|((uint32_t)SPI.transfer(0)<<8)|SPI.transfer(0);
  digitalWriteFast(PIN_CS,HIGH); SPI.endTransaction();
  if(v & 0x800000) v |= 0xFF000000;    // sign-extend 24->32
  return (int32_t)v;
}

// ---------- drive side (ported from teensy_three_rocks_orig / ad7606 v2) ----------
const int N_COILS = 3;
const int DRIVE_PINS[N_COILS] = {2, 3, 4};
const float FS = 100000.0f, TWO_PI_F = 6.28318530718f, PI_F = 3.14159265f;
volatile float phase=0, dphi=0, strandPhase[N_COILS], strandOff[N_COILS];
volatile int driveMode=0, singleK=0; volatile float customUnitRad=0;
volatile float coilOff[N_COILS]={0,0,0}, dphi2=0, phase2=0; volatile int overlayMix=0;
volatile bool driveEn[N_COILS]={true,true,true}; volatile float overlayDuty=1.0f;
float baseFreq=0, ovlFreq=0; bool driveTimerOn=false; IntervalTimer tick;

void isr(){
  bool ov=(dphi2>0)&&(phase2<PI_F*overlayDuty);
  for(int k=0;k<N_COILS;k++){
    bool driven=((driveMode==1)?(k==singleK):(driveMode>=2))&&driveEn[k];
    bool on=false;
    if(driven){ float ph=strandPhase[k]+coilOff[k];
      if(ph>=TWO_PI_F)ph-=TWO_PI_F; if(ph<0)ph+=TWO_PI_F;
      bool base_on=(ph<PI_F);
      if(overlayMix==1&&dphi2>0) on=base_on^ov;
      else if(overlayMix==2&&dphi2>0) on=base_on&&ov; else on=base_on; }
    digitalWriteFast(DRIVE_PINS[k], on?HIGH:LOW);
  }
  phase+=dphi; if(phase>=TWO_PI_F)phase-=TWO_PI_F;
  if(dphi2>0){ phase2+=dphi2; if(phase2>=TWO_PI_F)phase2-=TWO_PI_F; }
  for(int k=0;k<N_COILS;k++){ strandPhase[k]+=dphi; if(strandPhase[k]>=TWO_PI_F)strandPhase[k]-=TWO_PI_F; }
}
float staggerUnitRad(){ if(driveMode==3)return TWO_PI_F/N_COILS; if(driveMode==4)return customUnitRad; return 0; }
void applyMode(int m){ noInterrupts(); driveMode=m; float u=staggerUnitRad();
  for(int k=0;k<N_COILS;k++){ strandOff[k]=-u*k; strandPhase[k]=phase+strandOff[k];
    while(strandPhase[k]<0)strandPhase[k]+=TWO_PI_F; while(strandPhase[k]>=TWO_PI_F)strandPhase[k]-=TWO_PI_F; }
  interrupts(); }
void setBaseFreq(float f){ baseFreq=f; noInterrupts(); dphi=TWO_PI_F*f/FS; interrupts(); applyMode(driveMode); }
void driveStart(){ if(!driveTimerOn){ tick.begin(isr,1000000.0f/FS); driveTimerOn=true; } }
void driveStopAll(){ if(driveTimerOn){ tick.end(); driveTimerOn=false; } driveMode=0;
  for(int k=0;k<N_COILS;k++) digitalWriteFast(DRIVE_PINS[k],LOW); }

// ---------- output ----------
void emit_header(){
  float lsb_nV = (2.0f*VREF/pga)/16777216.0f*1e9f;
  Serial.print("{\"hdr\":1,\"fw\":\"ads1256+drive v2\",\"sps\":"); Serial.print(sps);
  Serial.print(",\"pga\":"); Serial.print(pga);
  Serial.print(",\"vref\":"); Serial.print(VREF,3);
  Serial.print(",\"lsb_nV\":"); Serial.print(lsb_nV,3);
  Serial.print(",\"coils\":\"AIN0-1,AIN2-3,AIN4-5\"");
  Serial.print(",\"drive\":{\"mode\":"); Serial.print(driveMode);
  Serial.print(",\"base_hz\":"); Serial.print(baseFreq);
  Serial.print(",\"overlay_hz\":"); Serial.print(ovlFreq);
  Serial.print(",\"mix\":"); Serial.print(overlayMix);
  Serial.print(",\"td_pct\":"); Serial.print(overlayDuty*100.0f);
  Serial.print(",\"running\":"); Serial.print(driveTimerOn?"true":"false");
  Serial.println("}}");
}

void emit_round(){
  uint32_t t=micros();
  int32_t c0=ads_read_coil(0), c1=ads_read_coil(1), c2=ads_read_coil(2);
  float ph; noInterrupts(); ph=phase; interrupts();
  Serial.print("{\"t_us\":"); Serial.print(t);
  Serial.print(",\"seq\":"); Serial.print(seq++);
  Serial.print(",\"ph\":"); Serial.print(ph,5);
  Serial.print(",\"ch\":["); Serial.print(c0); Serial.print(',');
  Serial.print(c1); Serial.print(','); Serial.print(c2); Serial.println("]}");
}

// read a coil AND accumulate drive-referenced I/Q against the base drive phase
void lockin_accum(int ci){
  int32_t v = ads_read_coil(ci);
  float ph; noInterrupts(); ph = phase; interrupts();   // the DRIVE's own base phase, now
  liI[ci] += (double)v * cosf(ph);
  liQ[ci] += (double)v * sinf(ph);
  liN[ci]++;
}

void emit_lockin(){
  Serial.print("{\"li\":1,\"t_us\":"); Serial.print(micros());
  Serial.print(",\"seq\":"); Serial.print(li_seq++);
  Serial.print(",\"win_ms\":"); Serial.print(li_window_ms);
  Serial.print(",\"base_hz\":"); Serial.print(baseFreq);
  for(int ci=0; ci<3; ci++){
    double I=liI[ci], Q=liQ[ci]; long nn=liN[ci];
    // realized phase of the coil relative to the drive (v=A cos(ph+phi) -> phi=-atan2(Q,I))
    float phi = nn ? -atan2f((float)Q,(float)I)*180.0f/PI_F : 0.0f;
    float mag = nn ? 2.0f*sqrtf((float)(I*I+Q*Q))/nn : 0.0f;
    Serial.print(",\"c"); Serial.print(ci); Serial.print("\":{\"phi\":");
    Serial.print(phi,2); Serial.print(",\"mag\":"); Serial.print(mag,2);
    Serial.print(",\"n\":"); Serial.print(nn); Serial.print("}");
    liI[ci]=liQ[ci]=0; liN[ci]=0;
  }
  Serial.println("}");
}

void handle_line(char*line){
  if (line[0]=='I' && line[1]=='W'){ long v=atol(line+2); if(v>=50 && v<=60000){ li_window_ms=v; }
    Serial.print("R IWIN "); Serial.println(li_window_ms); return; }
  if(line[0]=='T'&&line[1]=='M'){ overlayMix=atoi(line+2); Serial.print("R TMIX "); Serial.println(overlayMix); return; }
  if(line[0]=='T'&&line[1]=='D'){ float d=atof(line+2)/100.0f; overlayDuty=d<0?0:(d>1?1:d);
    Serial.print("R TDUTY "); Serial.println(overlayDuty*100.0f); return; }
  if(line[0]=='D'&&line[1]=='M'){ int k,v; if(sscanf(line+2,"%d %d",&k,&v)==2&&k>=0&&k<N_COILS){
    driveEn[k]=(v!=0); Serial.print("R DMASK "); Serial.print(k); Serial.print(' '); Serial.println(driveEn[k]?1:0);} return; }
  if(line[0]=='D'&&line[1]=='R'){ long v=atol(line+2); if(v>=2&&v<=30000){ sps=v; ads_init(); emit_header(); }
    else Serial.println("{\"err\":\"DR 2..30000\"}"); return; }
  switch(line[0]){
    case 'P': Serial.print("R PONG ads1256+drive v2 "); Serial.print(sps);
      Serial.print(" PGA"); Serial.print(pga); Serial.print(" mode"); Serial.println(driveMode); break;
    case 'G': streaming=true; seq=0; emit_header(); break;
    case 'g': streaming=false; Serial.println("R STREAMOFF"); break;
    case 'Y': lockin_stream=true; streaming=false; li_seq=0;
              for(int i=0;i<3;i++){liI[i]=liQ[i]=0;liN[i]=0;} li_since=0;
              emit_header(); Serial.println("R LOCKIN on"); break;
    case 'y': lockin_stream=false; Serial.println("R LOCKIN off"); break;
    case 'x': streaming=false; lockin_stream=false; driveStopAll(); Serial.println("R LOCKED off"); break;
    case 'C': emit_round(); break;
    case 'I': ads_init(); Serial.println("R ADSINIT"); break;
    case 'D': ads_diag(); break;
    case 'Q': {  // live ADCON write/readback test
      Serial.print("{\"adcon_before\":"); Serial.print(ads_rreg(REG_ADCON));
      ads_wait_drdy(); ads_wreg(REG_ADCON, 0x06);  delayMicroseconds(100);
      Serial.print(",\"after_0x06\":"); Serial.print(ads_rreg(REG_ADCON));
      ads_wait_drdy(); ads_wreg(REG_ADCON, 0x26);  delayMicroseconds(100);
      Serial.print(",\"after_0x26\":"); Serial.print(ads_rreg(REG_ADCON));
      ads_wait_drdy(); ads_wreg(REG_DRATE, 0x82);   delayMicroseconds(100); // control: DRATE write
      Serial.print(",\"drate_after_0x82\":"); Serial.print(ads_rreg(REG_DRATE));
      Serial.println("}");
      break; }
    case 'W': {   // watch DRDY for 1 s: count transitions, min/max — is the chip converting?
      uint32_t t0=millis(); int last=digitalReadFast(PIN_DRDY); int trans=0, lo=0, hi=0;
      while(millis()-t0<1000){ int v=digitalReadFast(PIN_DRDY); if(v)hi++; else lo++;
        if(v!=last){ trans++; last=v; } }
      Serial.print("{\"drdy_watch\":1,\"transitions\":"); Serial.print(trans);
      Serial.print(",\"samples_low\":"); Serial.print(lo);
      Serial.print(",\"samples_high\":"); Serial.print(hi); Serial.println("}");
      break; }
    case 'Z': ads_cmd(CMD_SELFCAL); ads_wait_drdy(500000); Serial.println("R SELFCAL"); break;
    case 'B': {  // bit-bang SPI test: read STATUS register via GPIO, bypass LPSPI4 entirely
      SPI.end();  // release hardware SPI pins
      pinMode(PIN_SCLK, OUTPUT); digitalWriteFast(PIN_SCLK, LOW);  // SPI MODE 1: idle LOW
      pinMode(PIN_DIN, OUTPUT);  digitalWriteFast(PIN_DIN, LOW);
      pinMode(PIN_DOUT, INPUT);
      pinMode(PIN_CS, OUTPUT);   digitalWriteFast(PIN_CS, HIGH);
      delay(1);
      // wait for DRDY LOW
      elapsedMicros tw; while(digitalReadFast(PIN_DRDY) && tw<200000);
      // send SDATAC (0x0F) first
      digitalWriteFast(PIN_CS, LOW); delayMicroseconds(5);
      for(int bit=7; bit>=0; bit--){
        digitalWriteFast(PIN_DIN, (0x0F>>bit)&1);
        delayMicroseconds(2);
        digitalWriteFast(PIN_SCLK, HIGH); delayMicroseconds(5);
        digitalWriteFast(PIN_SCLK, LOW);  delayMicroseconds(5);
      }
      digitalWriteFast(PIN_CS, HIGH); delayMicroseconds(50);
      // wait DRDY again
      tw=0; while(digitalReadFast(PIN_DRDY) && tw<200000);
      // RREG STATUS: send 0x10, 0x00, then read 1 byte
      digitalWriteFast(PIN_CS, LOW); delayMicroseconds(5);
      uint8_t txbytes[2] = {0x10, 0x00};
      for(int b=0; b<2; b++){
        for(int bit=7; bit>=0; bit--){
          digitalWriteFast(PIN_DIN, (txbytes[b]>>bit)&1);
          delayMicroseconds(2);
          digitalWriteFast(PIN_SCLK, HIGH); delayMicroseconds(5);
          digitalWriteFast(PIN_SCLK, LOW);  delayMicroseconds(5);
        }
      }
      delayMicroseconds(20);   // t6
      uint8_t rx=0;
      for(int bit=7; bit>=0; bit--){
        digitalWriteFast(PIN_SCLK, HIGH); delayMicroseconds(5);
        if(digitalReadFast(PIN_DOUT)) rx |= (1<<bit);
        digitalWriteFast(PIN_SCLK, LOW);  delayMicroseconds(5);
      }
      digitalWriteFast(PIN_CS, HIGH);
      Serial.print("{\"bitbang\":1,\"STATUS\":"); Serial.print(rx);
      Serial.print(",\"chip_id\":"); Serial.print(rx>>4);
      Serial.print(",\"DOUT_now\":"); Serial.print(digitalReadFast(PIN_DOUT));
      Serial.print(",\"DRDY_now\":"); Serial.print(digitalReadFast(PIN_DRDY));
      Serial.println("}");
      // restore hardware SPI
      SPI.begin();
      pinMode(PIN_CS, OUTPUT); digitalWriteFast(PIN_CS, HIGH);
      break; }
    case 'L':{ float f=atof(line+1); if(f>0&&f<=30000){ setBaseFreq(f); driveStart();
      Serial.print("R LOCK "); Serial.println(f); emit_header(); } else Serial.println("{\"err\":\"L freq\"}"); break; }
    case 'M': applyMode(atoi(line+1)); Serial.print("R MODE "); Serial.println(driveMode); break;
    case 'K': singleK=constrain(atoi(line+1),0,N_COILS-1); Serial.print("R K "); Serial.println(singleK); break;
    case 'U': customUnitRad=atof(line+1)*TWO_PI_F/360.0f; Serial.println("R UNIT"); break;
    case 'O':{ int k; float d; if(sscanf(line+1,"%d %f",&k,&d)==2&&k>=0&&k<N_COILS){
      coilOff[k]=d*TWO_PI_F/360.0f; Serial.print("R OFF "); Serial.print(k); Serial.print(' '); Serial.println(d);} break; }
    case 'T':{ ovlFreq=atof(line+1); noInterrupts(); dphi2=(ovlFreq>0)?TWO_PI_F*ovlFreq/FS:0; phase2=0; interrupts();
      Serial.print("R TONE2 "); Serial.println(ovlFreq); break; }
    case 'V':{ long g=atol(line+1); // PGA via 'PGA' handled below; keep 'V' as no-op range note
      Serial.println("R OK"); break; }
    default:
      if(!strncmp(line,"PGA",3)){ long g=atol(line+3);
        if(g==1||g==2||g==4||g==8||g==16||g==32||g==64){ pga=g; ads_init(); emit_header(); }
        else Serial.println("{\"err\":\"PGA 1,2,4,8,16,32,64\"}"); }
      break;
  }
}

void setup(){
  pinMode(PIN_CS,OUTPUT); digitalWriteFast(PIN_CS,HIGH);
  pinMode(PIN_RST,OUTPUT); digitalWriteFast(PIN_RST,HIGH);
  pinMode(PIN_PDWN,OUTPUT); digitalWriteFast(PIN_PDWN,HIGH);  // not powered down
  pinMode(PIN_DRDY,INPUT);
  for(int k=0;k<N_COILS;k++){ pinMode(DRIVE_PINS[k],OUTPUT); digitalWriteFast(DRIVE_PINS[k],LOW); }
  SPI.begin();
  Serial.begin(115200);
  delay(2000);
  ads_init();
  emit_header();
}

char buf[48]; int blen=0;
void loop(){
  while(Serial.available()){
    char c=Serial.read();
    if(c=='\n'||c=='\r'){ if(blen){ buf[blen]=0; handle_line(buf); blen=0; } }
    else if(blen<47) buf[blen++]=c;
  }
  if(lockin_stream){
    lockin_accum(0); lockin_accum(1); lockin_accum(2);   // drive-referenced I/Q per coil
    if(li_since >= li_window_ms){ li_since = 0; emit_lockin(); }
  }
  else if(streaming) emit_round();   // free-run raw: as fast as settled round-robin allows
}
