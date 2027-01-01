"""extra import"""
import subprocess
import sys
import unittest

"""core imports"""
from classes.graphics.elements.containers.scenarioActionsEditor import *
from tests.commons.testHelpers.testScenarioEditors import *
from tests.commons.commonElementTests_s import *

class Test_scenarioActionsEditor_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionsEditor

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                private informations never saved
                errors of the program
                protected actions
                independence
    """

    coreClass = ScenarioActionsEditor
    values = {"cardTitle": "Actions"}

    def test_private_informations(self):
        self.instance.show_scenario(create_scenario("name-secret"))
        self.instance.add_actions(create_actions("other-secret"))
        assert "secret" not in str(self.instance)

        # the content of an unknown action is not shown
        action = ScenarioAction(extraData={"code": "secret"}, readOnly=False)
        assert self.instance.get_action_text(action) == "ScenarioAction"

    def test_program_errors(self):
        # an error in the program refuses the change, the window continues
        for method in [self.instance.set_update_method, self.instance.set_create_method, self.instance.set_text_method, self.instance.set_place_method]:
            method(lambda *values: 1 / 0)

        scenario = create_scenario("a")
        self.instance.show_scenario(scenario)
        assert self.instance.get_element("actions").inputChoices[0]["name"] == "1. a"
        assert self.instance.add_actions(create_actions("b")) == False
        assert self.instance.get_message() == SCENARIO_EDITOR_TEXTS["refused"]
        assert self.instance.add_created_actions() == False
        assert len(scenario.scenarioActions) == 1
        assert {type(error) for error in self.receivedErrors} == {ZeroDivisionError}
        self.receivedErrors.clear()

    def test_protected_actions(self):
        actions = create_actions("a")
        self.instance.set_new_actions(actions)
        actions.clear()
        self.instance.get_actions().clear()
        assert len(self.instance.get_actions()) == 1

    def test_independence(self):
        # the scenarios of the music use the same editor: no class of the home automation is loaded
        code = f"import sys; from {ScenarioActionsEditor.__module__} import *; print([name for name in sys.modules if name.startswith('classes.homeAutomation')])"
        answer = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60)
        assert answer.stdout.strip() == "[]"
