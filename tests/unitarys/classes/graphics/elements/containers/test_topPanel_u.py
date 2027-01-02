"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.topPanel import *
from classes.graphics.elements.displays.label import Label
from tests.commons.commonElementTests_u import *

class Test_topPanel_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the TopPanel

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                close method
                sections
                visible part
                without widget
    """

    coreClass = TopPanel

    def add_sections(self, count: int):
        """
            method used for put grids of three lines in the panel
        """
        grids = []

        for index in range(count):
            grid = ElementGrid(elementName=f"grid{index}", containerColumns=1, containerRowHeight=40, containerMaximumRowHeight=40, readOnly=False)

            for line in range(3):
                grid.add_element(Label(elementName=f"label{line}", readOnly=False))

            grids.append(grid)

        self.instance.replace_elements(grids)

    def test_close_method(self):
        assert (self.instance.set_close_method(1), self.instance.set_close_method(print), self.instance.set_close_method(None)) == (False, True, True)

    def test_sections(self):
        assert self.instance.get_sections_heights(800) == []
        self.add_sections(2)
        heights = self.instance.get_sections_heights(800)
        assert (len(heights), heights[0] == heights[1], heights[0] >= 3 * 40) == (2, True, True)
        # side by side, one under the other on a narrow screen, never wider than GRAPHIC_TOP_PANEL_WIDTH
        assert (self.instance.get_panel_columns(5000), self.instance.get_panel_columns(100)) == (2, 1)
        assert self.instance.get_panel_width(5000) < 5000
        assert self.instance.get_panel_height(100, 5000) > self.instance.get_panel_height(5000, 5000)
        assert self.instance.get_panel_height(800, 100) == 100 * GRAPHIC_TOP_PANEL_MAXIMUM_HEIGHT
        # an element which is not a grid gives its elementRows
        assert self.instance.get_section_height(Label(elementRows=2), 300) == 2 * GraphicElement.scale(GRAPHIC_ROW_HEIGHT)

    def test_visible_part(self):
        for value, part in ((0.4, 0.4), (5, 1), (-3, 0)):
            self.instance.set_visible_part(value)
            assert self.instance.get_visible_part() == part

    def test_without_widget(self):
        self.instance.on_drag((1, 1))
        self.instance.on_release((1, 1))
        self.instance.place_elements()
        assert self.instance.get_visible_part() == 0
