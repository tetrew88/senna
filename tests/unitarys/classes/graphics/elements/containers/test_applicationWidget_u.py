"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.applicationWidget import *
from tests.commons.commonElementTests_u import *

class Test_applicationWidget_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ApplicationWidget

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                refresh
                changes
                waiting method
                locked card
    """

    coreClass = ApplicationWidget
    values = {"waitingText": "stopped"}
    badValues = {"waitingText": [1, None]}

    class Client:
        """
            link with an application which does not exist
        """
        def __init__(self, description):
            self.description = description
            self.changes = []

        def get_description(self):
            return self.description

        def send_change(self, path, value):
            self.changes.append((path, value))

    def create_description(self, value: int = 20, names: list = ["slider", "switch"]):
        """
            method used for create the description of a widget, locked as in the application
        """
        content = GraphicContainer(elementName="music", elementColumns=2, elementRows=3, containerColumns=1, readOnly=False)
        inside = GraphicContainer(elementName="inside", containerColumns=1, readOnly=False)
        inside.add_element(GraphicElement.get_element_class("Slider")(elementName=names[0], sliderValue=value))
        content.add_element(inside)
        content.add_element(GraphicElement.get_element_class("SwitchButton")(elementName=names[1]))
        content.add_element(GraphicElement.get_element_class("Label")(elementName="label", displayText=str(value)))

        return content.to_dict()

    def test_refresh(self):
        assert self.instance.refresh() == False
        assert self.instance.get_widget_client() is None
        client = self.Client({})
        self.instance.set_widget_client(client)
        assert self.instance.get_widget_client() is client
        assert self.instance.refresh() == False
        waiting = self.instance.get_element(GRAPHIC_WIDGET_NAME)
        assert waiting.displayText == "stopped"
        assert self.instance.refresh() == False
        assert self.instance.get_element(GRAPHIC_WIDGET_NAME) is waiting

        self.instance.waitingText = "no widget"
        self.instance.refresh()
        assert self.instance.get_element(GRAPHIC_WIDGET_NAME).displayText == "no widget"

        client.description = self.create_description()
        assert self.instance.refresh() == True
        assert (self.instance.elementColumns, self.instance.elementRows) == (2, 3)
        slider = self.instance.get_element("slider")
        assert slider.sliderValue == 20

        # the same elements are kept, only the values change
        client.description = self.create_description(value=70)
        assert self.instance.refresh() == True
        assert self.instance.get_element("slider") is slider
        assert (slider.sliderValue, self.instance.get_element("label").displayText) == (70, "70")
        assert self.instance.get_element(GRAPHIC_WIDGET_NAME).elementColumns == 1

        # other elements: all is created again
        client.description = self.create_description(names=["volume", "switch"])
        assert self.instance.refresh() == True
        assert self.instance.get_element("slider") is None

        # the application is stopped
        client.description = {}
        assert self.instance.refresh() == False
        assert self.instance.get_element("volume") is None

    def test_changes(self):
        client = self.Client(self.create_description())
        self.instance.set_widget_client(client)
        self.instance.refresh()
        self.instance.get_element("switch").on_tap((1, 1))
        slider = self.instance.get_element("slider")
        slider.sliderValue = 50
        slider.give_change(50)
        assert client.changes == [(["switch"], True), (["inside", "slider"], 50)]

        # an old value of the application does not move the slider under the finger, the others change
        client.description = self.create_description(value=30)
        self.instance.refresh()
        assert (slider.sliderValue, self.instance.get_element("label").displayText) == (50, "30")
        self.instance._touchTime -= GRAPHIC_WIDGET_TOUCH_PAUSE
        self.instance.refresh()
        assert slider.sliderValue == 30

        self.instance.set_widget_client(None)
        self.instance.send_change(slider, ["slider"])
        assert len(client.changes) == 2

    def test_waiting_method(self):
        received = []
        assert self.instance.set_waiting_method("print") == False
        assert self.instance.set_waiting_method(received.append) == True
        self.instance.show_description({})
        button = self.instance.get_element(GRAPHIC_WIDGET_NAME)
        assert button.inputText == "stopped"
        button.on_tap((1, 1))
        assert received == [self.instance]
        assert self.instance.set_waiting_method(None) == True

    def test_locked_card(self):
        self.instance.readOnly = True
        assert self.instance.show_description({}) == False
