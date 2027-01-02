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
                size of a visitor
                maximum height for a visitor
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

    def test_window_exactly_as_a_screen(self):
        self.instance.isScrolledByBrowser = False
        self.instance.windowIsFullScreen = True
        assert self.instance.set_visitor_size(300, 200) == True
        assert self.instance.open() == True
        assert self.instance.set_visitor_size(300, 200) == True

        for number in range(12):
            self.instance.add_element(GraphicElement.get_element_class("Button")(elementName=f"visitor{number}", inputText="a", elementRows=2, readOnly=False))

        # the window keeps the size of the screen: it scrolls its content itself
        assert QtTool.get_widget_size(self.instance.get_widget()) == (300, 200)
        assert QtTool.get_widget_size(self.instance.get_content_widget())[1] > 400
        assert self.instance.get_visitor_layout()["isScrolled"] == False
        scrollBar = self.instance._scrollArea.verticalScrollBar()
        assert QtTool.give_wheel(self.instance.get_widget(), 120, (150, 100)) == True
        assert scrollBar.value() == 120

    def test_arrows(self):
        arrows = []
        assert self.instance.set_arrow_method(arrows.append) == True
        assert (self.instance.set_arrow_method(1), GraphicWindow().set_arrow_method(None)) == (False, False)
        assert self.instance.open() == True
        QtTool.give_arrow(self.instance.get_widget(), ARROW_LEFT)
        assert arrows == [ARROW_LEFT]
        # nothing under a cover, for example the locked screen
        assert self.instance.show_cover(GraphicElement.get_element_class("Card")(elementName="cover", readOnly=False)) == True
        QtTool.give_arrow(self.instance.get_widget(), ARROW_LEFT)
        assert arrows == [ARROW_LEFT]
        self.instance.hide_cover()
        assert self.instance.set_arrow_method(None) == True
        QtTool.give_arrow(self.instance.get_widget(), ARROW_LEFT)
        assert arrows == [ARROW_LEFT]

    def test_visitor_size(self):
        assert self.instance.get_visible_height(200) == 200
        assert self.instance.get_visitor_layout() == {"fixedWidth": 0, "page": "", "isScrolled": True}
        assert (self.instance.set_visitor_size(0, 100), self.instance.set_visitor_size(300, "1")) == (False, False)
        assert self.instance.set_visitor_size(300, 200) == True
        assert self.instance.get_visible_height(5000) == 200

        # never in full screen: there is no screen
        self.instance.windowIsFullScreen = True
        assert self.instance.open() == True
        assert self.instance.set_visitor_size(300, 200) == True
        assert QtTool.get_widget_size(self.instance.get_widget()) == (300, 200)

        for number in range(12):
            self.instance.add_element(GraphicElement.get_element_class("Button")(elementName=f"visitor{number}", inputText="a", elementRows=2, readOnly=False))

        # the window is as high as its content, but the sizes of the elements are those of the screen of the visitor
        height = QtTool.get_widget_size(self.instance.get_widget())[1]
        assert height > 400
        assert self.instance.get_content_size()[1] == 200
        assert GraphicElement.displayScale == GRAPHIC_MINIMUM_SCALE

        for number in range(12):
            self.instance.remove_element(f"visitor{number}")

        assert QtTool.get_widget_size(self.instance.get_widget()) == (300, 200)

    def test_visitor_maximum_height(self):
        self.instance.set_visitor_size(300, 200)
        self.instance.open()

        for number in range(20):
            self.instance.add_element(GraphicElement.get_element_class("Button")(elementName=f"high{number}", inputText="a", elementRows=20, readOnly=False))

        assert QtTool.get_widget_size(self.instance.get_widget())[1] == WEB_MAXIMUM_PAGE_HEIGHT
