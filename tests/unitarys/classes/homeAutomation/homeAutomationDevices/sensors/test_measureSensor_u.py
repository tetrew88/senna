"""extra import"""
import unittest

"""core imports"""
from globalValues import MEASURE_SENSOR_TEMPERATURE
from globalValues import HOME_AUTOMATION_ROLE_MEASURE
from classes.homeAutomation.homeAutomationDevices.sensors.measureSensor import *
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from tests.commons.commonDeviceTests_u import *

class Test_measureSensor_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the MeasureSensor

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                measure
                unit
                value which is not a number
    """

    coreClass = MeasureSensor
    mothers = (Sensor,)
    valuesKeys = ["measure"]
    role = HOME_AUTOMATION_ROLE_MEASURE
    attributes = {"measureSensorType": (MEASURE_SENSOR_TEMPERATURE, [1, None, "a\nb", " a"])}

    def test_measure(self):
        assert (self.instance.get_measure(), self.instance.get_unit()) == (None, "°C")
        self.instance.confirm_value("measure", 21.5)
        assert self.instance.get_measure() == 21.5
        assert self.instance.request_value("measure", 25) == False
        self.instance.remove_value("measure")
        assert (self.instance.get_basic_value(), self.instance.get_measure(), self.instance.get_unit()) == (None, None, "")

    def test_unit(self):
        # locked sensor, then types unknown by the core
        assert MeasureSensor(measureSensorType=MEASURE_SENSOR_TEMPERATURE).get_unit() == "°C"
        assert MeasureSensor(measureSensorType="noise").get_unit() == MeasureSensor().get_unit() == ""

        # the value given keeps its own unit, and a locked value does not change
        for unit, readOnly in [("°F", False), ("", True)]:
            value = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="measure", homeAutomationDeviceNumberValueUnit=unit, readOnly=readOnly)
            assert MeasureSensor(measureSensorType=MEASURE_SENSOR_TEMPERATURE, homeAutomationDeviceValues=[value]).get_unit() == unit

    def test_value_which_is_not_a_number(self):
        sensor = MeasureSensor(homeAutomationDeviceValues=[HomeAutomationDeviceValue(homeAutomationDeviceValueKey="measure")])
        assert (sensor.get_basic_value(), sensor.get_unit()) == (None, "")
