"""home automation values"""
# maximum number of characters of the name of a device, of its role, of its protocol, of its program, of its manufacturer, of its model and of its values
MAX_HOME_AUTOMATION_NAME_LENGTH = 100

# maximum number of characters of the address of a device
MAX_HOME_AUTOMATION_ADDRESS_LENGTH = 200

# maximum number of characters of the key of a value of a device
MAX_HOME_AUTOMATION_VALUE_KEY_LENGTH = 200

# maximum number of characters of a value of a device, when it is a text
MAX_HOME_AUTOMATION_VALUE_TEXT_LENGTH = 1000

# roles proposed for a device: what it does in the domicile (any other text is accepted, a mod can use its own roles)
HOME_AUTOMATION_ROLE_LIGHTING = "lighting"
HOME_AUTOMATION_ROLE_DOOR_OPENING = "doorOpening"
HOME_AUTOMATION_ROLE_GATE_OPENING = "gateOpening"
HOME_AUTOMATION_ROLE_SHUTTER = "shutter"
HOME_AUTOMATION_ROLE_HEATING = "heating"
HOME_AUTOMATION_ROLE_VENTILATION = "ventilation"
HOME_AUTOMATION_ROLE_WATERING = "watering"
HOME_AUTOMATION_ROLE_SOCKET = "socket"
HOME_AUTOMATION_ROLE_ALARM = "alarm"
HOME_AUTOMATION_ROLE_MEASURE = "measure"
HOME_AUTOMATION_ROLE_LOCKING = "locking"
HOME_AUTOMATION_ROLES = [HOME_AUTOMATION_ROLE_LIGHTING, HOME_AUTOMATION_ROLE_DOOR_OPENING, HOME_AUTOMATION_ROLE_GATE_OPENING, HOME_AUTOMATION_ROLE_SHUTTER, HOME_AUTOMATION_ROLE_HEATING, HOME_AUTOMATION_ROLE_VENTILATION, HOME_AUTOMATION_ROLE_WATERING, HOME_AUTOMATION_ROLE_SOCKET, HOME_AUTOMATION_ROLE_ALARM, HOME_AUTOMATION_ROLE_MEASURE, HOME_AUTOMATION_ROLE_LOCKING]

# duration (in seconds) given to a device for confirm a content asked, and for give its first answer after the start of the monitor
HOME_AUTOMATION_ANSWER_LIMIT = 60.0

# duration (in seconds) without any sign of a device before the alert: a sensor with a battery can sleep for hours
HOME_AUTOMATION_SILENCE_LIMIT = 86400.0

# states of a device watched by a home automation device monitor
HOME_AUTOMATION_DEVICE_UNKNOWN = "unknown"
HOME_AUTOMATION_DEVICE_REACHABLE = "reachable"
HOME_AUTOMATION_DEVICE_UNREACHABLE = "unreachable"

# keys of the values that the classes of devices of the core give to their devices
HOME_AUTOMATION_VALUE_ON = "on"
HOME_AUTOMATION_VALUE_BRIGHTNESS = "brightness"
HOME_AUTOMATION_VALUE_COLOR = "color"
HOME_AUTOMATION_VALUE_DETECTED = "detected"
HOME_AUTOMATION_VALUE_MEASURE = "measure"
HOME_AUTOMATION_VALUE_POSITION = "position"
HOME_AUTOMATION_VALUE_MOVEMENT = "movement"
HOME_AUTOMATION_VALUE_DOOR_LOCKED = "doorLocked"
HOME_AUTOMATION_VALUE_JAMMED = "jammed"
HOME_AUTOMATION_VALUE_WANTED_TEMPERATURE = "wantedTemperature"
HOME_AUTOMATION_VALUE_THERMOSTAT_MODE = "thermostatMode"
HOME_AUTOMATION_VALUE_HEATING = "heating"
HOME_AUTOMATION_VALUE_VALVE_OPEN = "valveOpen"
HOME_AUTOMATION_VALUE_VOLUME = "volume"

# keys which are also types of measure: a plug and a thermostat measure their place like a sensor, see PlaceTool
HOME_AUTOMATION_VALUE_POWER = "power"
HOME_AUTOMATION_VALUE_ENERGY = "energy"
HOME_AUTOMATION_VALUE_TEMPERATURE = "temperature"

# limits of the brightness of a light, in %: the protocol converts them (0 to 99 for Z-Wave, 0 to 254 for Zigbee...)
MIN_LIGHT_BRIGHTNESS = 0
MAX_LIGHT_BRIGHTNESS = 100

# limits of the position of a cover, in %: 0 is closed, 100 is open
MIN_COVER_POSITION = 0
MAX_COVER_POSITION = 100

# movements of a cover, and their names shown to the user
COVER_OPENING = "opening"
COVER_CLOSING = "closing"
COVER_STOPPED = "stopped"
COVER_MOVEMENTS_CHOICES = [
    {"value": COVER_OPENING, "name": "opening"},
    {"value": COVER_STOPPED, "name": "stopped"},
    {"value": COVER_CLOSING, "name": "closing"}
]
COVER_MOVEMENTS = [choice["value"] for choice in COVER_MOVEMENTS_CHOICES]

