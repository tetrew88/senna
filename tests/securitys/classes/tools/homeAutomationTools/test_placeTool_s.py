"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeTool_s(PlacesTests, unittest.TestCase):
    """
        security testing class of the PlaceTool

            heritage:
                PlacesTests

            test list:
                the secret values are never given
                the sensors are never changed
    """

    def test_security_secret_values(self):
        sensor = self.create_measure_sensor("temperature", 20)
        sensor.get_basic_value().homeAutomationDeviceValueIsSecret = True
        door = self.create_binary_sensor("door", True)
        door.get_value("detected").homeAutomationDeviceValueIsSecret = True
        assert PlaceTool.get_place_measures(KITCHEN, [sensor, door]) == PlaceTool.get_place_detections(KITCHEN, [sensor, door]) == {}

    def test_security_sensors_not_changed(self):
        sensor = self.create_measure_sensor("temperature", 68, isReachable=False)
        sensor.get_basic_value().homeAutomationDeviceNumberValueUnit = "°F"
        checksum = sensor.checksum
        measures = PlaceTool.get_place_measures(KITCHEN, [sensor])
        measures["temperature"]["value"] = 1000
        assert sensor.checksum == checksum
        assert sensor.get_measure() == 68
