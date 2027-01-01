"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.colorPicker import *
from tests.commons.commonElementTests_u import *

class Test_colorPicker_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ColorPicker

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                receive change
                ready colors
                shade
                is light color
                get places
                locked palette
                without widget
    """

    coreClass = ColorPicker
    values = {"pickerColor": "#ff8800", "pickerHasBrightness": False, "pickerColors": ["#ff0000", "#00ff00"]}
    badValues = {"pickerColor": [1, None, "red", "#ff88", ""], "pickerHasBrightness": [1, None], "pickerColors": ["#ff0000", ("#ff0000",), ["red"], [1], ["#ff0000"] * (GRAPHIC_PICKER_MAX_COLORS + 1)]}

    def test_receive_change(self):
        received = []
        self.instance.set_change_method(received.append)
        assert self.instance.receive_change("#123456") == True
        assert (self.instance.pickerColor, self.instance.get_change_value(), received) == ("#123456", "#123456", ["#123456"])

        for value in [5, "red", None]:
            assert self.instance.receive_change(value) == False

        assert self.coreClass().receive_change("#123456") == False

        # the program changes the color: its method is not called
        self.instance.pickerColor = "#654321"
        assert received == ["#123456"]

    def test_ready_colors(self):
        assert self.coreClass().pickerColors == GRAPHIC_PICKER_COLORS
        assert self.instance.get_part("color1").partColor == "#00ff00"
        self.instance.pickerColors = ["#0000ff"]
        assert self.instance.get_part("color0").partColor == "#0000ff"
        assert self.instance.get_part("color1") is None

        # only the chosen color has a border
        self.instance.update({"pickerColors": ["#0000ff", "#FF8800"]})
        self.get_picture(self.instance)
        assert [self.instance.get_part(f"border{number}").elementIsVisible for number in range(2)] == [False, True]

    def test_shade(self):
        # each color comes back after its place in the palette
        for color in GRAPHIC_PICKER_COLORS + ["#000000", "#123456", "#808080", "#010203"]:
            assert ColorPicker.get_color_from_shade(ColorPicker.get_shade_from_color(color)) == color

        # a black color keeps its place on the wheel, until the program gives another color
        self.instance.choose_shade((0.5, 1, 0))
        assert (self.instance.pickerColor, self.instance.get_shade()) == ("#000000", (0.5, 1, 0))
        self.instance.pickerColor = "#ff0000"
        assert self.instance.get_shade() == (0, 1, 1)

    def test_is_light_color(self):
        assert [ColorPicker.is_light_color(color) for color in ["#ffffff", "#ffee00", "#ff0000", "#0000ff", "#000000"]] == [True, True, False, False, False]

    def test_get_places(self):
        self.instance.update({"pickerHasBrightness": True, "pickerColors": GRAPHIC_PICKER_COLORS})

        # nothing goes out of the element, also in a small one
        for width, height in [(300, 500), (600, 300), (150, 120), (120, 150), (60, 60), (1000, 40)]:
            places = self.instance.get_places(width, height)
            assert len(places) == 2 + len(GRAPHIC_PICKER_COLORS)
            assert self.get_picture(self.instance, width, height) is not None

            for left, top, placeWidth, placeHeight in places.values():
                assert left >= 0 and top >= -1 and left + placeWidth <= width + 1 and top + placeHeight <= height + 1

        # high: the line is under the wheel, wide: on its right
        places = self.instance.get_places(300, 500)
        assert places["line"][1] >= places["wheel"][3]
        places = self.instance.get_places(600, 300)
        assert places["line"][0] >= places["wheel"][2]

        # the wheel alone takes all the place
        self.instance.update({"pickerHasBrightness": False, "pickerColors": []})
        assert self.instance.get_places(300, 200) == {"wheel": [0, 0, 300, 200]}

    def test_locked_palette(self):
        self.instance.readOnly = True
        self.instance.choose_shade((0.5, 1, 1))
        self.instance.choose_color("#000000")
        assert self.instance.pickerColor == "#ff8800"

    def test_without_widget(self):
        self.instance.on_press((10, 10))
        self.instance.touch_wheel((10, 10))
        assert self.instance.is_touched() == False
