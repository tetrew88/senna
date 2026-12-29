"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.graphicWindow import *
from tests.commons.commonElementTests_u import *

class Test_graphicWindow_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the GraphicWindow

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                open and close
                get content area
    """

    coreClass = GraphicWindow
    values = {"windowTitle": "House", "windowWidth": 300, "windowHeight": 200, "windowIsFullScreen": False}
    badValues = {"windowTitle": [1, None], "windowWidth": [0, "1"], "windowHeight": [0, "1"], "windowIsFullScreen": [1, "True"]}

    def test_open_and_close(self):
        received = []
        assert self.instance.close() == False
        assert self.instance.set_close_method("print") == False
        assert self.instance.set_close_method(lambda: received.append("closed")) == True
        assert self.instance.open() == True
        assert self.instance.get_widget().isVisible() == True
        assert self.instance.get_widget().windowTitle() == "House"
        assert (self.instance.get_widget().width(), self.instance.get_widget().height()) == (300, 200)
        assert self.instance.close() == True
        assert received == ["closed"]
        assert self.instance.set_close_method(None) == True

    def test_get_content_area(self):
        margin = GRAPHIC_THEME_SIZES["margin"]
        assert self.instance.get_content_widget() is None
        assert self.instance.get_content_area(300, 200) == (margin, margin, 300 - 2 * margin, 200 - 2 * margin)
