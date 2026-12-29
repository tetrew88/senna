"""extra import"""
import os
import tempfile
import unittest

"""core imports"""
from classes.graphics.graphicTheme import *
from classes.registries.classRegistry import ClassRegistry

class Test_graphicTheme_f(unittest.TestCase):
    """
        functional testing class of the GraphicTheme

            test scenarios:
                1. The user changes only one color in a file
                2. A mod replaces the theme, then the user changes a color of this theme
                3. A window of another computer receives the theme
    """

    def write_file(self, directory: str, content: str):
        path = os.path.join(directory, "theme.json")

        with open(path, "w", encoding="utf-8") as file:
            file.write(content)

        return path

    def test_scenario_file_of_the_user(self):
        with tempfile.TemporaryDirectory() as directory:
            theme = GraphicTheme(readOnly=False)
            assert theme.load_theme(self.write_file(directory, '{"themeColors": {"accent": "#00ff00"}}')) == True
            assert theme.get_color("accent") == "#00ff00"
            assert theme.get_color("card") == GRAPHIC_THEME_COLORS["card"]
            assert theme.themeName == BASIC_THEME_NAME

    def test_scenario_theme_of_a_mod(self):
        SennaGraphicTheme = GraphicTheme

        class SpaceTheme(SennaGraphicTheme):
            @staticmethod
            def get_basic_name():
                return "space"

            @staticmethod
            def get_basic_colors():
                return {**SennaGraphicTheme.get_basic_colors(), "accent": "#2fd6f7", "card": "#0a2238"}

            @staticmethod
            def get_basic_options():
                return {**SennaGraphicTheme.get_basic_options(), "corners": True}

        SpaceTheme.__name__ = "GraphicTheme"
        registry = ClassRegistry(readOnly=False)
        assert registry.get_class("GraphicTheme") is SennaGraphicTheme
        assert registry.register_class(SpaceTheme, replaceClass=True) == True

        theme = registry.get_class("GraphicTheme")(readOnly=False)
        assert (theme.themeName, theme.get_color("accent"), theme.is_option_enabled("corners")) == ("space", "#2fd6f7", True)

        with tempfile.TemporaryDirectory() as directory:
            assert theme.load_theme(self.write_file(directory, '{"themeColors": {"accent": "#ff0000"}}')) == True

        # the other colors of the mod stay
        assert (theme.get_color("accent"), theme.get_color("card")) == ("#ff0000", "#0a2238")

    def test_scenario_transmission(self):
        source = GraphicTheme(themeName="sea", themeColors={"accent": "#2fd6f7"})
        received = GraphicTheme.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum
        assert received.get_color("accent") == "#2fd6f7"
