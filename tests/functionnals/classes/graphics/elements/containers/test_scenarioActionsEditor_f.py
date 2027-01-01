"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.scenarioActionsEditor import *
from tests.commons.testHelpers.testScenarioEditors import *
from tests.commons.commonElementTests_f import *

class Test_scenarioActionsEditor_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionsEditor

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                a scenario is changed with its manager
                window
                another thread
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

    def open_window(self, scenario: Scenario):
        """
            method used for show the editor in a window, with a manager of scenarios
        """
        self.manager = create_scenario_manager(scenario)
        window = GraphicElement.get_element_class("GraphicWindow")(windowTitle="House", windowWidth=900, windowHeight=600, containerColumns=2, readOnly=False)
        self.instance.set_update_method(self.manager.update_scenario)
        self.instance.set_create_method(lambda: create_actions("new"))
        self.instance.set_place_method(window.place_elements)
        self.addCleanup(window.close)
        window.add_element(self.instance)
        window.open()
        self.instance.show_scenario(scenario)
        QtTool.refresh_application()

        return window

    def test_scenario_manager(self):
        scenario = create_scenario("a", "b", "c")
        self.open_window(scenario)
        actionsList = self.instance.get_element("actions")
        places = actionsList.get_places(*QtTool.get_widget_size(actionsList.get_widget()))

        # the finger touches the first and the third lines, then the buttons
        for number in [0, 2]:
            left, top, width, height = places[number]
            QTest.mouseClick(actionsList.get_widget(), Qt.MouseButton.LeftButton, pos=QPoint(round(left + width / 2), round(top + height / 2)))

        for name, awaited in [("lower", "bac"), ("raise", "acb"), ("add", "acnewb"), ("remove", "acb")]:
            button = self.instance.get_element(name).get_widget()
            QTest.mouseClick(button, Qt.MouseButton.LeftButton, pos=button.rect().center())
            assert "".join([action.scenarioActionName for action in scenario.scenarioActions]) == awaited

        # the changes are saved: a new manager reads them
        savedManager = ScenarioManager(managerName="other", readOnly=False)
        savedManager.open(self.manager._elementStorage)
        assert [action.scenarioActionName for action in savedManager.get_scenario(scenario.uuid).scenarioActions] == ["a", "c", "b"]

    def test_scenario_window(self):
        window = self.open_window(create_scenario(*"abcdefghij"))

        for width in [900, 400, 1200]:
            window.get_widget().resize(width, 600)
            QtTool.refresh_application()

            # all the elements are in the card
            for element in self.instance.get_elements().values():
                place = element.get_widget().geometry()
                assert place.bottom() <= self.instance.get_widget().height() and place.right() <= self.instance.get_widget().width()

    def test_scenario_other_thread(self):
        self.open_window(create_scenario("a"))
        scenario = create_scenario("b")
        thread = threading.Thread(target=lambda: self.instance.show_scenario(scenario))
        thread.start()
        thread.join()
        assert self.wait_for(lambda: self.instance.get_scenario() is scenario) == True
        assert self.get_names() == "b"
