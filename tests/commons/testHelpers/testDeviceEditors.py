"""
    tools shared by the tests of the elements which change a device
"""

"""core imports"""
from globalValues import *
from classes.homeAutomation.domiciles.places.rooms.room import Room
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLightBulb import RgbLightBulb
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import HomeAutomationDeviceBooleanValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceChoiceValue import HomeAutomationDeviceChoiceValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceColorValue import HomeAutomationDeviceColorValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceTextValue import HomeAutomationDeviceTextValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiSensor import MultiSensor
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import BinarySensor
from classes.homeAutomation.homeAutomationDevices.sensors.measureSensor import MeasureSensor
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.storages.elementStorage import ElementStorage

# secret of a value, which must never be shown
SECRET_CODE = "code-secret-5678"

MODES = [{"value": 0, "name": "Last state"}, {"value": 1, "name": "Always on"}]

def create_value(valueClass: type, key: str, confirmed=None, isWritable: bool = True, isSecret: bool = False, isAdvanced: bool = False, **values):
    """
        method used for create a value of a device, which can be changed by default
    """
    return valueClass(homeAutomationDeviceValueKey=key, homeAutomationDeviceValueConfirmed=confirmed, homeAutomationDeviceValueIsWritable=isWritable, homeAutomationDeviceValueIsSecret=isSecret, homeAutomationDeviceValueIsAdvanced=isAdvanced, readOnly=False, **values)

def create_number(key: str, confirmed=None, minimum=None, maximum=None, unit: str = "", **values):
    """
        method used for create a number of a device
    """
    return create_value(HomeAutomationDeviceNumberValue, key, confirmed, homeAutomationDeviceNumberValueMinimum=minimum, homeAutomationDeviceNumberValueMaximum=maximum, homeAutomationDeviceNumberValueUnit=unit, **values)

def create_lamp():
    """
        method used for create a lamp with a value of each kind
    """
    lamp = RgbLightBulb(homeAutomationDeviceName="Ceiling", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceAddress="5", lightBulbSocket="E27", readOnly=False)

    for value in [create_value(HomeAutomationDeviceChoiceValue, "mode", 1, homeAutomationDeviceValueChoices=MODES),
                  create_number("power", 7.5, unit="W", isWritable=False),
                  create_value(HomeAutomationDeviceTextValue, "code", SECRET_CODE, isSecret=True),
                  create_number("fade", 300, 0, 60000, "ms", isAdvanced=True),
                  create_number("version", 3, isWritable=False, isAdvanced=True)]:
        assert lamp.add_value(value) == True

    return lamp

def create_sensor():
    """
        method used for create a device with two parts
    """
    parts = [BinarySensor(homeAutomationDeviceName="Motion", homeAutomationDeviceAddress="1", readOnly=False), MeasureSensor(homeAutomationDeviceName="Air", homeAutomationDeviceAddress="2", measureSensorType=MEASURE_SENSOR_TEMPERATURE, readOnly=False)]

    return MultiSensor(homeAutomationDeviceName="Multisensor", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceAddress="6", multiDeviceParts=parts, readOnly=False)

def create_rooms():
    return [Room(placeName=name, readOnly=False) for name in ["Kitchen", "Bedroom"]]

def create_manager(*devices):
    """
        method used for create a manager whose devices answer
    """
    manager = HomeAutomationDeviceManager(managerName="devices", readOnly=False)
    assert manager.open(ElementStorage(readOnly=False)) == True

    for device in devices:
        assert manager.add_device(device) == True
        assert manager.set_device_reachable(device.uuid) == True

    return manager
