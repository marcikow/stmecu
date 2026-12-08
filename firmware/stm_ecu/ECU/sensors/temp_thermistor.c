#include "sensors/temp_thermistor.h"
#include "adc.h"
#include <math.h>

#define THERM_PULLUP_OHM 10000.0f
#define THERM_R0_OHM 10000.0f
#define THERM_T0_KELVIN 298.15f
#define THERM_BETA 3950.0f
#define ADC_MAX_VALUE 4095.0f

void temp_thermistor_init(void)
{
	HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
}

uint16_t temp_thermistor_read_raw(void)
{
	uint16_t raw = 0;

	HAL_ADC_Start(&hadc1);
	if (HAL_ADC_PollForConversion(&hadc1, 10U) == HAL_OK)
	{
		raw = (uint16_t)HAL_ADC_GetValue(&hadc1);
	}
	HAL_ADC_Stop(&hadc1);

	return raw;
}

float temp_thermistor_read_c(void)
{
	uint16_t raw = temp_thermistor_read_raw();

	if (raw == 0U || raw >= 4095U)
	{
		return -99.9f;
	}

	float r_ntc = THERM_PULLUP_OHM * ((float)raw / (ADC_MAX_VALUE - (float)raw));

	/* Rownanie Steinharta-Harta (z parametrem Beta) */

	float inv_t = (1.0f / THERM_T0_KELVIN) + (1.0f / THERM_BETA) * logf(r_ntc / THERM_R0_OHM);
	float temp_k = 1.0f /inv_t;

	return temp_k - 273.15f;
}
