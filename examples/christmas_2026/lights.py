import cptkip.config.configuration as config

FLICKER = "flicker"
BLINK = "blink"

LIGHTS = [
    {
        "pin": config.TOP_LEFT_LED_PIN,
        "enabled": True,
        "animation": BLINK,
    },
    {
        "pin": config.TOP_CENTRE_LED_PIN,
        "enabled": True,
        "animation": BLINK,
    },
    {
        "pin": config.TOP_RIGHT_LED_PIN,
        "enabled": True,
        "animation": BLINK,
        "frequency": 20,
    },
    {
        "pin": config.MIDDLE_LEFT_LED_PIN,
        "enabled": True,
        "animation": BLINK,
    },
    {
        "pin": config.MIDDLE_CENTRE_LED_PIN,
        "enabled": True,
        "animation": FLICKER,
    },
    {
        "pin": config.MIDDLE_RIGHT_LED_PIN,
        "enabled": True,
        "animation": FLICKER,
    },
    {
        "pin": config.BOTTOM_LEFT_LED_PIN,
        "enabled": True,
        "animation": FLICKER,
    },
    {
        "pin": config.BOTTOM_CENTRE_LED_PIN,
        "enabled": True,
        "animation": FLICKER,
    },
    {
        "pin": config.BOTTOM_RIGHT_LED_PIN,
        "enabled": True,
        "animation": FLICKER,
        "speed": 0.1,
        "base": 50,
        "flame": 205,
    },
]
