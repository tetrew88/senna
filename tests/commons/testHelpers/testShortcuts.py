"""
    tools shared by the tests of the shortcuts: managers which use the same storage, as several programs of the same computer
"""

"""extra import"""
import os

"""core imports"""
from classes.interfaces.graphicInterfaces.shortcutManager import *
from tests.commons.testHelpers.testStorages import *

class ShortcutsTests(StoragesTests):
    """
        mother of the tests which use a manager of shortcuts: nothing is written in the folder of the user
    """
    def setUp(self):
        StoragesTests.setUp(self)
        self.manager = self.create_shortcut_manager()

    def create_shortcut_manager(self):
        """
            method used for create a manager which keeps its events in receivedEvents: called twice, two programs use the same shortcuts
        """
        manager = ShortcutManager.create_computer_manager(os.path.join(self.directory, "shortcuts"))
        assert manager.is_available() == True
        manager.on_event = self.receivedEvents.append

        return manager

    def create_shortcut(self, title: str, owner: str = "tetrew", **values):
        """
            method used for create the shortcut of an application
        """
        return Shortcut(**{"shortcutTitle": title, "shortcutKind": "application", "shortcutTarget": title, "shortcutOwner": owner, "readOnly": False} | values)

    def get_titles(self, owner: str = "tetrew"):
        """
            method used for get the titles of the shortcuts of a user, in their order
        """
        return [shortcut.shortcutTitle for shortcut in self.manager.get_shortcuts(owner)]
