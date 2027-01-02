"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.taskBar import *
from tests.commons.commonElementTests_u import *

class Test_taskBar_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the TaskBar

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                pages
                badges
                icons
                shortcuts
                refused shortcuts
                state of a shortcut
                places
                bar too short
                hidden bar
                moved shortcut
                alignment
    """

    coreClass = TaskBar
    values = {"barSide": "bottom", "barAlignment": "center"}

    def setUp(self):
        CommonElementTests_u.setUp(self)
        self.received = []
        self.pages = [{"name": name, "icon": icon, "elements": []} for name, icon in [("home", "A"), ("hidden", ""), ("apps", "B"), ("settings", "C")]]

    def get_shortcuts(self, *names):
        """
            method used for create the descriptions of shortcuts
        """
        return [{"name": name, "icon": "X", "color": "good", "isRunning": False} for name in names]

    def create_bar(self, **values):
        """
            method used for create a bar with its pages and three shortcuts
        """
        bar = TaskBar(elementName="bar", readOnly=False, **values)
        bar.set_pages(self.pages, "home", self.received.append)
        assert bar.set_shortcuts(self.get_shortcuts("a", "b", "c"), self.received.append, lambda name: self.received.append(f"informations {name}")) == True

        return bar

    def test_side(self):
        with self.assertRaises(TypeError):
            TaskBar(barSide="top")
        with self.assertRaises(TypeError):
            self.instance.barSide = 1

    def test_pages(self):
        bar = self.create_bar()
        assert list(bar.get_elements())[:3] == ["home", "apps", "settings"]
        bar.set_current_page("apps")
        assert [name for name, button in bar.get_elements().items() if button.buttonIsMain] == ["apps"]
        bar.get_elements()["apps"].receive_gesture(TOUCH_TAP, (1, 1))
        assert self.received == ["apps"]

        # the shortcuts do not change with the pages
        bar.set_pages(self.pages[:1], "home", self.received.append)
        assert bar.get_shortcuts_names() == ["a", "b", "c"]
        assert list(bar.get_elements())[0] == "home" and "apps" not in bar.get_elements()

    def test_badges(self):
        bar = self.create_bar()
        for text in ["3", "3", ""]:
            assert bar.set_page_text("home", text) == True
            assert bar.get_elements()["home"].buttonBadge == text
        assert bar.set_page_text("unknown", "3") == bar.set_page_text("home", 3) == False

    def test_icons(self):
        path = GraphicElement.get_icon_path("lock")
        assert TaskBar.get_icon_values("A") == {"buttonIcon": "A", "buttonPicturePath": ""}
        assert TaskBar.get_icon_values(path)["buttonPicturePath"] == path

    def test_shortcuts(self):
        bar = self.create_bar()
        button = bar.get_elements()[GRAPHIC_SHORTCUT_PREFIX + "b"]
        button.receive_gesture(TOUCH_TAP, (1, 1))
        button.receive_gesture(TOUCH_LONG_PRESS, (1, 1))
        assert self.received[0] == "b" and "informations b" in self.received
        assert bar.set_shortcuts([], None) == True
        assert bar.get_shortcuts_names() == []

    def test_refused_shortcuts(self):
        bar = self.create_bar()
        good = self.get_shortcuts("z")[0]
        for value in [None, [1], [{}], [good, good], [good | {"name": ""}], [good | {"name": 1}], [good | {"icon": 1}], [good | {"color": 1}], [good | {"isRunning": 1}], [good | {"other": 1}]]:
            assert bar.set_shortcuts(value, None) == False, value
        assert bar.get_shortcuts_names() == ["a", "b", "c"]

    def test_shortcut_state(self):
        bar = self.create_bar()
        assert bar.set_shortcut_state("a", True) == True
        assert bar.get_elements()[GRAPHIC_SHORTCUT_PREFIX + "a"].buttonIsRunning == True
        assert bar.set_shortcut_state("unknown", True) == bar.set_shortcut_state("a", 1) == False

    def test_places(self):
        bar = self.create_bar()
        assert bar.set_page_place("settings", "end") == bar.set_page_place("apps", "middle") == True
        assert bar.set_page_place("settings", "top") == bar.set_page_place(1, "end") == False
        assert bar.get_places() == {"start": ["home"], "shortcuts": [GRAPHIC_SHORTCUT_PREFIX + name for name in "abc"], "middle": ["apps"], "end": ["settings"]}
        # without widget, nothing is placed
        bar.place_elements()
        bar.create_widget()

        for side, index, size in [("left", 1, (70, 600)), ("bottom", 0, (600, 70))]:
            bar.barSide = side
            bar.move_widget((0, 0, *size))
            bar.place_elements()
            positions = {name: button.get_widget().geometry().getRect()[index] for name, button in bar.get_elements().items()}
            names = ["home"] + [GRAPHIC_SHORTCUT_PREFIX + name for name in "abc"] + ["apps", "settings"]
            assert [positions[name] for name in names] == sorted(positions.values())
            assert positions["settings"] > 500
            assert max(bar._lineArea) > 0

        # nothing after the line: no line
        bar.set_shortcuts([], None)
        bar.set_page_place("apps", "start")
        assert bar._lineArea == (0, 0, 0, 0)

    def test_short_bar(self):
        bar = self.create_bar()
        bar.create_widget()
        bar.move_widget((0, 0, 70, 120))
        bar.place_elements()
        last = list(bar.get_elements().values())[-1].get_widget().geometry()
        assert last.y() + last.height() <= 120

    def test_hidden_bar(self):
        bar = self.create_bar()
        button = bar.get_elements()["home"]
        button.receive_gesture(TOUCH_SWIPES["down"], (1, 1))
        assert self.received == []
        button.receive_gesture(TOUCH_SWIPES["left"], (1, 1))
        assert self.received == [GRAPHIC_MENU_NAME]
        bar.barSide = "bottom"
        button.receive_gesture(TOUCH_SWIPES["down"], (1, 1))
        assert self.received == [GRAPHIC_MENU_NAME] * 2

    def test_moved_shortcut(self):
        orders = []

        for side, size, point in [("left", (70, 600), (20, 110)), ("bottom", (600, 70), (110, 20))]:
            bar = self.create_bar(barSide=side)
            assert (bar.set_order_method(1), bar.set_order_method(orders.append)) == (False, True)
            button = bar.get_elements()[GRAPHIC_SHORTCUT_PREFIX + "a"]
            # before its place, the button can not move
            bar.move_shortcut(button, point)
            bar.create_widget()
            bar.move_widget((0, 0, *size))
            bar.place_elements()
            button.on_long_press((1, 1))
            button.on_drag(point)
            assert bar.get_shortcuts_names()[0] == "b"
            button.on_release(point)
            assert orders[-1] == bar.get_shortcuts_names() and sorted(orders[-1]) == ["a", "b", "c"]
            assert list(bar.get_elements())[:3] == ["home", "apps", "settings"]

        assert len(orders) == 2

    # the bar has its own places: one square button after the other
    test_maximum_row_height = None
    test_locked_element_is_placed = None

    def test_alignment(self):
        with self.assertRaises(TypeError):
            TaskBar(barAlignment="left")
        with self.assertRaises(TypeError):
            self.instance.barAlignment = 1

        for side, size in [("left", (70, 900)), ("bottom", (900, 70))]:
            bar = self.create_bar(barSide=side)
            bar.set_page_place("settings", "end")
            bar.create_widget()
            bar.move_widget((0, 0, *size))
            direction = 1 if side == "left" else 0
            places = {}

            for alignment in GRAPHIC_TASK_BAR_ALIGNMENTS:
                bar.barAlignment = alignment
                bar.place_elements()
                places[alignment] = {name: area[direction] for name, area in bar._buttonsAreas.items()}

            first, last = ("home", GRAPHIC_SHORTCUT_PREFIX + "c")
            buttonSize = bar._buttonsAreas["home"][direction + 2]
            assert places["start"]["home"] < places["center"]["home"] < places["end"]["home"]
            # as much place before the group as after it, and the pages of the end never move
            assert abs(places["center"][first] - (900 - places["center"][last] - buttonSize)) < 1
            assert len({areas["settings"] for areas in places.values()}) == 1
            assert places["end"][last] + buttonSize < places["end"]["settings"]

            # a full bar: the three places are the same
            bar.move_widget((0, 0, *[min(length, 200) for length in size]))
            bar.place_elements()
            assert bar._buttonsAreas["home"][direction] < 20
            bar.remove_widget()
