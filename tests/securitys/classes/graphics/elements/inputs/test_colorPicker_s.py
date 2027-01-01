"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.colorPicker import *
from tests.commons.commonElementTests_s import *

class Test_colorPicker_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the ColorPicker

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                protected colors
    """

    coreClass = ColorPicker
    values = {"pickerColor": "#ff8800", "pickerHasBrightness": False, "pickerColors": ["#ff0000", "#00ff00"]}

    def test_protected_colors(self):
        colors = ["#ff0000"]
        self.instance.pickerColors = colors
        colors.append("bad")
        self.instance.pickerColors.append("bad")
        assert self.instance.pickerColors == ["#ff0000"]

        # the list of globalValues is not shared
        picker = self.coreClass(readOnly=False)
        picker.pickerColors.append("bad")
        picker._pickerColors.append("#000000")
        assert "#000000" not in GRAPHIC_PICKER_COLORS
