#include "sensors/adc_inputs.h"
#include "adc.h"

static volatile uint16_t adc_buf[ADC_CH_COUNT] = {0};

void adc_inputs_init(void)
{
	HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
	HAL_ADC_Start_DMA(&hadc1, (uint32_t *)(uintptr_t)adc_buf, ADC_CH_COUNT);
}

uint16_t adc_inputs_get_raw(AdcChannel_t channel)
{
	if (channel >= ADC_CH_COUNT)
	{
		return 0U;
	}
	return adc_buf[channel];
}
