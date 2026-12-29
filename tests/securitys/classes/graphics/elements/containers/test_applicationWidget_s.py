"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.applicationWidget import *
from tests.commons.commonElementTests_s import *

class Test_applicationWidget_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationWidget

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                refused descriptions
                refused value
    """

    coreClass = ApplicationWidget
    values = {"waitingText": "stopped"}

    def test_refused_descriptions(self):
        """
            the application can send anything: only graphic elements are created, and the home page continues
        """
        label = GraphicElement.get_element_class("Label")(elementName="label").to_dict()
        container = GraphicContainer(elementName="widget").to_dict()
        deep = container

        for number in range(GRAPHIC_WIDGET_MAX_DEPTH):
            deep = container | {"containerElements": [deep]}

        for description in [{"a": 1}, {"className": "File"}, label, container | {"containerElements": [{"className": "ProcessTool"}]}, container | {"containerElements": [1]}, container | {"containerElements": 1}, deep, container | {"containerColumns": "1"}]:
            assert self.instance.show_description(description) == False
            assert self.instance.get_element(GRAPHIC_WIDGET_NAME).displayText == self.instance.waitingText

    def test_refused_value(self):
        container = GraphicContainer(elementName="widget", readOnly=False)
        container.add_element(GraphicElement.get_element_class("Label")(elementName="label", displayText="hello"))
        assert self.instance.show_description(container.to_dict()) == True
        description = container.to_dict()
        description["containerElements"][0]["displayText"] = 5
        self.instance.show_description(description)
        assert self.instance.get_element("label").displayText == "hello"
        assert len(self.receivedErrors) == 1
        self.receivedErrors.clear()
