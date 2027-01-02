"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.shortcut import *
from tests.commons.testHelpers.testShortcuts import *

class Test_shortcut_f(ShortcutsTests, unittest.TestCase):
    """
        functional testing class of the Shortcut

            heritage:
                ShortcutsTests

            test scenarios:
                a shortcut is sent to another program
    """

    def test_functional_transmission(self):
        shortcut = self.create_shortcut("Éclairage du salon", shortcutKind="scenario")
        received = Shortcut.__init_from_bytes__(shortcut.to_bytes())
        assert (received == shortcut, received.uuid, received.is_same(shortcut)) == (True, shortcut.uuid, True)
