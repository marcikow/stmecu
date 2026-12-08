#include "ecu_app.h"
#include "main.h"

static uint32_t last_heartbeat_ms = 0;

void ecu_init(void)
{
	last_heartbeat_ms = HAL_GetTick();
}

void ecu_loop(void)
{
	uint32_t now = HAL_GetTick();

	if ((now - last_heartbeat_ms) >= 500U)
	{
		last_heartbeat_ms = now;
		BSP_LED_Toggle(LED_GREEN);
	}
}
