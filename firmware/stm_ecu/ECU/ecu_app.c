#include "ecu_app.h"
#include "main.h"
#include "sensors/adc_inputs.h"
#include "sensors/temp_thermistor.h"
#include <stdio.h>

static uint32_t last_heartbeat_ms = 0;

static const ThermistorConfig_t therm_cfg = {
		.pullup_ohm = 10000.0f,
		.r0_ohm = 10000.0f,
		.t0_kelvin = 298.15f,
		.beta = 3950.0f
};

static void split_x10(float val, int *whole, int *frac)
{
	int x10 = (int)(val * 10.0f);
	*whole = x10 / 10;
	*frac = (x10 < 0 ? -x10 : x10) % 10;
}

void ecu_init(void)
{
	last_heartbeat_ms = HAL_GetTick();
	adc_inputs_init();
}

void ecu_loop(void)
{
	uint32_t now = HAL_GetTick();

	if ((now - last_heartbeat_ms) >= 500U)
	{
		last_heartbeat_ms = now;
		BSP_LED_Toggle(LED_GREEN);

		uint16_t raw_bt = adc_inputs_get_raw(ADC_CH_BOTTOM_TEMP);
		uint16_t raw_ht = adc_inputs_get_raw(ADC_CH_HEAD_TEMP);

		float bt_c = temp_thermistor_raw_to_c(raw_bt, &therm_cfg);
		float ht_c = temp_thermistor_raw_to_c(raw_ht, &therm_cfg);

		int bt_w, bt_f;
		int ht_w, ht_f;

		split_x10(bt_c, &bt_w, &bt_f);
		split_x10(ht_c, &ht_w, &ht_f);

		char msg[96];
		int len = snprintf(msg, sizeof(msg), "TELEM,RPM=0,MAP=0.0,TPS=0.0,BT=%d.%d,HT=%d.%d\r\n", bt_w, bt_f, ht_w, ht_f);
		if (len > 0)
		{
			HAL_UART_Transmit(&hcom_uart[COM1], (uint8_t *)msg, (uint16_t)len, 50);
		}
	}
}
