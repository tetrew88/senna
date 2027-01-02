"""extra import"""
import json
import os
import tempfile
import unittest

"""core imports"""
from classes.graphics.graphicTheme import *
from tests.commons.commonClassTests_u import *

class Test_graphicTheme_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the GraphicTheme

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                default values
                creation
                bad creation
                setters
                themeAccent
                check methods
                get methods
                save_theme and load_theme
                bad files
                update
                from_dict
                __str__
    """

    coreClass = GraphicTheme

    def setUp(self):
        self.instance = GraphicTheme(themeName="sea", themeColors={"accent": "#2fd6f7"}, themeFonts={"title": ["Consolas"]}, themeSizes={"radius": 5}, themeOptions={"corners": True}, id=1, readOnly=False, tags=["testTag"])

    def test_themeAccent(self):
        assert self.instance.themeAccent == "#2fd6f7"

        with self.assertRaises(PermissionError):
            self.instance.themeAccent = "#000000"

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert (self.instance.classType, self.instance.className) == ("GraphicTheme", "GraphicTheme")
        assert self.instance.isConform == True

    def test_default_values(self):
        theme = GraphicTheme()
        assert theme.readOnly == True
        assert (theme.themeName, theme.description) == (BASIC_THEME_NAME, "instance of graphic theme")
        assert (theme.themeColors, theme.themeFonts, theme.themeSizes, theme.themeOptions) == (GRAPHIC_THEME_COLORS, GRAPHIC_THEME_FONTS, GRAPHIC_THEME_SIZES, GRAPHIC_THEME_OPTIONS)

    def test_creation(self):
        # the names which are not given keep the basic values
        assert self.instance.themeName == "sea"
        assert self.instance.themeColors == {**GRAPHIC_THEME_COLORS, "accent": "#2fd6f7"}
        assert self.instance.themeFonts == {**GRAPHIC_THEME_FONTS, "title": ["Consolas"]}
        assert self.instance.themeSizes == {**GRAPHIC_THEME_SIZES, "radius": 5}
        assert self.instance.themeOptions == {**GRAPHIC_THEME_OPTIONS, "corners": True}

    def test_bad_creation(self):
        for values in ({"themeName": 1}, {"themeColors": {"accent": "blue"}}, {"themeColors": {1: "#000000"}}, {"themeColors": {"": "#000000"}}, {"themeColors": []}, {"themeFonts": {"text": "Arial"}},
                       {"themeFonts": {"text": [1]}}, {"themeSizes": {"radius": -1}}, {"themeSizes": {"radius": "1"}}, {"themeOptions": {"shadow": 1}}):
            with self.assertRaises(TypeError):
                GraphicTheme(**values)

    def test_setters(self):
        for name, value, badValue in [("themeName", "forest", 1), ("themeColors", {"accent": "#00ff00"}, {"accent": "green"}), ("themeFonts", {"text": ["Arial"]}, {"text": "Arial"}),
                                      ("themeSizes", {"radius": 8}, {"radius": None}), ("themeOptions", {"shadow": False}, {"shadow": "no"})]:
            version = self.instance.instanceVersion
            setattr(self.instance, name, value)
            newValue = getattr(self.instance, name)
            assert newValue == value or value.items() <= newValue.items()
            assert self.instance.instanceVersion == version + 1

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            with self.assertRaises(PermissionError):
                setattr(GraphicTheme(), name, value)

        assert self.instance.isConform == True

    def test_check_methods(self):
        for name, badValue in [("themeName", 1), ("themeColors", {"text": "red"}), ("themeFonts", None), ("themeSizes", {"radius": -1}), ("themeOptions", {"shadow": 1})]:
            theme = GraphicTheme()
            setattr(theme, f"_{name}", badValue)
            assert getattr(theme, f"check_{name}_conformity")() == False
            assert theme.isConform == False
            assert theme.to_dict() == {}
            assert str(theme) == NOT_CONFORM_TEXT

    def test_get_methods(self):
        assert self.instance.get_color("accent") == "#2fd6f7"
        assert self.instance.get_color("unknown") == GRAPHIC_THEME_COLORS["text"]
        assert self.instance.get_font_families("title") == ["Consolas"]
        assert self.instance.get_font_families("unknown") == self.instance.get_font_families() == GRAPHIC_THEME_FONTS["text"]
        assert (self.instance.get_size("radius"), self.instance.get_size("unknown")) == (5, 0)
        assert (self.instance.is_option_enabled("corners"), self.instance.is_option_enabled("unknown")) == (True, False)

        for percentage, name in [(0, "accent"), (GRAPHIC_WARNING_PERCENTAGE - 1, "accent"), (GRAPHIC_WARNING_PERCENTAGE, "warning"), (GRAPHIC_ERROR_PERCENTAGE, "error"), ("100", "accent")]:
            assert self.instance.get_level_color(percentage) == self.instance.get_color(name)

    def test_save_and_load_theme(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "theme.json")
            assert self.instance.save_theme(path) == True

            theme = GraphicTheme(readOnly=False)
            assert theme.load_theme(path) == True
            assert theme.get_theme_values() == self.instance.get_theme_values()
            assert GraphicTheme().load_theme(path) == False

            self.instance._themeName = 1
            assert self.instance.save_theme(path) == False

    def test_bad_files(self):
        values = self.instance.get_theme_values()

        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "theme.json")
            assert self.instance.load_theme(path) == False

            # the first value is correct, not the second one: nothing changes
            for content in ('{"themeName": "new", "themeColors": {"accent": "red"}}', '{"themeName": "new", "themeSizes": 5}', '{"themeName": 1}', "[]", "{bad"):
                with open(path, "w") as file:
                    file.write(content)
                assert self.instance.load_theme(path) == False, content
                assert self.instance.get_theme_values() == values

    def test_update(self):
        assert self.instance.update({"themeName": "forest", "themeSizes": {"radius": 2}, "priority": 3, "unknown": 1}) == True
        assert (self.instance.themeName, self.instance.get_size("radius"), self.instance.priority) == ("forest", 2, 3)
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update(None) == False
        assert GraphicTheme().update({"themeName": "forest"}) == False

    def test_from_dict(self):
        theme = GraphicTheme(readOnly=False)
        assert theme.from_dict(self.instance.to_dict()) == True
        assert theme.get_theme_values() == self.instance.get_theme_values()

        assert theme.from_dict({**self.instance.to_dict(), "themeName": "new", "themeColors": 1}) == False
        assert theme.themeName == "sea"
        assert theme.from_dict(None) == False
        assert GraphicTheme().from_dict(self.instance.to_dict()) == False

    def test__str__(self):
        assert "themeName: sea" in str(self.instance)
        assert "'accent': '#2fd6f7'" in str(self.instance)
        assert json.loads(self.instance.to_json())["themeSizes"]["radius"] == 5
