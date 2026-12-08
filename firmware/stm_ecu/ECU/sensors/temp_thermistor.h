#ifndef SENSORS_TEMP_THERMISTOR_H
#define SENSORS_TEMP_THERMISTOR_H

#include <stdint.h>

void temp_thermistor_init(void);
uint16_t temp_thermistor_read_raw(void);
float temp_thermistor_read_c(void);

#endif /* SENSORS_TEMP_THERMISTOR_H */
