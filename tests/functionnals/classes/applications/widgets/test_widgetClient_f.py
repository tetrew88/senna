"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWidgets import *

WIDGET_CODE = """
from classes.applications.application import Application
from classes.graphics.elements.graphicElement import GraphicElement

class TestedApplication(Application):
    def create_widget(self):
        create = GraphicElement.get_element_class
        widget = create("GraphicContainer")(elementName="widget", containerColumns=1, readOnly=False)
        self.title = create("Label")(elementName="title", displayText="one", readOnly=False)
        button = create("Button")(elementName="next", readOnly=False)
        button.set_change_method(self.change_title)
        broken = create("Button")(elementName="broken", readOnly=False)
        broken.set_change_method(lambda name: 1 / 0)

        for element in [self.title, button, broken]:
            widget.add_element(element)

        return widget

    def change_title(self, name):
        self.title.displayText = "two"
"""

class Test_widgetClient_f(WidgetTests, unittest.TestCase):
    """
        functional testing class of the WidgetClient

            test scenarios:
                1. An application without window, in its own program, gives its widget; an error of the user does not stop it
                2. The application stops, then starts again: the client finds it again by itself
                3. The card of the home page shows the widget, and the application receives the touches
    """

    def show(self, card, name: str):
        """
            method used for refresh the card as the home page does, and get the text of an element ("" if it is not received)
        """
        card.refresh()
        element = card.get_element(name)

        return getattr(element, "displayText", "")

    def test_scenario_real_program(self):
        application = self.create_application("player", WIDGET_CODE)
        self.applicationDirectory = application.applicationDirectory
        client = self.create_client()
        assert application.start() == True
        assert self.wait_until(lambda: self.get_texts(client) == ["one"]) == True
        client.send_change(["broken"], "broken")
        client.send_change(["next"], "next")
        assert self.wait_until(lambda: self.get_texts(client) == ["two"]) == True
        assert "ZeroDivisionError" in self.read_log(application)

        assert application.stop() == True
        assert self.wait_until(lambda: client.get_description() == {}) == True
        assert os.path.exists(application.get_data_path(APPLICATION_WIDGET_FILE_NAME)) == False

    def test_scenario_started_again(self):
        client = self.create_client()

        for number in range(2):
            server = self.create_server()
            assert self.wait_until(lambda: self.get_texts(client) == ["one"]) == True
            assert server.stop() == True
            assert self.wait_until(lambda: client.get_description() == {}) == True

    def test_scenario_card(self):
        self.create_server()
        self.slider.set_change_method(lambda value: self.label.update({"displayText": str(value)}))
        card = GraphicElement.get_element_class("ApplicationWidget")(elementName="card", readOnly=False)
        card.set_widget_client(self.create_client())
        assert self.wait_until(lambda: self.show(card, "title") == "one") == True
        slider = card.get_element("volume")
        slider.sliderValue = 70
        slider.give_change(70)
        assert self.wait_until(lambda: self.slider.sliderValue == 70) == True
        assert self.wait_until(lambda: self.show(card, "title") == "70") == True
