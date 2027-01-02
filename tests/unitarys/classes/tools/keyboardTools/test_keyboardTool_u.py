"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from globalValues import KEYBOARD_PAGE_NUMBERS
from globalValues import KEYBOARD_PAGE_SYMBOLS
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonClassTests_u import *

class Test_keyboardTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the KeyboardTool

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                keyboards of senna
                keyboard of a mod
                keys
                use of the keyboard
    """

    coreClass = KeyboardTool

    def setUp(self):
        self.instance = KeyboardTool(readOnly=False)

    def test_creation(self):
        with self.assertRaises(TypeError):
            KeyboardTool(toolName=1)

    def test_layouts(self):
        for name in KeyboardTool.get_layouts_names():
            layout = {page: KeyboardTool.get_rows(name, page) for page in KEYBOARD_PAGES}
            assert KeyboardTool.check_layout_conformity(layout) == True

            # all the letters can be written, and the user can always erase, leave and come back
            letters = [key for row in layout[KEYBOARD_PAGE_LETTERS] for key in row]
            assert set("abcdefghijklmnopqrstuvwxyz0123456789").issubset(letters)

            for page, goBack in [(KEYBOARD_PAGE_LETTERS, KEYBOARD_PAGE_SYMBOLS), (KEYBOARD_PAGE_SYMBOLS, KEYBOARD_PAGE_LETTERS), (KEYBOARD_PAGE_NUMBERS, KEYBOARD_PAGE_LETTERS)]:
                keys = [key for row in layout[page] for key in row]
                assert {goBack, "erase", "hide", "return"}.issubset(keys)
                assert len(keys) == len(set(keys))

        assert KeyboardTool.get_rows("unknown") == KeyboardTool.get_rows("azerty", "unknown") == KeyboardTool.get_rows([]) == []
        # copy: the keyboard of senna does not change
        KeyboardTool.get_rows("azerty")[0].clear()
        assert KeyboardTool.get_rows("azerty")[0] != []
        assert [KeyboardTool.get_language_layout(language) for language in ["fr", "de", "en", "xx", 1]] == ["azerty", "qwertz", "qwerty", "qwerty", "qwerty"]

    def test_added_layout(self):
        layout = {KEYBOARD_PAGE_LETTERS: [["do", "re"], ["return"]]}
        self.addCleanup(KeyboardTool.remove_layout, "music")
        assert KeyboardTool.add_layout("music", layout) == True
        layout[KEYBOARD_PAGE_LETTERS][0].clear()
        assert (KeyboardTool.get_rows("music"), "music" in KeyboardTool.get_layouts_names()) == ([["do", "re"], ["return"]], True)
        assert KeyboardTool.get_rows("music", KEYBOARD_PAGE_NUMBERS) == KeyboardTool.get_rows("qwerty", KEYBOARD_PAGE_NUMBERS)
        assert (KeyboardTool.remove_layout("music"), KeyboardTool.remove_layout("music"), KeyboardTool.remove_layout("azerty"), KeyboardTool.remove_layout(1)) == (True, False, False, False)

        good = {KEYBOARD_PAGE_LETTERS: [["a"]]}
        for name, badLayout in [("azerty", good), ("", good), (1, good), ("a" * 51, good), ("a\n", good), ("x", 1), ("x", {}), ("x", {"symbols": [["a"]]}), ("x", {**good, "other": [["a"]]}),
                                ("x", {KEYBOARD_PAGE_LETTERS: []}), ("x", {KEYBOARD_PAGE_LETTERS: [[]]}), ("x", {KEYBOARD_PAGE_LETTERS: [[1]]}), ("x", {KEYBOARD_PAGE_LETTERS: [["a"] * 21]}), ("x", {KEYBOARD_PAGE_LETTERS: [["a" * 21]]}), ("x", {KEYBOARD_PAGE_LETTERS: [["a"]] * 9})]:
            assert KeyboardTool.add_layout(name, badLayout) == False

    def test_keys(self):
        assert [KeyboardTool.get_key_text(key) for key in ["a", "space", "shift", "letters", 1]] == ["a", " ", "", "", ""]
        # the german letter would become two letters
        assert [KeyboardTool.get_key_text(key, True) for key in ["a", "é", "ß", "1"]] == ["A", "É", "ß", "1"]
        assert (KeyboardTool.get_accents("c"), KeyboardTool.get_accents("c", True), KeyboardTool.get_accents("C", True)) == (["ç"], ["Ç"], ["Ç"])
        assert KeyboardTool.get_accents("shift") == KeyboardTool.get_accents(None) == []

    def test_use(self):
        for keyboardIsAvailable, results in [(True, [False, True]), (False, [True, True])]:
            with mock.patch.object(SystemTool, "is_keyboard_available", return_value=keyboardIsAvailable):
                assert [KeyboardTool.is_keyboard_needed("auto", isFinger) for isFinger in [False, True]] == results
                assert [KeyboardTool.is_keyboard_needed(mode, True) for mode in ["always", "never", "other", None]] == [True, False, False, False]
                assert KeyboardTool.is_keyboard_needed("always") == True
