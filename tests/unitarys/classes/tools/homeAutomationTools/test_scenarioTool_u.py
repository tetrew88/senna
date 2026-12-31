"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonClassTests_u import *

class Test_scenarioTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTool

            test list:
                creation
                creation of the actions
                bad values
                class methods
                records of the actions
                records of the scenarios
                class of a mod which is disabled
                class of a mod which fails
                get_launched_scenarios_ids and have_loop
                get_waits_duration
                sort_scenarios
    """

    coreClass = ScenarioTool

    class ToolTestSay(WaitScenarioAction):
        """
            action of a mod
        """
        pass

    def setUp(self):
        self.instance = ScenarioTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("scenarioTool", "ScenarioTool", True)

        with self.assertRaises(TypeError):
            ScenarioTool(toolName=1)

    def test_creation_of_actions(self):
        for action, key, content in [(ScenarioTool.create_turn_on_action("place", "kitchen", actionName="lights"), "on", True), (ScenarioTool.create_turn_off_action("place", "kitchen", actionName="lights"), "on", False),
                                     (ScenarioTool.create_brightness_action(20, "place", "kitchen", actionName="lights"), "brightness", 20), (ScenarioTool.create_color_action("#ff8800", "place", "kitchen", actionName="lights"), "color", "#ff8800"),
                                     (ScenarioTool.create_device_action("open", 1, "place", "kitchen", actionName="lights"), "open", 1)]:
            assert (type(action), action.readOnly, action.scenarioActionName) == (DeviceScenarioAction, False, "lights")
            assert (action.deviceScenarioActionTargetType, action.deviceScenarioActionTargetId, action.deviceScenarioActionRole) == ("place", "kitchen", "lighting")
            assert (action.deviceScenarioActionValueKey, action.deviceScenarioActionValueContent) == (key, content)

        assert ScenarioTool.create_wait_action(5, "pause").waitScenarioActionDuration == 5
        assert ScenarioTool.create_launch_action("uuid", "next").launchScenarioActionScenarioId == "uuid"

    def test_bad_values(self):
        for action in (ScenarioTool.create_turn_on_action("house"), ScenarioTool.create_turn_off_action("place", 1), ScenarioTool.create_brightness_action(101, "domicile"), ScenarioTool.create_brightness_action(-1, "domicile"),
                       ScenarioTool.create_brightness_action(True, "domicile"), ScenarioTool.create_brightness_action("20", "domicile"), ScenarioTool.create_color_action("red", "domicile"), ScenarioTool.create_wait_action(0), ScenarioTool.create_launch_action(1)):
            assert action is None

    def test_class_methods(self):
        assert ScenarioTool.get_class("ScenarioAction", ScenarioAction) is ScenarioAction
        assert ScenarioTool.get_class("ToolTestSay", ScenarioAction) is self.ToolTestSay
        assert ScenarioTool.get_class("ToolTestSay", Scenario) is None
        assert ScenarioTool.get_classes_names(self.ToolTestSay(), ScenarioAction) == ["ToolTestSay", "WaitScenarioAction", "ScenarioAction"]
        assert ScenarioTool.get_classes_names(self.instance, ScenarioAction) == []

    def test_records_of_actions(self):
        for action in (ScenarioTool.create_turn_on_action("domicile"), ScenarioTool.create_wait_action(3), ScenarioTool.create_launch_action("uuid"), self.ToolTestSay()):
            record = ScenarioTool.get_action_record(action)
            rebuilt = ScenarioTool.build_action(record)
            assert type(rebuilt) is type(action)
            assert (rebuilt == action, rebuilt.uuid) == (True, action.uuid)

        for damaged in (None, {}, {**record, "uuid": "other"}, {**record, "actionClassesNames": ["Unknown"]}, {**record, "actionData": {}}):
            assert ScenarioTool.build_action(damaged) is None

        assert ScenarioTool.get_action_record(1) == {}
        assert ScenarioTool.get_action_record(action, {"bad": 1}) == {}
        action._scenarioActionName = 1
        assert ScenarioTool.get_action_record(action) == {}

    def test_records_of_scenarios(self):
        scenario = Scenario(scenarioName="night", scenarioActions=[ScenarioTool.create_wait_action(3)])
        record = ScenarioTool.get_scenario_record(scenario)
        assert ScenarioTool.build_scenario(record) == scenario
        assert ScenarioTool.build_scenario({**record, "scenarioData": {}}) is None

        # the computer was turned off during the execution
        record["scenarioData"]["scenarioState"] = "running"
        assert ScenarioTool.build_scenario(record).scenarioState == "stopped"
        assert record["scenarioData"]["scenarioState"] == "running"

    def test_disabled_mod(self):
        record = ScenarioTool.get_scenario_record(Scenario(scenarioActions=[ScenarioTool.create_wait_action(3)]))
        actionRecord = record["scenarioData"]["scenarioActions"][0]
        actionRecord["actionClassesNames"].insert(0, "ClassOfTheMod")
        actionRecord["actionData"]["voice"] = "soft"

        # the scenario is loaded without the mod, then saved: nothing of the mod is lost
        scenario = ScenarioTool.build_scenario(record)
        assert type(scenario.scenarioActions[0]) is WaitScenarioAction
        savedRecord = ScenarioTool.get_scenario_record(scenario)["scenarioData"]["scenarioActions"][0]
        assert savedRecord["actionClassesNames"][0] == "ClassOfTheMod"
        assert savedRecord["actionData"]["voice"] == "soft"

    def test_mod_which_fails(self):
        class ToolTestBrokenScenario(Scenario):
            @classmethod
            def __init_from_dict__(cls, data: dict):
                raise RuntimeError("error of the mod")

        class ToolTestBrokenAction(WaitScenarioAction):
            @classmethod
            def __init_from_dict__(cls, data: dict):
                raise RuntimeError("error of the mod")

        # the mother takes the place of the class which fails, and nothing is lost at the next save
        record = ScenarioTool.get_scenario_record(ToolTestBrokenScenario(scenarioActions=[ToolTestBrokenAction()]))
        scenario = ScenarioTool.build_scenario(record)
        assert (type(scenario), type(scenario.scenarioActions[0])) == (Scenario, WaitScenarioAction)
        savedRecord = ScenarioTool.get_scenario_record(scenario, record)
        assert savedRecord["scenarioClassesNames"] == ["ToolTestBrokenScenario", "Scenario"]
        assert savedRecord["scenarioData"]["scenarioActions"][0]["actionClassesNames"][0] == "ToolTestBrokenAction"

        assert ScenarioTool.get_scenario_record(scenario, {"bad": 1}) == {}
        assert ScenarioTool.build_scenario({**record, "uuid": "other"}) is None

    def test_loops(self):
        first, second, third = [Scenario(scenarioName=name, readOnly=False) for name in ("first", "second", "third")]
        scenarios = [first, second, third, "bad"]

        for scenario, launched in [(first, second), (first, second), (second, third), (third, second)]:
            assert scenario.add_action(ScenarioTool.create_launch_action(launched.uuid)) == True

        assert first.add_action(ScenarioTool.create_launch_action("")) == True
        assert ScenarioTool.get_launched_scenarios_ids(first) == [second.uuid]
        assert ScenarioTool.get_launched_scenarios_ids(None) == []
        assert [ScenarioTool.have_loop(scenario, scenarios) for scenario in scenarios] == [False, True, True, False]
        assert ScenarioTool.have_loop(second, None) == False

    def test_get_waits_duration(self):
        first, second, third = [Scenario(scenarioName=name, readOnly=False) for name in ("first", "second", "third")]
        scenarios = [first, second, third, "bad"]

        for scenario, action in [(first, ScenarioTool.create_wait_action(10.0)), (first, ScenarioTool.create_launch_action(second.uuid)), (first, ScenarioTool.create_launch_action(second.uuid)),
                                 (first, ScenarioTool.create_launch_action("unknown")), (second, ScenarioTool.create_wait_action(5.0)), (second, ScenarioTool.create_launch_action(first.uuid))]:
            assert scenario.add_action(action) == True

        # the second one is launched two times, and it can not launch the first one again
        assert [ScenarioTool.get_waits_duration(scenario, scenarios) for scenario in scenarios] == [20.0, 15.0, 0.0, 0.0]
        assert ScenarioTool.get_waits_duration(first, None) == 0.0

        # a disabled action is not done
        first.scenarioActions[0].isActive = False
        assert ScenarioTool.get_waits_duration(first, scenarios) == 10.0

    def test_sort_scenarios(self):
        scenarios = [Scenario(scenarioName=name) for name in ("night", "Day", "evening")]
        assert [scenario.scenarioName for scenario in ScenarioTool.sort_scenarios([*scenarios, 1])] == ["Day", "evening", "night"]
        assert ScenarioTool.sort_scenarios(None) == []