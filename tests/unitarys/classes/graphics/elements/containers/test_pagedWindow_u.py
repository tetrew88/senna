"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.pagedWindow import *
from tests.commons.commonElementTests_u import *

class Test_pagedWindow_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the PagedWindow

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                pages
                given pages are copied
                locked window
                side bar
                top panel handle
                redraw all
                no window
                layout for a visitor
    """

    coreClass = PagedWindow
    values = {"windowPages": [{"name": "first", "icon": "A", "elements": []}, {"name": "second", "icon": "", "elements": []}], "windowPage": "first", "sideBarIsVisible": True}
    badValues = {"windowPages": ["a", [1], [{"name": "a"}], [{"name": "", "icon": "", "elements": []}], [{"name": 1, "icon": "", "elements": []}], [{"name": "a", "icon": 1, "elements": []}], [{"name": "a", "icon": "", "elements": 1}], [{"name": "a", "icon": "", "elements": [1]}], [{"name": "a", "icon": "", "elements": []}] * 2, [{"name": GRAPHIC_MENU_NAME, "icon": "", "elements": []}]], "windowPage": [1, None], "sideBarIsVisible": [1, "True"]}

    def create_pages(self):
        """
            method used for create a window of two pages, with an element in each one
        """
        window = self.coreClass(elementName="window", windowWidth=600, windowHeight=400, readOnly=False)
        assert window.add_page("home", "A") == True
        assert window.add_page("settings", "B") == True
        assert window.add_page("hidden") == True

        for page in ["home", "settings"]:
            assert window.add_page_element(page, GraphicElement(elementName=f"{page}Element", readOnly=False)) == True

        return window

    def get_visible_elements(self, window):
        return [name for name, element in window.get_elements().items() if element.elementIsVisible]

    def test_set_page_text(self):
        window = self.create_pages()
        # the window is not created yet
        assert window.set_page_text("home", "3") == False
        window.create_widget()
        assert (window.set_page_text("home", "3"), window.set_page_text("hidden", "3")) == (True, False)
        assert window._sideBar.get_elements()["home"].inputText == "3"

    def test_pages(self):
        window = self.create_pages()
        assert window.windowPage == "home"
        assert window.get_page("settings") == {"name": "settings", "icon": "B", "elements": ["settingsElement"]}
        assert window.get_page("unknown") is None
        assert self.get_visible_elements(window) == ["homeElement"]

        assert window.show_page("settings") == True
        assert (window.windowPage, self.get_visible_elements(window)) == ("settings", ["settingsElement"])
        assert window.show_page("unknown") == False

        # refused pages and elements
        assert (window.add_page("home", "A"), window.add_page(""), window.add_page(GRAPHIC_MENU_NAME), window.add_page("other", 1)) == (False, False, False, False)
        assert window.add_page_element("unknown", GraphicElement(elementName="a", readOnly=False)) == False
        assert window.add_page_element("home", GraphicElement(elementName="a")) == False
        assert window.add_page_element("home", "a") == False
        assert window.add_page_element("home", GraphicElement(elementName="settingsElement", readOnly=False)) == False

        assert window.remove_element("settingsElement") == True
        assert window.remove_element("settingsElement") == False
        assert window.get_page("settings")["elements"] == []
        assert window.clear_page("home") == True
        assert window.clear_page("unknown") == False
        assert window.get_elements() == {}

    def test_given_pages_are_copied(self):
        window = self.create_pages()
        window.windowPages[0]["name"] = "changed"
        assert window.get_page("home") is not None

    def test_locked_window(self):
        window = self.create_pages()
        window.readOnly = True
        assert (window.add_page("other"), window.show_page("settings"), window.clear_page("home"), window.show_side_bar(False), window.remove_element("homeElement")) == (False, False, False, False, False)

    def test_side_bar(self):
        received = []
        window = self.create_pages()
        assert window.set_page_method("print") == False
        assert window.set_page_method(lambda: received.append((window.windowPage, window.sideBarIsVisible))) == True
        assert window.open() == True
        QtTool.refresh_application()
        bar = window._sideBar
        handle = window._sideBarHandle
        assert (bar.get_widget().isVisible(), handle.get_widget().isVisible()) == (True, False)
        width = window.get_content_widget().width()
        assert width < 600

        # a page without icon is not in the bar
        assert list(bar.get_elements()) == [GRAPHIC_MENU_NAME, "home", "settings"]
        bar.get_elements()["settings"].on_tap((1, 1))
        assert bar.get_elements()["settings"].buttonIsMain == True

        bar.get_elements()[GRAPHIC_MENU_NAME].on_tap((1, 1))
        assert (bar.get_widget().isVisible(), handle.get_widget().isVisible()) == (False, True)
        assert window.get_content_widget().width() == 600

        handle.on_tap((1, 1))
        assert (bar.get_widget().isVisible(), window.get_content_widget().width()) == (True, width)
        assert received == [("settings", True), ("settings", False), ("settings", True)]
        assert window.show_side_bar("True") == False

        # the elements of the page are never under the bar
        assert window._scrollArea.x() >= bar.get_widget().geometry().right()

        # a new page is added to the bar
        window.add_page("other", "C")
        assert "other" in bar.get_elements()
        assert window.remove_widget() == True
        assert (window._sideBar, window._sideBarHandle) == (None, None)

    def test_top_panel_handle(self):
        window = self.create_pages()
        received = []
        assert window.set_top_panel_method(1) == False
        window.create_widget()
        QtTool.show_widget(window.get_widget())
        # no method: no handle
        assert window._topPanelHandle.get_widget().isVisible() == False
        assert window.set_top_panel_method(lambda: received.append(1)) == True
        assert window._topPanelHandle.get_widget().isVisible() == True
        window._topPanelHandle.receive_gesture(TOUCH_TAP, (1, 1))
        QtTool.refresh_application()
        assert received == [1]
        assert window.set_top_panel_method(None) == True
        assert window._topPanelHandle.get_widget().isVisible() == False
        window.remove_widget()
        assert window._topPanelHandle is None
        window.place_top_handle(600)

    def test_redraw_all(self):
        window = self.create_pages()
        window.redraw_all()
        window.open()
        window._sideBarHandle._picture = "old"
        window.redraw_all()
        assert window._sideBarHandle._picture is None
        window.remove_widget()

    def test_no_window(self):
        from unittest import mock

        with mock.patch.object(QtTool, "create_window", return_value=None):
            assert self.instance.create_widget() is None

    def test_visitor_layout(self):
        window = self.create_pages()
        window.set_visitor_size(600, 400)
        window.open()
        window.set_visitor_size(600, 400)
        layout = window.get_visitor_layout()
        assert layout["page"] == window.windowPage
        assert layout["fixedWidth"] > 0

        # a high page: the bar keeps the height of the screen
        window.add_page_element(window.windowPage, GraphicElement.get_element_class("Button")(elementName="high", inputText="a", elementRows=20, readOnly=False))
        assert QtTool.get_widget_size(window.get_widget())[1] > 1000
        assert QtTool.get_widget_size(window._sideBar.get_widget())[1] < 400
        assert window.get_content_size() == (600 - layout["fixedWidth"], 400)
        window.show_side_bar(False)
        assert window.get_visitor_layout()["fixedWidth"] == 0
        window.remove_widget()
