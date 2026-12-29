"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.graphicContainer import *
from tests.commons.commonElementTests_f import *

class Test_graphicContainer_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicContainer

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                complete content
    """

    coreClass = GraphicContainer
    values = {"containerColumns": 2, "containerSpacing": 5, "containerColumnWidth": 150, "containerRowHeight": 50, "containerMaximumRowHeight": 60}

    def test_scenario_complete_content(self):
        for className in ["Label", "Button", "Slider", "RoundGauge", "AlertBanner", "TextInput"]:
            assert self.instance.add_element(GraphicElement.get_element_class(className)(elementName=className, readOnly=False)) == True

        received = self.coreClass.__init_from_json__(self.instance.to_json())
        assert list(received.get_elements()) == list(self.instance.get_elements())
        assert received.checksum == self.instance.checksum
        assert [type(element) for element in received.get_elements().values()] == [type(element) for element in self.instance.get_elements().values()]
