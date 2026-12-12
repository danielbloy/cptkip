# The configuration report, used by cptkip.config.configuration.report(). It lives in
# its own module so that its code and strings are only loaded into RAM when a report
# is wanted (at LOG_LEVEL INFO or above, or when report() is called).


def report() -> None:
    """
    Prints which configuration files were loaded and which devices are configured.
    """
    import cptkip.config.configuration as config

    print("Config file loaded." if config._config_loaded else "No config file found.")
    print("Device file loaded." if config._device_loaded else "No device file found.")

    # print() with multiple args avoids building temporary strings.
    if config.LED_PIN:
        print("LED pin", config.LED_PIN)
    else:
        print("LED not configured")

    if config.BUTTON_PIN:
        print("Button pin", config.BUTTON_PIN)
    else:
        print("Button not configured")

    if config.BUZZER_PIN:
        print("Buzzer pin", config.BUZZER_PIN)
    else:
        print("Buzzer not configured")

    if config.PIXELS_PIN:
        print("Pixels pin", config.PIXELS_PIN)
    else:
        print("Pixels not configured")

    if config.I2S_BIT_CLOCK and config.I2S_LEFT_RIGHT_CLOCK and config.I2S_DATA:
        print("I2S audio pins", config.I2S_BIT_CLOCK, config.I2S_LEFT_RIGHT_CLOCK, config.I2S_DATA)
    else:
        print("I2S audio not configured")
