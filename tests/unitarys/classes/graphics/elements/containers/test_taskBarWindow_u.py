"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.taskBarWindow import *
from tests.commons.commonElementTests_u import *

class Test_taskBarWindow_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the TaskBarWindow

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                side of the bar
                places of the pages
                shortcuts
                visitor
                hidden pages
    """

    coreClass = TaskBarWindow

    def setUp(self):
        CommonElementTests_u.setUp(self)
        self.received = []
        self.window = TaskBarWindow(elementName="window", readOnly=False)
        for name, icon in [("home", "A"), ("apps", "B"), ("settings", "C")]:
            assert self.window.add_page(name, icon) == True

    def open_window(self):
        """
            method used for open the window in memory
        """
        assert self.window.open() == True
        self.addCleanup(self.window.remove_widget)
        QtTool.refresh_application()

    def get_shortcuts(self, *names):
        """
            method used for create the descriptions of shortcuts
        """
        return [{"name": name, "icon": "X", "color": "good", "isRunning": False} for name in names]

    def test_side(self):
        with self.assertRaises(TypeError):
            TaskBarWindow(taskBarSide="top")
        self.open_window()
        bar = self.window.get_task_bar()
        left = QtTool.get_widget_size(bar.get_widget())
        assert left[1] > left[0]
        assert self.window.set_task_bar_side("bottom") == True
        bottom = QtTool.get_widget_size(bar.get_widget())
        assert bottom[0] > bottom[1] and bar.barSide == "bottom"
        assert self.window.set_task_bar_side("top") == False
        assert self.window.show_side_bar(False) == True
        assert QtTool.get_widget_size(self.window._scrollArea) == QtTool.get_widget_size(self.window.get_widget())
        self.window.lock()
        assert self.window.set_task_bar_side("left") == False

    def test_places(self):
        assert self.window.set_page_place("settings", "end") == True
        assert self.window.set_page_place("unknown", "end") == self.window.set_page_place("home", "top") == False
        self.open_window()
        assert self.window.get_task_bar().get_places()["end"] == ["settings"]
        assert self.window.set_page_place("apps", "middle") == True
        assert self.window.get_task_bar().get_places()["middle"] == ["apps"]

    def test_shortcuts(self):
        orders = []
        # before the opening: they are kept
        assert self.window.set_shortcuts(self.get_shortcuts("a", "b"), self.received.append, orders.append) == True
        assert self.window.get_task_bar() is None
        self.open_window()
        bar = self.window.get_task_bar()
        assert bar.get_shortcuts_names() == ["a", "b"]
        bar.get_elements()[GRAPHIC_SHORTCUT_PREFIX + "a"].receive_gesture(TOUCH_TAP, (1, 1))
        assert self.received == ["a"]
        assert self.window.set_shortcuts([{}], None) == self.window.set_shortcuts(None, None) == False
        assert self.window.set_shortcuts([], None) == True
        assert bar.get_shortcuts_names() == []

    def test_visitor(self):
        self.window.taskBarSide = "bottom"
        assert self.window.get_task_bar_side() == "bottom"
        self.open_window()
        # a browser shows exactly the same window as the screen
        assert self.window.set_visitor_size(400, 700) == True
        assert self.window.get_task_bar_side() == "bottom"
        assert self.window.get_visitor_layout() == {"fixedWidth": 0, "page": "home", "isScrolled": False}
        assert QtTool.get_widget_size(self.window.get_widget()) == (400, 700)

    def test_hidden_pages(self):
        self.open_window()
        bar = self.window.get_task_bar()
        assert self.window.set_hidden_pages(["apps"]) == True
        assert list(bar.get_elements()) == ["home", "settings"]
        button = bar.get_elements()["home"]
        # nothing changed: the same buttons stay
        assert self.window.set_hidden_pages(["apps"]) == True
        assert bar.get_elements()["home"] is button
        assert self.window.set_hidden_pages("apps") == self.window.set_hidden_pages([1]) == False
        assert self.window.set_hidden_pages([]) == True
        assert list(bar.get_elements()) == ["home", "apps", "settings"]
