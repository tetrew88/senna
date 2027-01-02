"""extra import"""
import unittest

"""core imports"""
from classes.graphics.graphicThemeManager import *
from tests.commons.testHelpers.testGraphicThemes import *

class Test_graphicThemeManager_s(GraphicThemesTests, unittest.TestCase):
    """
        security testing class of the GraphicThemeManager

            heritage:
                GraphicThemesTests

            test list:
                a theme never leaves its folder
                an error in the on_event of a mod does not prevent the saving
    """

    def test_security_path(self):
        for name in ("../outside", "..\\outside", os.path.join(self.directory, "outside")):
            assert self.manager.add_theme(self.create_theme(name)) == self.manager.remove_theme(name) == False
        assert [name for name in os.listdir(self.directory) if name != "graphicThemes"] == []

    def test_security_crashed_mod(self):
        def on_event(event):
            raise RuntimeError("error of the mod")

        self.manager.on_event = on_event
        assert self.manager.add_theme(self.create_theme()) == True
        assert self.manager.is_user_theme("sea") == True