# types proposed for a cover (any other text is accepted)
COVER_SHUTTER = "shutter"
COVER_BLIND = "blind"
COVER_CURTAIN = "curtain"
COVER_AWNING = "awning"
COVER_GARAGE_DOOR = "garageDoor"
COVER_GATE = "gate"
COVER_TYPES = [COVER_SHUTTER, COVER_BLIND, COVER_CURTAIN, COVER_AWNING, COVER_GARAGE_DOOR, COVER_GATE]

# covers which are not shutters: an order given to all the shutters must not open the domicile
COVER_ROLES = {COVER_GARAGE_DOOR: HOME_AUTOMATION_ROLE_GATE_OPENING, COVER_GATE: HOME_AUTOMATION_ROLE_GATE_OPENING}

# usual limits of the wanted temperature of a thermostat, in °C (float: the thermostat accepts 19.5)
MIN_WANTED_TEMPERATURE = 5.0
MAX_WANTED_TEMPERATURE = 30.0

# modes of a thermostat, and their names shown to the user
THERMOSTAT_OFF = "off"
THERMOSTAT_HEAT = "heat"
THERMOSTAT_COOL = "cool"
THERMOSTAT_AUTO = "auto"
THERMOSTAT_MODES_CHOICES = [
    {"value": THERMOSTAT_OFF, "name": "off"},
    {"value": THERMOSTAT_HEAT, "name": "heat"},
    {"value": THERMOSTAT_COOL, "name": "cool"},
    {"value": THERMOSTAT_AUTO, "name": "auto"}
]
THERMOSTAT_MODES = [choice["value"] for choice in THERMOSTAT_MODES_CHOICES]

# types proposed for a valve: what goes through it (any other text is accepted)
VALVE_WATER = "water"
VALVE_GAS = "gas"
VALVE_WATERING = "watering"
VALVE_HEATING = "heating"
VALVE_TYPES = [VALVE_WATER, VALVE_GAS, VALVE_WATERING, VALVE_HEATING]

# limits of the volume of a siren, in %
MIN_SIREN_VOLUME = 0
MAX_SIREN_VOLUME = 100

# types proposed for a sensor which only answers yes or no: what it detects (any other text is accepted)
BINARY_SENSOR_MOTION = "motion"
BINARY_SENSOR_PRESENCE = "presence"
BINARY_SENSOR_DOOR = "door"
BINARY_SENSOR_WINDOW = "window"
BINARY_SENSOR_LEAK = "leak"
BINARY_SENSOR_SMOKE = "smoke"
BINARY_SENSOR_GAS = "gas"
BINARY_SENSOR_VIBRATION = "vibration"
BINARY_SENSOR_TYPES = [BINARY_SENSOR_MOTION, BINARY_SENSOR_PRESENCE, BINARY_SENSOR_DOOR, BINARY_SENSOR_WINDOW, BINARY_SENSOR_LEAK, BINARY_SENSOR_SMOKE, BINARY_SENSOR_GAS, BINARY_SENSOR_VIBRATION]

# types proposed for a sensor which gives a number: what it measures (any other text is accepted)
MEASURE_SENSOR_TEMPERATURE = "temperature"
MEASURE_SENSOR_HUMIDITY = "humidity"
MEASURE_SENSOR_LUMINOSITY = "luminosity"
MEASURE_SENSOR_PRESSURE = "pressure"
MEASURE_SENSOR_POWER = "power"
MEASURE_SENSOR_ENERGY = "energy"
MEASURE_SENSOR_AIR_QUALITY = "airQuality"

# usual unit of each type of measure
MEASURE_SENSOR_UNITS = {MEASURE_SENSOR_TEMPERATURE: "°C", MEASURE_SENSOR_HUMIDITY: "%", MEASURE_SENSOR_LUMINOSITY: "lx", MEASURE_SENSOR_PRESSURE: "hPa", MEASURE_SENSOR_POWER: "W", MEASURE_SENSOR_ENERGY: "kWh", MEASURE_SENSOR_AIR_QUALITY: "ppm"}
MEASURE_SENSOR_TYPES = list(MEASURE_SENSOR_UNITS)

# measures which are added when a place has several sensors: two sockets of 100 W use 200 W. The others give their average
MEASURE_SENSOR_SUMMED_TYPES = [MEASURE_SENSOR_POWER, MEASURE_SENSOR_ENERGY]

# change of a measure of a place which deserves an event: a smaller one is only the hesitation of the sensors (0: each change)
MEASURE_SENSOR_STEPS = {MEASURE_SENSOR_TEMPERATURE: 0.1, MEASURE_SENSOR_HUMIDITY: 1, MEASURE_SENSOR_LUMINOSITY: 10, MEASURE_SENSOR_PRESSURE: 1, MEASURE_SENSOR_POWER: 5, MEASURE_SENSOR_ENERGY: 0.1, MEASURE_SENSOR_AIR_QUALITY: 25}

