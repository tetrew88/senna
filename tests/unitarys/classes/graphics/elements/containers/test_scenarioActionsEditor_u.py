"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.scenarioActionsEditor import *
from tests.commons.testHelpers.testScenarioEditors import *
from tests.commons.commonElementTests_u import *

class Test_scenarioActionsEditor_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionsEditor

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                program methods
                texts
                show scenario
                new scenario
                choices
                add actions
                create actions
                remove actions
                move actions
                pages
                scenario which can not be changed
                columns
    """

    coreClass = ScenarioActionsEditor
    values = {"cardTitle": "Actions"}

    def get_names(self):
        """
            method used for get the names of the actions, in their order
        """
        return "".join([action.scenarioActionName for action in self.instance.get_actions()])

    def choose(self, names: str):
        """
            method used for choose actions by their names
        """
        self.instance.choose_actions([action.uuid for action in self.instance.get_actions() if action.scenarioActionName in names])

    def test_program_methods(self):
        for method in [self.instance.set_update_method, self.instance.set_create_method, self.instance.set_text_method, self.instance.set_place_method]:
            assert [method(value) for value in [print, None, "print"]] == [True, True, False]

    def test_texts(self):
        actions = [WaitScenarioAction(waitScenarioActionDuration=2.5, readOnly=False), LaunchScenarioAction(launchScenarioActionScenarioId="a", readOnly=False), NotificationScenarioAction(readOnly=False), ScenarioAction(readOnly=False), ScenarioAction(scenarioActionName="Music", isActive=False, readOnly=False)]
        texts = ["Attendre 2.5 s", SCENARIO_EDITOR_TEXTS["launchScenario"], SCENARIO_EDITOR_TEXTS["sendNotification"], "ScenarioAction", "Music (d\u00e9sactiv\u00e9e)"]
        assert [self.instance.get_action_text(action) for action in actions] == texts

        # the program does not know all the actions
        for answer in ["", None, 5]:
            self.instance.set_text_method(lambda action: answer)
            assert [self.instance.get_action_text(action) for action in actions] == texts

        self.instance.set_text_method(lambda action: "Lamp")
        assert self.instance.get_action_text(actions[0]) == "Lamp"

    def test_show_scenario(self):
        scenario = create_scenario("a", "b")
        placesCount = []
        self.instance.set_place_method(lambda: placesCount.append(1))
        assert [self.instance.show_scenario(value) for value in [5, "scenario"]] == [False, False]
        assert self.coreClass().show_scenario(scenario) == False
        assert self.instance.show_scenario(scenario) == True
        assert (self.instance.get_scenario(), self.instance.cardTitle) == (scenario, SCENARIO_EDITOR_TEXTS["scenario"].format("Evening"))
        actionsList = self.instance.get_element("actions")
        assert [choice["name"] for choice in actionsList.inputChoices] == ["1. a", "2. b"]
        assert placesCount == [1]

        # nothing changed: nothing is placed again. One more action: the same list is used
        self.instance.show_scenario(scenario)
        assert placesCount == [1]
        scenario.add_action(create_actions("c")[0])
        self.instance.show_scenario(scenario)
        assert (placesCount, self.instance.get_element("actions")) == ([1, 1], actionsList)

        # another scenario: the choices were for the old one
        self.choose("a")
        self.instance.show_scenario(create_scenario("a"))
        assert self.instance.get_chosen_actions() == []

    def test_new_scenario(self):
        assert self.instance.show_scenario() == True
        assert (self.instance.cardTitle, self.instance.get_message(), self.instance.get_element("actions")) == (SCENARIO_EDITOR_TEXTS["newScenario"], SCENARIO_EDITOR_TEXTS["noAction"], None)
        assert self.instance.add_actions(create_actions("a", "b")) == True
        assert self.get_names() == "ab"

        # the actions of the new scenario are kept when another scenario is shown
        self.instance.show_scenario(create_scenario("c"))
        assert self.get_names() == "c"
        self.instance.show_scenario()
        assert self.get_names() == "ab"
        assert Scenario(scenarioActions=self.instance.get_actions()).isConform == True
        assert [self.instance.set_new_actions(value) for value in [[], [5], None]] == [True, False, False]
        assert self.get_names() == ""
        assert self.coreClass().set_new_actions([]) == False

    def test_choices(self):
        self.instance.set_new_actions(create_actions("a", "b", "c"))
        buttons = [self.instance.get_element(name) for name in ["remove", "raise", "lower"]]
        assert [button.elementIsEnabled for button in buttons] == [False, False, False]
        assert self.instance.get_message() == SCENARIO_EDITOR_TEXTS["help"]

        # two lines are touched
        actionsList = self.instance.get_element("actions")
        actions = self.instance.get_actions()
        actionsList.choose_value(actions[2].uuid)
        actionsList.choose_value(actions[0].uuid)
        assert self.instance.get_chosen_actions() == [actions[0], actions[2]]
        assert [button.elementIsEnabled for button in buttons] == [True, True, True]
        assert self.instance.get_element("message").displayText == SCENARIO_EDITOR_TEXTS["chosen"].format(2)

        # all, then nothing
        button = self.instance.get_element("chooseAll")
        button.receive_change(None)
        assert (len(self.instance.get_chosen_actions()), button.inputText) == (3, SCENARIO_EDITOR_TEXTS["chooseNothing"])
        button.receive_change(None)
        assert (self.instance.get_chosen_actions(), button.inputText) == ([], SCENARIO_EDITOR_TEXTS["chooseAll"])
        assert self.instance.choose_actions(["unknown"]) == True
        assert self.instance.get_chosen_actions() == []
        assert self.coreClass().choose_actions([]) == False

    def test_add_actions(self):
        # nothing is chosen: at the end, and nothing becomes chosen
        self.instance.add_actions(create_actions("a", "b"))
        self.instance.add_actions(create_actions("c"))
        assert (self.get_names(), self.instance.get_chosen_actions()) == ("abc", [])
        assert self.instance.get_message() == SCENARIO_EDITOR_TEXTS["added"].format(1)

        # after the chosen one, the next ones follow
        self.choose("a")
        self.instance.add_actions(create_actions("d"))
        self.instance.add_actions(create_actions("e", "f"))
        assert self.get_names() == "adefbc"

        # bad actions, and an action which is already in the list
        assert [self.instance.add_actions(actions) for actions in [[], None, [5], [self.instance.get_actions()[0]]]] == [False, False, False, False]
        assert (self.get_names(), self.instance.get_message()) == ("adefbc", SCENARIO_EDITOR_TEXTS["refused"])
        assert self.coreClass().add_actions(create_actions("a")) == False

    def test_create_actions(self):
        self.instance.show_scenario()
        assert self.instance.get_element("add") is None
        answers = [create_actions("a"), [], None]
        self.instance.set_create_method(lambda: answers.pop(0))
        self.instance.show_scenario()
        button = self.instance.get_element("add")
        button.receive_change(None)
        assert self.get_names() == "a"

        # the user has not chosen everything
        for number in range(2):
            button.receive_change(None)
            assert (self.get_names(), self.instance.get_message()) == ("a", SCENARIO_EDITOR_TEXTS["notComplete"])

    def test_remove_actions(self):
        self.instance.set_new_actions(create_actions("a", "b", "c"))
        assert self.instance.remove_chosen_actions() == False
        self.choose("ac")
        self.instance.get_element("remove").receive_change(None)
        assert (self.get_names(), self.instance.get_chosen_actions()) == ("b", [])
        assert self.instance.get_message() == SCENARIO_EDITOR_TEXTS["removed"].format(2)

    def test_move_actions(self):
        # [start, chosen, raised, lowered]
        for start, chosen, raised, lowered in [("abcd", "c", "acbd", "abdc"), ("abcd", "a", "abcd", "bacd"), ("abcd", "bd", "badc", "acbd"), ("abcd", "ab", "abcd", "cabd"), ("abcd", "cd", "acdb", "abcd"), ("abcd", "abcd", "abcd", "abcd"), ("abcd", "", "abcd", "abcd")]:
            for button, isRaised, awaited in [("raise", True, raised), ("lower", False, lowered)]:
                self.instance.set_new_actions(create_actions(*start))
                self.choose(chosen)
                actions = self.instance.get_actions()
                movedActions = self.instance.get_moved_actions(actions, [action.uuid for action in self.instance.get_chosen_actions()], isRaised)

                assert "".join([action.scenarioActionName for action in movedActions]) == awaited
                self.instance.get_element(button).receive_change(None)
                assert self.get_names() == awaited
                assert "".join([action.scenarioActionName for action in self.instance.get_chosen_actions()]) == "".join([name for name in awaited if name in chosen])

        # nothing moves: nothing is saved
        self.choose("")
        assert self.instance.move_chosen_actions(True) == False

    def test_pages(self):
        count = SCENARIO_EDITOR_MAX_ACTIONS
        self.instance.set_new_actions([WaitScenarioAction(scenarioActionName=str(number), waitScenarioActionDuration=1, readOnly=False) for number in range(count + 1)])
        actions = self.instance.get_actions()
        actionsList = self.instance.get_element("actions")
        assert (len(actionsList.inputChoices), self.instance.get_element("previous").elementIsEnabled) == (count, False)
        actionsList.choose_value(actions[0].uuid)
        self.instance.get_element("next").receive_change(None)
        assert [choice["name"] for choice in actionsList.inputChoices] == [f"{count + 1}. {count}"]

        # the choice of the first page stays
        actionsList.choose_value(actions[-1].uuid)
        assert self.instance.get_chosen_actions() == [actions[0], actions[-1]]

        # an action which goes to the other page is followed
        self.instance.choose_actions([actions[-1].uuid])
        self.instance.move_chosen_actions(True)
        assert actionsList.chosenValues == [actions[-1].uuid]
        assert len(actionsList.inputChoices) == count

        # the last page disappears with its only action
        self.instance.get_element("next").receive_change(None)
        self.instance.choose_actions([self.instance.get_actions()[-1].uuid])
        self.instance.remove_chosen_actions()
        assert self.instance.get_element("page") is None
        assert len(actionsList.inputChoices) == count

    def test_locked_scenario(self):
        # no method of the program, then a locked scenario, then a scenario in progress
        scenario = create_scenario("a")
        self.instance.show_scenario(scenario)
        assert (self.instance.can_be_changed(), self.instance.get_message()) == (False, SCENARIO_EDITOR_TEXTS["locked"])
        received = []
        self.instance.set_update_method(lambda *values: received.append(values))
        lockedScenario = Scenario(scenarioActions=create_actions("a"))
        self.instance.show_scenario(lockedScenario)
        assert self.instance.add_actions(create_actions("b")) == False
        assert self.instance.get_element("actions").elementIsEnabled == False
        self.instance.show_scenario(scenario)
        scenario.start_execution()
        self.instance.show_scenario(scenario)
        assert self.instance.get_message() == SCENARIO_EDITOR_TEXTS["running"]
        assert self.instance.add_actions(create_actions("b")) == False
        assert received == []
        scenario.end_execution()
        self.instance.show_scenario(scenario)
        assert self.instance.get_element("actions").elementIsEnabled == True

        # the program refuses
        self.instance.set_update_method(lambda *values: False)
        assert self.instance.add_actions(create_actions("b")) == False
        assert self.instance.get_element("message").displayText == SCENARIO_EDITOR_TEXTS["refused"]

    def test_columns(self):
        assert [self.instance.get_columns_count(width) for width in [800, 400, 260, 100]] == [4, 2, 2, 1]
