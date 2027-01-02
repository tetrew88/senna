"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.shortcut import *
from classes.events.shortcutEvents.shortcutComparisonEvents.shortcutDiffChecked import *
from tests.commons.testHelpers.testShortcuts import *

class Test_shortcut_s(ShortcutsTests, unittest.TestCase):
    """
        security testing class of the Shortcut

            heritage:
                ShortcutsTests

            test list:
                a title can not write a false line in a log
                the target is hidden in the comparison of two shortcuts
    """

    def test_security_false_line(self):
        for name in ["shortcutTitle", "shortcutTarget", "shortcutOwner"]:
            for value in ["a\nERROR false line", "a\r", "a\x1b[31m"]:
                with self.assertRaises(TypeError):
                    Shortcut(**{name: value})

    def test_security_target_in_diff(self):
        event = ShortcutDiffChecked(readOnly=False)
        assert event.compare_instances(Shortcut(shortcutTarget="secret one"), Shortcut(shortcutTarget="secret two")) == True
        assert "secret" not in str(event)
