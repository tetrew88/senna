"""extra import"""
import unittest

"""core imports"""
from classes.tools.graphicThemeTools.graphicThemeTool import *
from globalValues import GRAPHIC_THEME_COLORS
from globalValues import GRAPHIC_THEMES
from tests.commons.commonClassTests_u import *

class Test_graphicThemeTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeTool

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                color values
                mix_colors
                contrast
                create_theme
                create_night_theme
                themes of senna
                changes and build_theme
    """

    coreClass = GraphicThemeTool

    def setUp(self):
        self.instance = GraphicThemeTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("graphicThemeTool", "GraphicThemeTool", True)

        with self.assertRaises(TypeError):
            GraphicThemeTool(toolName=1)

    def test_color_values(self):
        assert GraphicThemeTool.get_color_values("#ff8a3d") == (255, 138, 61)
        assert GraphicThemeTool.get_color_text(255, 138, 61) == "#ff8a3d"
        # a value too small or too big is corrected
        assert GraphicThemeTool.get_color_text(-5, 127.6, 300) == "#0080ff"

        for badColor in ("red", "#fff", 1, None):
            assert GraphicThemeTool.get_color_values(badColor) is None
        assert GraphicThemeTool.get_color_text("1", 2, 3) == ""

    def test_mix_colors(self):
        assert GraphicThemeTool.mix_colors("#000000", "#ffffff") == "#808080"
        assert (GraphicThemeTool.mix_colors("#102030", "#ffffff", 0), GraphicThemeTool.mix_colors("#102030", "#ffffff", 100)) == ("#102030", "#ffffff")
        assert GraphicThemeTool.change_brightness("#804020", 50) == "#402010"
        assert GraphicThemeTool.mix_colors("red", "#ffffff") == GraphicThemeTool.mix_colors("#ffffff", "red") == GraphicThemeTool.mix_colors("#ffffff", "#000000", 101) == GraphicThemeTool.change_brightness("#ffffff", "1") == ""

    def test_contrast(self):
        assert (GraphicThemeTool.get_luminance("#000000"), round(GraphicThemeTool.get_luminance("#ffffff"), 6), GraphicThemeTool.get_luminance("red")) == (0, 1, None)
        assert round(GraphicThemeTool.get_contrast("#000000", "#ffffff"), 6) == round(GraphicThemeTool.get_contrast("#ffffff", "#000000"), 6) == 21
        assert (GraphicThemeTool.get_contrast("#123456", "#123456"), GraphicThemeTool.get_contrast("#123456", 1), GraphicThemeTool.get_contrast(1, "#123456")) == (1, None, None)
        assert [GraphicThemeTool.is_light_color(color) for color in ("#ffffff", "#ffd500", "#24272e", "red")] == [True, True, False, False]
        assert [GraphicThemeTool.get_readable_color(color) for color in ("#ffffff", "#000000")] == [GRAPHIC_DARK_TEXT_COLOR, GRAPHIC_LIGHT_TEXT_COLOR]

    def test_create_theme(self):
        for background in ("#102030", "#fafafa"):
            theme = GraphicThemeTool.create_theme("my theme", background, "#ff8a3d")
            assert (theme.themeName, theme.themeAccent, theme.get_color("background"), theme.readOnly) == ("my theme", "#ff8a3d", background, False)
            assert GraphicThemeTool.get_unreadable_colors(theme) == []

        for badName in ("", " a", "a\nb", "a" * 51, 1):
            assert GraphicThemeTool.create_theme(badName, "#102030", "#ff8a3d") is None
        assert GraphicThemeTool.create_theme("a", "black", "#ff8a3d") is GraphicThemeTool.create_theme("a", "#102030", 1) is None
        assert GraphicThemeTool.create_colors("black", "#ff8a3d") == {}

    def test_create_night_theme(self):
        theme = GraphicTheme(themeSizes={"radius": 5})
        nightTheme = GraphicThemeTool.create_night_theme(theme)
        assert (nightTheme.get_color("background"), nightTheme.get_size("radius"), nightTheme.themeName) == ("#000000", 5, theme.themeName)
        assert GraphicThemeTool.get_luminance(nightTheme.get_color("text")) < GraphicThemeTool.get_luminance(theme.get_color("text"))
        # the theme given does not change
        assert theme.get_color("background") == GRAPHIC_THEME_COLORS["background"]
        assert GraphicThemeTool.create_night_theme(1) is GraphicThemeTool.create_night_theme(theme, 101) is None
        theme._themeName = 1
        assert GraphicThemeTool.create_night_theme(theme) is None

    def test_themes_of_senna(self):
        for name, values in GRAPHIC_THEMES.items():
            with self.subTest(name):
                theme = GraphicThemeTool.build_theme({**values, "themeName": name})
                assert GraphicThemeTool.get_unreadable_colors(theme) == GraphicThemeTool.get_unreadable_colors(GraphicThemeTool.create_night_theme(theme)) == []

        # a theme which can not be read is recognized
        assert GraphicThemeTool.get_unreadable_colors(GraphicTheme(themeColors={"text": "#24272e"})) == [("text", "background"), ("text", "card"), ("text", "secondCard")]
        assert GraphicThemeTool.get_unreadable_colors(1) is None

    def test_changes_and_build_theme(self):
        theme = GraphicTheme(themeName="sea", themeColors={"accent": "#2fd6f7", "new": "#000000"}, themeSizes={"radius": 5})
        changes = GraphicThemeTool.get_theme_changes(theme)
        assert changes == {"themeName": "sea", "themeColors": {"accent": "#2fd6f7", "new": "#000000"}, "themeSizes": {"radius": 5}}
        assert GraphicThemeTool.build_theme({**changes, "unknown": 1}).get_theme_values() == theme.get_theme_values()
        assert GraphicThemeTool.get_theme_changes(1) == {}

        for badValues in (1, {}, {"themeName": ""}, {"themeName": "a", "themeColors": {"accent": "red"}}):
            assert GraphicThemeTool.build_theme(badValues) is None
