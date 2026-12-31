"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeTool_f(PlacesTests, unittest.TestCase):
    """
        functional testing class of the PlaceTool

            heritage:
                PlacesTests

            test list:
                the values of a room follow its sensors, through the manager of the devices
                a measure created by a mod
    """

    def test_scenario_room(self):
        manager = self.create_device_manager()
        window = self.create_measure_sensor("temperature", None, isReachable=False)
        door = self.create_measure_sensor("temperature", None, isReachable=False)
        motion = self.create_binary_sensor("motion", None, isReachable=False)

        for sensor in [window, door, motion]:
            assert manager.add_device(sensor) == True

        # nothing is known before the first answers
        assert manager.get_place_measure(KITCHEN, "temperature") is manager.get_place_detection(KITCHEN, "motion") is None

        assert manager.confirm_value(window.uuid, "measure", 18) == manager.confirm_value(door.uuid, "measure", 21) == manager.confirm_value(motion.uuid, "detected", True) == True
        assert manager.get_place_measures(KITCHEN) == {"temperature": {"value": 19.5, "unit": "°C", "sensorsCount": 2, "answeringSensorsCount": 2}}
        assert manager.get_place_detections(KITCHEN) == {"motion": {"isDetected": True, "sensorsCount": 1, "answeringSensorsCount": 1}}

        # a sensor has no more battery, then the other one: the old value is never given
        assert manager.set_device_unreachable(window.uuid) == True
        assert manager.get_place_measure(KITCHEN, "temperature") == 21
        assert manager.set_device_unreachable(door.uuid) == True
        assert manager.get_place_measure(KITCHEN, "temperature") is None

        # a sensor moved to the garden
        assert manager.confirm_value(door.uuid, "measure", 7) == manager.update_device(door.uuid, {"homeAutomationDevicePlaceId": GARDEN}) == True
        assert manager.get_place_measure(GARDEN, "temperature") == 7
        assert manager.get_place_measure(KITCHEN, "temperature") is None

    def test_scenario_mod(self):
        class NoiseSensor(MeasureSensor):
            """
                example of sensor written by a mod
            """

        sensor = NoiseSensor(measureSensorType="noise", homeAutomationDevicePlaceId=KITCHEN, readOnly=False)
        sensor.get_basic_value().homeAutomationDeviceNumberValueUnit = "dB"
        assert sensor.confirm_value("measure", 42) == sensor.set_reachable() == True
        assert PlaceTool.get_place_measures(KITCHEN, [sensor])["noise"] == {"value": 42, "unit": "dB", "sensorsCount": 1, "answeringSensorsCount": 1}
