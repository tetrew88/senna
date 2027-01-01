"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.sideBar import *
from tests.commons.commonElementTests_u import *

class Test_sideBar_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the SideBar

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                set pages
                set page text
                place elements
    """

    coreClass = SideBar

    def test_set_pages(self):
        received = []
        pages = [{"name": "home", "icon": "A", "elements": []}, {"name": "hidden", "icon": "", "elements": []}, {"name": "settings", "icon": "B", "elements": []}]
        self.instance.set_pages(pages, "home", received.append)
        buttons = self.instance.get_elements()
        assert list(buttons) == [GRAPHIC_MENU_NAME, "home", "settings"]
        assert [button.buttonIsMain for button in buttons.values()] == [False, True, False]

        self.instance.set_current_page("settings")
        assert [button.buttonIsMain for button in buttons.values()] == [False, False, True]

        buttons["settings"].receive_gesture(TOUCH_TAP, (1, 1))
        buttons["home"].receive_gesture(TOUCH_SWIPES["left"], (1, 1))
        assert received == ["settings", GRAPHIC_MENU_NAME]

        # new pages replace the old ones
        self.instance.set_pages(pages[:1], "home", received.append)
        assert list(self.instance.get_elements()) == [GRAPHIC_MENU_NAME, "home"]

    def test_set_page_text(self):
        self.instance.set_pages([{"name": "home", "icon": "A", "elements": []}], "home", None)
        for text in ["3", "3", ""]:
            assert self.instance.set_page_text("home", text) == True
            assert self.instance.get_elements()["home"].inputText == text
        assert self.instance.set_page_text("unknown", "3") == self.instance.set_page_text("home", 3) == False

    def test_place_elements(self):
        self.instance.containerSpacing = 10
        self.instance.elementArea = [0, 0, 50, 400]
        self.instance.create_widget()
        self.instance.place_elements()
        self.instance.set_pages([{"name": "home", "icon": "A", "elements": []}], "home", None)
        buttons = list(self.instance.get_elements().values())
        self.instance.place_elements()
        assert [button.get_widget().geometry().getRect() for button in buttons] == [(0, 0, 50, 50), (0, 60, 50, 50)]

        # the bar is too short: the buttons are smaller
        self.instance.place([0, 0, 50, 70])
        self.instance.place_elements()
        assert [button.get_widget().geometry().getRect() for button in buttons] == [(10, 0, 30, 30), (10, 40, 30, 30)]

    # the bar has its own places: one square button under the other
    test_maximum_row_height = None
    test_locked_element_is_placed = None
