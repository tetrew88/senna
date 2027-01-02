"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.taskBarButton import *
from tests.commons.commonElementTests_u import *

class Test_taskBarButton_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the TaskBarButton

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                attributes
                colors
                places of the parts
                movement after a long touch
    """

    coreClass = TaskBarButton
    values = {"buttonTileColor": "good", "buttonBadge": "3", "buttonIsRunning": True, "buttonSide": "bottom"}

    def test_attributes(self):
        for name, value in [("buttonTileColor", 1), ("buttonBadge", 3), ("buttonIsRunning", 1), ("buttonSide", "top")]:
            with self.assertRaises(TypeError):
                TaskBarButton(**{name: value})
            with self.assertRaises(TypeError):
                setattr(self.instance, name, value)

    def test_colors(self):
        button = TaskBarButton(elementName="home", readOnly=False)
        # a page: no square before the touch, a light one when it is shown
        assert (button.get_background_opacity(), button.get_text_color()) == (0, "quietText")
        button.buttonIsMain = True
        assert (button.get_background_color(), button.get_background_opacity(), button.get_text_color()) == ("accent", 18, "accent")
        button._isPressed = True
        assert (button.get_background_color(), button.get_background_opacity()) == ("track", 100)

        # a shortcut: always its color
        button.buttonTileColor = "#ff0000"
        assert (button.get_background_color(), button.get_background_opacity(), button.get_text_color()) == ("#ff0000", 70, "#ffffff")
        button._isPressed = False
        assert button.get_background_opacity() == 100

    def test_places(self):
        button = TaskBarButton(elementName="home", buttonBadge="3", buttonIsRunning=True, buttonIsMain=True, buttonIconColor="bad", readOnly=False)
        button.create_widget()
        button.place_parts(50, 50)
        assert button.get_part("mark").elementArea[0] == 0
        assert button.get_part("icon").partColor == "bad"
        assert [button.get_part(name).elementIsVisible for name in ["mark", "running", "badge", "badgeText"]] == [True] * 4

        smallBadge = button.get_part("badge").elementArea[2]
        button.update({"buttonBadge": "1234", "buttonSide": "bottom"})
        button.place_parts(50, 50)
        assert button.get_part("badge").elementArea[2] > smallBadge
        assert button.get_part("mark").elementArea[1] > 40

        button.update({"buttonBadge": "", "buttonIsRunning": False, "buttonIsMain": False})
        button.place_parts(50, 50)
        assert [button.get_part(name).elementIsVisible for name in ["mark", "running", "badge", "badgeText"]] == [False] * 4

    def test_movement(self):
        received = []
        button = TaskBarButton(elementName="home", readOnly=False)
        button.create_widget()
        # without method, nothing moves
        button.on_long_press((1, 1))
        button.on_drag((1, 5))
        button.on_release((1, 5))
        assert button.set_move_method(1) == False
        assert button.set_move_method(lambda element, point: received.append((element.elementName, point))) == True
        # a short touch does not move the button
        button.on_drag((1, 2))
        assert received == []
        button.on_long_press((1, 1))
        button.on_drag((1, 5))
        button.on_release((1, 5))
        button.on_drag((1, 9))
        assert received == [("home", (1, 5)), ("home", None)]
        assert button.set_move_method(None) == True
