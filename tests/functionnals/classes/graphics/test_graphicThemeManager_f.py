"""extra import"""
import unittest

"""core imports"""
from classes.graphics.graphicThemeManager import *
from tests.commons.testHelpers.testGraphicThemes import *

class Test_graphicThemeManager_f(GraphicThemesTests, unittest.TestCase):
    """
        functional testing class of the GraphicThemeManager

            heritage:
                GraphicThemesTests

            test list:
                two programs see the same themes
                a theme created from two colors, chosen, then removed
    """

    def test_functional_two_programs(self):
        other = self.create_theme_manager()
        assert self.manager.add_theme(self.create_theme("sea")) == other.add_theme(self.create_theme("sky")) == True
        assert self.manager.get_themes_names() == other.get_themes_names() == [*GRAPHIC_THEMES, "sea", "sky"]

    def test_functional_created_theme(self):
        path = os.path.join(self.directory, "graphicTheme.json")
        assert self.manager.add_theme(GraphicThemeTool.create_theme("my theme", "#102030", "#ff5599")) == self.manager.apply_theme("my theme", path) == self.manager.remove_theme("my theme") == True
        # the theme in progress does not change when its file is removed
        theme = GraphicTheme(readOnly=False)
        assert theme.load_theme(path) == True
        assert (theme.themeName, theme.themeAccent, theme.get_color("background")) == ("my theme", "#ff5599", "#102030")
