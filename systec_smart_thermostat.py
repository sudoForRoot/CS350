# Initialize I2C for temperature sensor
i2c = busio.I2C(board.SCL, board.SDA)
aht20 = adafruit_ahtx0.AHTx0(i2c)

# Initialize GPIO for LEDs and buttons
red_led = PWMOutputDevice(pin=RED_LED_PIN, frequency=1000)
blue_led = PWMOutputDevice(pin=BLUE_LED_PIN, frequency=1000)
mode_button = Button(MODE_BUTTON_PIN)
temp_up_button = Button(TEMP_UP_PIN)
temp_down_button = Button(TEMP_DOWN_PIN)

# State machine implementation
class ThermostatState(Enum):
    OFF = 0
    HEAT = 1
    COOL = 2

current_state = ThermostatState.OFF
set_temp = 72.0  # Default set point