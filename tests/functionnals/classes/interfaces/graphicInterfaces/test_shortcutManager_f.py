"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.shortcutManager import *
from tests.commons.testHelpers.testShortcuts import *

class Test_shortcutManager_f(ShortcutsTests, unittest.TestCase):
    """
        functional testing class of the ShortcutManager

            heritage:
                ShortcutsTests

            test scenarios:
                two programs see the same shortcuts
                the shortcuts are found again after a restart
    """

    def test_functional_two_programs(self):
        other = self.create_shortcut_manager()
        assert self.manager.add_shortcut(self.create_shortcut("music")) == other.add_shortcut(self.create_shortcut("radio")) == True
        assert self.get_titles() == [shortcut.shortcutTitle for shortcut in other.get_shortcuts("tetrew")] == ["music", "radio"]

    def test_functional_restart(self):
        for name in "abc":
            self.manager.add_shortcut(self.create_shortcut(name))
        uuids = [shortcut.uuid for shortcut in self.manager.get_shortcuts("tetrew")]
        assert self.manager.move_shortcuts("tetrew", uuids[::-1]) == True
        self.manager = self.create_shortcut_manager()
        assert self.get_titles() == ["c", "b", "a"]
