"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.elementGrid import *
from tests.commons.commonElementTests_f import *

class Test_elementGrid_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ElementGrid

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                grid in a window
    """

    coreClass = ElementGrid

    def test_scenario_grid_in_a_window(self):
        window = GraphicElement.get_element_class("GraphicWindow")(elementName="window", windowWidth=400, windowHeight=300, readOnly=False)
        grid = self.coreClass(elementName="grid", elementColumns=3, readOnly=False)

        for number in range(20):
            grid.add_element(GraphicElement.get_element_class("IconButton")(elementName=str(number), inputText=str(number), readOnly=False))

        window.add_element(grid)
        window.open()
        QtTool.refresh_application()

        # the window is higher than its screen, and all the icons are in the card
        assert window.get_content_widget().height() > 300
        assert all(grid.get_widget().rect().contains(element.get_widget().geometry()) for element in grid.get_elements().values())
        assert min(element.get_widget().height() for element in grid.get_elements().values()) >= GraphicElement.scale(GRAPHIC_ICON_SIZE) - 1
        window.remove_widget()
