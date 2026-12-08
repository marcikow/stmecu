#ifndef SENSORS_TEMP_THERMISTOR_H
#define SENSORS_TEMP_THERMISTOR_H

#include <stdint.h>

typedef struct
{
	float pullup_ohm;
	float r0_ohm;
	float t0_kelvin;
	float beta;
} ThermistorConfig_t;

float temp_thermistor_raw_to_c(uint16_t raw, const ThermistorConfig_t *cfg);

#endif /* SENSORS_TEMP_THERMISTOR_H */
