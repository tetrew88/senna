"""extra import"""
import unittest

"""core imports"""
from globalValues import BINARY_SENSOR_DOOR
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import *
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from tests.commons.commonDeviceTests_u import *

class Test_binarySensor_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the BinarySensor

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                detection
                state events
    """

    coreClass = BinarySensor
    mothers = (Sensor,)
    valuesKeys = ["detected"]
    attributes = {"binarySensorType": (BINARY_SENSOR_DOOR, [1, None, "a\nb", " a"])}

    def test_detection(self):
        sensor = self.coreClass(readOnly=False)
        assert sensor.is_detected() == False
        sensor.confirm_value("detected", True)
        assert sensor.is_detected() == True
        sensor.confirm_value("detected", False)
        assert sensor.is_detected() == False
        # nothing is asked to a sensor
        assert sensor.request_value("detected", True) == False
        sensor.remove_value("detected")
        assert sensor.is_detected() == False

    def test_state_events(self):
        for key, oldContent, newContent, events in [("detected", None, True, ["detectionStarted"]), ("detected", True, False, ["detectionEnded"]), ("detected", None, False, []), ("other", False, True, [])]:
            assert self.instance.get_state_events(key, oldContent, newContent) == events
