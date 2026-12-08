#include "sensors/temp_thermistor.h"
#include "adc.h"
#include <math.h>

#define ADC_MAX_VALUE 4095.0f

float temp_thermistor_raw_to_c(uint16_t raw, const ThermistorConfig_t *cfg)
{

	if (cfg == NULL || raw == 0U || raw >= 4095U)
	{
		return -99.9f;
	}

	float r_ntc = cfg->pullup_ohm * ((float)raw / (ADC_MAX_VALUE - (float)raw));

	/* Rownanie Steinharta-Harta (z parametrem Beta) */
	float inv_t = (1.0f / cfg->t0_kelvin) + (1.0f / cfg->beta) * logf(r_ntc / cfg->r0_ohm);
	float temp_k = 1.0f /inv_t;

	return temp_k - 273.15f;
}
