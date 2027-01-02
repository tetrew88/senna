"""
    tools shared by the tests of the themes: a manager whose folder is temporary
"""

"""extra import"""
import json
import os

"""core imports"""
from classes.graphics.graphicThemeManager import *
from tests.commons.testHelpers.testStorages import *

class GraphicThemesTests(StoragesTests):
    """
        mother of the tests which use a manager of themes: nothing is written in the folder of the user
    """
    def setUp(self):
        StoragesTests.setUp(self)
        self.themesDirectory = os.path.join(self.directory, "graphicThemes")
        self.manager = self.create_theme_manager()

    def create_theme_manager(self):
        """
            method used for create a manager which keeps its events in receivedEvents: called twice, two programs use the same themes
        """
        manager = GraphicThemeManager.create_computer_manager(self.themesDirectory)
        assert manager.is_available() == True
        manager.on_event = self.receivedEvents.append

        return manager

    def create_theme(self, name: str = "sea", accent: str = "#2fd6f7"):
        """
            method used for create a theme with another main color
        """
        return GraphicTheme(themeName=name, themeColors={"accent": accent}, readOnly=False)

    def write_file(self, name: str, content: str):
        """
            method used for write a file in the folder of the themes, as a user does it
        """
        os.makedirs(self.themesDirectory, exist_ok=True)

        with open(os.path.join(self.themesDirectory, name), "w", encoding="utf-8") as file:
            file.write(content)
