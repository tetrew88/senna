"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeScenarioTrigger_s(PlacesTests, unittest.TestCase):
    """
        security testing class of the PlaceScenarioTrigger

            test list:
                1. a saved trigger changed by hand is refused
    """

    def test_security_changed_record(self):
        for key, value in [("placeScenarioTriggerPlaceId", "a\nb"), ("placeScenarioTriggerValueType", ""), ("placeScenarioTriggerComparison", "bigger"), ("placeScenarioTriggerValueContent", None)]:
            record = ScenarioTool.get_trigger_record(DeviceScenarioTool.create_place_trigger(KITCHEN, "temperature", "lower", 19))
            assert ScenarioTool.build_trigger(record) is not None
            record["triggerClassesNames"] = ["PlaceScenarioTrigger"]
            record["triggerData"][key] = value
            assert ScenarioTool.build_trigger(record) is None, key