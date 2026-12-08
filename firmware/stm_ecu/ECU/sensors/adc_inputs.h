#ifndef SENSORS_ADC_INPUTS_H
#define SENSORS_ADC_INPUTS_H

#include <stdint.h>

typedef enum
{
	ADC_CH_BOTTOM_TEMP = 0,
	ADC_CH_HEAD_TEMP = 1,
	ADC_CH_COUNT
} AdcChannel_t;

void adc_inputs_init(void);
uint16_t adc_inputs_get_raw(AdcChannel_t channel);

#endif
