"""extra import"""
import os
import tempfile
import unittest

"""core imports"""
from classes.graphics.graphicTheme import *

class Test_graphicTheme_s(unittest.TestCase):
    """
        security testing class of the GraphicTheme

            test scenarios:
                1. A locked theme can not be modified, even with the dicts that it gives
                2. A bad file never changes the theme
                3. The basic values of senna are never modified by a theme
    """

    def test_security_locked_theme(self):
        theme = GraphicTheme()
        checksum = theme.checksum
        theme.themeColors["accent"] = "#000000"
        theme.themeFonts["text"].clear()
        theme.get_font_families().clear()
        theme.themeSizes.clear()
        theme.themeOptions.clear()
        assert theme.update({"themeName": "forged"}) == False
        assert theme.from_dict(GraphicTheme(themeName="forged").to_dict()) == False
        assert theme.checksum == checksum

    def test_security_bad_files(self):
        theme = GraphicTheme(readOnly=False)
        values = theme.get_theme_values()

        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "theme.json")

            for content in (b"", b"\xff\xfe", b"null", b'{"themeColors": {"accent": "#ff0000; import os"}}', b'{"themeSizes": {"radius": 1e999}}', b'{"themeSizes": {"radius": NaN}}', b'{"themeFonts": {"text": [["a"]]}}', b'{"themeColors": null}'):
                with open(path, "wb") as file:
                    file.write(content)
                assert theme.load_theme(path) == False, content
                assert theme.get_theme_values() == values

            for badPath in (None, "", 5, directory, "unknown/theme.json"):
                assert theme.load_theme(badPath) == False
                assert theme.save_theme(badPath) == False

    def test_security_basic_values(self):
        theme = GraphicTheme(readOnly=False)
        theme.themeColors = {"accent": "#000000"}
        theme.themeFonts = {"text": ["Other"]}
        theme._themeFonts["title"].append("Other")
        assert GraphicTheme().get_color("accent") == GRAPHIC_THEME_COLORS["accent"] != "#000000"
        assert "Other" not in GraphicTheme().get_font_families("title") + GraphicTheme().get_font_families()
