"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.graphicContainer import *
from tests.commons.commonElementTests_s import *

class Test_graphicContainer_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the GraphicContainer

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                locked container
                text is never code
    """

    coreClass = GraphicContainer
    values = {"containerColumns": 2, "containerSpacing": 5, "containerColumnWidth": 150, "containerRowHeight": 50, "containerMaximumRowHeight": 60}

    def test_locked_container(self):
        element = self.create(readOnly=True)
        assert element.add_element(GraphicElement(elementName="child")) == False
        assert element.remove_element("child") == False

    def test_text_is_never_code(self):
        label = GraphicElement.get_element_class("Label")(elementName="label", displayText="<b>hello</b><script>")
        self.instance.add_element(label)
        received = self.coreClass.__init_from_json__(self.instance.to_json())
        assert received.get_element("label").displayText == "<b>hello</b><script>"
