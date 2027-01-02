"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.shortcutManager import *
from tests.commons.testHelpers.testShortcuts import *

class Test_shortcutManager_s(ShortcutsTests, unittest.TestCase):
    """
        security testing class of the ShortcutManager

            heritage:
                ShortcutsTests

            test list:
                a user never changes the bar of another one
                the target is never in the log, in an event or in the file
                an error in the on_event of a mod does not prevent the saving
    """

    def test_security_other_user(self):
        self.manager.add_shortcut(self.create_shortcut("a"))
        uuid = self.manager.get_shortcuts("tetrew")[0].uuid
        assert self.manager.move_shortcuts("lea", [uuid]) == False
        assert self.manager.get_shortcuts("lea") == []

    def test_security_target(self):
        shortcut = self.create_shortcut("door", shortcutTarget="code-4812")
        assert self.manager.add_shortcut(shortcut) == True
        assert self.manager.move_shortcuts("tetrew", [shortcut.uuid]) == self.manager.remove_shortcut(shortcut.uuid) == True
        assert self.manager.add_shortcut(self.create_shortcut("door", shortcutTarget="code-4812")) == True

        for event in self.receivedEvents:
            assert "code-4812" not in str(event)

        directory = os.path.join(self.directory, "shortcuts")
        for name in os.listdir(directory):
            with open(os.path.join(directory, name), "rb") as file:
                assert b"code-4812" not in file.read(), name

    def test_security_crashed_mod(self):
        def on_event(event):
            raise RuntimeError("error of the mod")

        self.manager.on_event = on_event
        assert self.manager.add_shortcut(self.create_shortcut("a")) == True
        assert self.get_titles() == ["a"]
