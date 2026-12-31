"""extra import"""
import unittest

"""core imports"""
from globalValues import BINARY_SENSOR_MOTION
from globalValues import MEASURE_SENSOR_HUMIDITY
from globalValues import MEASURE_SENSOR_TEMPERATURE
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiSensor import *
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import Relay
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.buttonController import ButtonController
from tests.commons.commonDeviceTests_u import *

class Test_multiSensor_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the MultiSensor

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                sensors
                only sensors
    """

    coreClass = MultiSensor
    mothers = (Sensor, MultiDevice,)

    def create_multi_sensor(self):
        self.motion = BinarySensor(binarySensorType=BINARY_SENSOR_MOTION, readOnly=False)
        self.temperature = MeasureSensor(measureSensorType=MEASURE_SENSOR_TEMPERATURE, readOnly=False)
        self.humidity = MeasureSensor(measureSensorType=MEASURE_SENSOR_HUMIDITY, readOnly=False)

        return MultiSensor(multiDeviceParts=[self.motion, self.temperature, self.humidity], readOnly=False)

    def test_sensors(self):
        device = self.create_multi_sensor()
        # each sensor keeps its own measure
        assert self.motion.confirm_value("detected", True) == self.temperature.confirm_value("measure", 21.5) == self.humidity.confirm_value("measure", 60) == True
        assert (device.get_measure(MEASURE_SENSOR_TEMPERATURE), device.get_measure(MEASURE_SENSOR_HUMIDITY), device.is_detected(BINARY_SENSOR_MOTION)) == (21.5, 60, True)
        assert device.get_sensor(MEASURE_SENSOR_HUMIDITY) is self.humidity

        # sensors that the device does not have, and a type of the other family
        assert (device.get_sensor("unknown"), device.get_measure("unknown"), device.is_detected("unknown")) == (None, None, False)
        assert (device.get_measure(BINARY_SENSOR_MOTION), device.is_detected(MEASURE_SENSOR_TEMPERATURE)) == (None, False)

    def test_only_sensors(self):
        device = self.create_multi_sensor()
        assert device.add_part(Relay()) == False
        assert device.add_part(ButtonController()) == True
        assert device.set_reachable() == device.is_recent(60) == True
