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
HOME_AUTOMATION_ROLES = [HOME_AUTOMATION_ROLE_LIGHTING, HOME_AUTOMATION_ROLE_DOOR_OPENING, HOME_AUTOMATION_ROLE_GATE_OPENING, HOME_AUTOMATION_ROLE_SHUTTER, HOME_AUTOMATION_ROLE_HEATING, HOME_AUTOMATION_ROLE_VENTILATION, HOME_AUTOMATION_ROLE_WATERING, HOME_AUTOMATION_ROLE_SOCKET, HOME_AUTOMATION_ROLE_ALARM, HOME_AUTOMATION_ROLE_MEASURE]

# duration (in seconds) given to a device for confirm a content asked, and for give its first answer after the start of the monitor
HOME_AUTOMATION_ANSWER_LIMIT = 60.0

# duration (in seconds) without any sign of a device before the alert: a sensor with a battery can sleep for hours
HOME_AUTOMATION_SILENCE_LIMIT = 86400.0

# states of a device watched by a home automation device monitor
HOME_AUTOMATION_DEVICE_UNKNOWN = "unknown"
HOME_AUTOMATION_DEVICE_REACHABLE = "reachable"
HOME_AUTOMATION_DEVICE_UNREACHABLE = "unreachable"