# units converted before the calculation of the measure of a place: number * factor + offset gives the number in the other unit
MEASURE_UNIT_CONVERSIONS = {
    "°F": {"unit": "°C", "factor": 5 / 9, "offset": -160 / 9},
    "kW": {"unit": "W", "factor": 1000, "offset": 0},
    "Wh": {"unit": "kWh", "factor": 0.001, "offset": 0}
}

# number of decimals kept in the measure of a place
PLACE_MEASURE_DECIMALS = 2

# buttons of a remote control: key of their values (button1, button2...) and maximum number of buttons
HOME_AUTOMATION_VALUE_BUTTON = "button"
MAX_REMOTE_CONTROLLER_BUTTONS = 100

# gestures on a button: a real remote control does not know all of them
BUTTON_SHORT_PRESS = "shortPress"
BUTTON_DOUBLE_PRESS = "doublePress"
BUTTON_TRIPLE_PRESS = "triplePress"
BUTTON_LONG_PRESS = "longPress"
BUTTON_RELEASE = "release"
BUTTON_SWIPE_UP = "swipeUp"
BUTTON_SWIPE_DOWN = "swipeDown"

# gestures and their names shown to the user, the release comes after a long press
BUTTON_GESTURES_CHOICES = [
    {"value": BUTTON_SHORT_PRESS, "name": "short press"},
    {"value": BUTTON_DOUBLE_PRESS, "name": "double press"},
    {"value": BUTTON_TRIPLE_PRESS, "name": "triple press"},
    {"value": BUTTON_LONG_PRESS, "name": "long press"},
    {"value": BUTTON_RELEASE, "name": "release"},
    {"value": BUTTON_SWIPE_UP, "name": "swipe up"},
    {"value": BUTTON_SWIPE_DOWN, "name": "swipe down"}
]
BUTTON_GESTURES = [choice["value"] for choice in BUTTON_GESTURES_CHOICES]

# names of the protocols written in the core (a mod can add its own ones: any other text is accepted)
HOME_AUTOMATION_PROTOCOL_ZWAVE = "zwave"

# Z-Wave: numbers of the devices of a network (the ones between the two ranges are reserved, the second range is Z-Wave Long Range)
MAX_ZWAVE_NODE_ID = 232
MIN_ZWAVE_LONG_RANGE_NODE_ID = 256
MAX_ZWAVE_LONG_RANGE_NODE_ID = 4000

# Z-Wave: maximum number of endpoints of a device, and maximum value of the numbers of its manufacturer and of its model
MAX_ZWAVE_ENDPOINTS = 127
MAX_ZWAVE_IDENTIFIER = 65535

# Z-Wave: security of the messages of a device, "" if it is unknown. Never the keys: they stay in the program which controls the network
ZWAVE_SECURITY_NONE = "none"
ZWAVE_SECURITY_S0 = "s0"
ZWAVE_SECURITY_S2_UNAUTHENTICATED = "s2Unauthenticated"
ZWAVE_SECURITY_S2_AUTHENTICATED = "s2Authenticated"
ZWAVE_SECURITY_S2_ACCESS_CONTROL = "s2AccessControl"
ZWAVE_SECURITY_CLASSES = [ZWAVE_SECURITY_NONE, ZWAVE_SECURITY_S0, ZWAVE_SECURITY_S2_UNAUTHENTICATED, ZWAVE_SECURITY_S2_AUTHENTICATED, ZWAVE_SECURITY_S2_ACCESS_CONTROL]

# name of the HomeAutomationDeviceManager given to the scenarios, see add_program_manager of ScenarioManager
HOME_AUTOMATION_DEVICE_MANAGER = "homeAutomationDeviceManager"

# status of a protocol: only a started protocol speaks to its devices
PROTOCOL_STOPPED = "stopped"
PROTOCOL_STARTING = "starting"
PROTOCOL_STARTED = "started"
PROTOCOL_STOPPING = "stopping"
PROTOCOL_CONNECTION_LOST = "connectionLost"

# durations (in seconds) between two tries for start again a protocol: the first one, doubled after each failure, and the longest one
PROTOCOL_RETRY_INTERVAL = 10.0
PROTOCOL_MAX_RETRY_INTERVAL = 300.0

# number of failed tries before the alert: a USB key plugged again quickly is not signaled
PROTOCOL_ALERT_ATTEMPTS = 3

# search of new devices, durations in seconds: the normal one and the longest one (during a search, a network can accept any device)
PROTOCOL_SEARCH_DURATION = 60.0
PROTOCOL_MAX_SEARCH_DURATION = 600.0

# maximum number of new devices which wait for the choice of the user, for each protocol
PROTOCOL_MAX_NEW_DEVICES = 100
