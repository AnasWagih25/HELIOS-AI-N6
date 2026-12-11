#pragma once
#include <Wire.h>
namespace Helios {
struct MotionSample {float axG,ayG,azG,gxDps,gyDps,gzDps;};
class MotionSensor {
    static constexpr uint8_t address = 0x6B;
    bool initialized = false;
    bool reg(uint8_t r,uint8_t* data,size_t n){
        Wire.beginTransmission(address);Wire.write(r);
        if(Wire.endTransmission(false) || Wire.requestFrom(address,n)!=n)return false;
        for(size_t i=0;i<n;i++)data[i]=Wire.read();
        return true;
    }
    bool config(uint8_t reg,uint8_t value){
        Wire.beginTransmission(address);Wire.write(reg);Wire.write(value);return Wire.endTransmission()==0;
    }
public:
    bool begin(){
        Wire.begin();
        uint8_t id = 0;
        initialized = reg(0x0f, &id, 1) && id == 0x6a
            && config(0x12, 0x44) && config(0x10, 0x40) && config(0x11, 0x40);
        return initialized;
    }
    bool read(MotionSample &sample){
        uint8_t status,data[12];
        if(!initialized || !reg(0x1e,&status,1) || (status&3)!=3 || !reg(0x22,data,12))return false;
        int16_t raw[6];
        for(unsigned i=0;i<6;i++)raw[i]=int16_t(data[2*i]|(uint16_t(data[2*i+1])<<8));
        sample={raw[3]*0.000061f,raw[4]*0.000061f,raw[5]*0.000061f,raw[0]*0.00875f,raw[1]*0.00875f,raw[2]*0.00875f};
        return true;
    }
};
}
