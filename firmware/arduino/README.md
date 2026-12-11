# Helios onboard IMU

Use this header with the Helios Arduino core and its sensor-bus Wire implementation. Replace the installed HeliosBoard library’s src/HeliosMotion.h with this version for PCB 175240c4. Include HeliosMotion.h in the sketch, construct a Helios::MotionSensor and check begin() before calling read(sample).

The driver addresses the onboard LSM6DSL at 7-bit 0x6B. Its WHO_AM_I register (0x0F) returns 0x6A. The stock B-CAMS-IMX module’s IMU uses address 0x6A. Use the previous driver for older Helios boards with SA0 grounded. The current Helios Arduino camera-preview implementation reserves the sensor I²C controller after preview starts. Simultaneous preview and motion reads require coordinated bus access in that firmware.
