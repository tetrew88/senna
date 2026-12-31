"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.commonClassTests_u import *

class Test_deviceScenarioTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the DeviceScenarioTool

            test list:
                creation
                creation of the actions
                creation of the triggers and of the conditions
                triggers around the wanted value
                records
                bad values
    """

    coreClass = DeviceScenarioTool

    def setUp(self):
        self.instance = DeviceScenarioTool(id=1, readOnly=False)

    def test_creation(self):
        assert isinstance(self.instance, ScenarioTool)
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("deviceScenarioTool", "DeviceScenarioTool", True)

        with self.assertRaises(TypeError):
            DeviceScenarioTool(toolName=1)

    def test_creation_of_actions(self):
        for action, key, content in [(DeviceScenarioTool.create_turn_on_action("place", "kitchen", actionName="lights"), "on", True), (DeviceScenarioTool.create_turn_off_action("place", "kitchen", actionName="lights"), "on", False),
                                     (DeviceScenarioTool.create_brightness_action(20, "place", "kitchen", actionName="lights"), "brightness", 20), (DeviceScenarioTool.create_color_action("#ff8800", "place", "kitchen", actionName="lights"), "color", "#ff8800"),
                                     (DeviceScenarioTool.create_device_action("open", 1, "place", "kitchen", actionName="lights"), "open", 1)]:
            assert (type(action), action.readOnly, action.scenarioActionName) == (DeviceScenarioAction, False, "lights")
            assert (action.deviceScenarioActionTargetType, action.deviceScenarioActionTargetId, action.deviceScenarioActionRole) == ("place", "kitchen", "lighting")
            assert (action.deviceScenarioActionValueKey, action.deviceScenarioActionValueContent) == (key, content)

    def test_creation_of_triggers_and_conditions(self):
        motion = DeviceScenarioTool.create_motion_trigger("place", "corridor", triggerName="motion")
        button = DeviceScenarioTool.create_button_trigger("uuid", "button1", "shortPress")
        cold = DeviceScenarioTool.create_device_condition("measure", 19, "place", "bedroom", comparison="lower", conditionName="cold")

        assert (motion.deviceScenarioTriggerValueKey, motion.deviceScenarioTriggerValueContent, motion.scenarioTriggerName) == ("detected", True, "motion")
        assert (button.deviceScenarioTriggerTargetType, button.deviceScenarioTriggerTargetId, button.deviceScenarioTriggerValueContent) == ("device", "uuid", "shortPress")
        assert (cold.deviceScenarioConditionComparison, cold.deviceScenarioConditionValueContent, cold.scenarioConditionName) == ("lower", 19, "cold")

        for part, prefix in ((DeviceScenarioTool.create_place_trigger("corridor", "humidity", "higher", 70, "wet"), "placeScenarioTrigger"), (DeviceScenarioTool.create_place_condition("corridor", "humidity", "higher", 70, "wet"), "placeScenarioCondition")):
            assert [getattr(part, prefix + name) for name in ("PlaceId", "ValueType", "Comparison", "ValueContent")] == ["corridor", "humidity", "higher", 70]
            assert part.readOnly == False

    def test_create_place_gap_triggers(self):
        for values, limits in [((20,), (19, 21)), ((20.5,), (19.5, 21.5)), ((60, 5), (55, 65))]:
            triggers = DeviceScenarioTool.create_place_gap_triggers("corridor", "temperature", *values)
            assert [(name, trigger.placeScenarioTriggerComparison, trigger.placeScenarioTriggerPlaceId) for name, trigger in triggers.items()] == [("lower", "lower", "corridor"), ("higher", "higher", "corridor")]
            assert (triggers["lower"].placeScenarioTriggerValueContent, triggers["higher"].placeScenarioTriggerValueContent) == limits

        for values in (("corridor", "temperature", "20"), ("corridor", "temperature", True), ("corridor", "temperature", 20, 0), ("corridor", "temperature", 20, -1), ("corridor", "temperature", 20, None), (5, "temperature", 20)):
            assert DeviceScenarioTool.create_place_gap_triggers(*values) == {}

    def test_records(self):
        # the tool of the scenarios knows the classes of the devices as soon as they are imported
        action = DeviceScenarioTool.create_turn_on_action("domicile")
        trigger = DeviceScenarioTool.create_motion_trigger("place", "corridor")
        condition = DeviceScenarioTool.create_device_condition("on", True, "domicile")

        for part, rebuilt in [(action, ScenarioTool.build_action(ScenarioTool.get_action_record(action))),
                              (trigger, ScenarioTool.build_trigger(ScenarioTool.get_trigger_record(trigger))),
                              (condition, ScenarioTool.build_condition(ScenarioTool.get_condition_record(condition)))]:
            assert (type(rebuilt), rebuilt.to_dict()) == (type(part), part.to_dict())

    def test_bad_values(self):
        for part in (DeviceScenarioTool.create_turn_on_action("house"), DeviceScenarioTool.create_turn_off_action("place", 1), DeviceScenarioTool.create_brightness_action(101, "domicile"),
                     DeviceScenarioTool.create_brightness_action(-1, "domicile"), DeviceScenarioTool.create_brightness_action(True, "domicile"), DeviceScenarioTool.create_brightness_action("20", "domicile"),
                     DeviceScenarioTool.create_color_action("red", "domicile"), DeviceScenarioTool.create_device_trigger("on", True, "house"), DeviceScenarioTool.create_device_condition("on", True, "house"),
                     DeviceScenarioTool.create_place_trigger("corridor", "humidity", "bigger", 70), DeviceScenarioTool.create_place_condition("corridor", "humidity", "any", 70)):
            assert part is None