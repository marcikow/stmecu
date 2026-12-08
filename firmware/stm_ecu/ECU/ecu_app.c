#include "ecu_app.h"
#include "main.h"
#include "sensors/temp_thermistor.h"
#include <stdio.h>

static uint32_t last_heartbeat_ms = 0;

void ecu_init(void)
{
	last_heartbeat_ms = HAL_GetTick();
	temp_thermistor_init();
}

void ecu_loop(void)
{
	uint32_t now = HAL_GetTick();

	if ((now - last_heartbeat_ms) >= 500U)
	{
		last_heartbeat_ms = now;
		BSP_LED_Toggle(LED_GREEN);

		uint16_t raw = temp_thermistor_read_raw();
		float temp_c = temp_thermistor_read_c();

		int temp_x10 = (int)(temp_c * 10.0f);
		int whole = temp_x10 / 10;
		int frac = (temp_x10 < 0 ? -temp_x10 : temp_x10) % 10;

		char msg[80];
		int len = snprintf(msg, sizeof(msg), "ADC: %u | Bottom Temp: %d.%d C\r\n", raw, whole, frac);
		if (len > 0)
		{
			HAL_UART_Transmit(&hcom_uart[COM1], (uint8_t *)msg, (uint16_t)len, 50);
		}
	}
}
