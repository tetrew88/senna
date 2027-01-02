"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.graphics.graphicThemeManager import *
from classes.graphics import graphicThemeManager as managerModule
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testGraphicThemes import *

class Test_graphicThemeManager_u(GraphicThemesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeManager

            heritage:
                GraphicThemesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                themes of senna
                add
                add refused
                remove
                themes of a mod
                apply
                files of the user
                locked manager
                event text
    """

    coreClass = GraphicThemeManager

    def setUp(self):
        GraphicThemesTests.setUp(self)
        self.instance = self.manager

    def test_creation(self):
        assert (self.instance.managerIsOpen, self.instance.isConform, self.instance.get_user_themes()) == (True, True, {})
        # without folder, only the themes of senna can be chosen
        closed = GraphicThemeManager(readOnly=False)
        assert (closed.get_themes_names(), closed.add_theme(self.create_theme())) == (list(GRAPHIC_THEMES), False)

    def test_themes_of_senna(self):
        assert self.instance.get_themes_names() == list(GRAPHIC_THEMES)
        assert self.instance.get_theme("contrast").themeAccent == "#ffd500"
        assert (self.instance.get_theme("unknown"), self.instance.is_user_theme("contrast")) == (None, False)

        with mock.patch.dict(GRAPHIC_THEMES, {"bad": {"themeColors": {"text": 1}}}):
            assert "bad" not in self.instance.get_themes_names()

    def test_add(self):
        assert self.instance.add_theme(self.create_theme()) == True
        assert (self.instance.get_theme("sea").themeAccent, self.instance.is_user_theme("sea")) == ("#2fd6f7", True)
        event = self.receivedEvents[0]
        assert (type(event).__name__, event.targetGraphicThemeName, event.targetGraphicThemeAccent) == ("GraphicThemeRegistered", "sea", "#2fd6f7")

    def test_add_refused(self):
        assert self.instance.add_theme(self.create_theme()) == True
        self.receivedEvents.clear()

        for badTheme, reason in ((1, GRAPHIC_THEME_NOT_CONFORM), (self.create_theme(""), GRAPHIC_THEME_NOT_CONFORM), (self.create_theme("a/b"), GRAPHIC_THEME_NOT_CONFORM), (self.create_theme("SEA"), GRAPHIC_THEME_ALREADY_EXISTS), (self.create_theme("light"), GRAPHIC_THEME_ALREADY_EXISTS)):
            assert self.instance.add_theme(badTheme) == False
            assert (type(self.receivedEvents[-1]).__name__, self.receivedEvents[-1].subEvent) == ("FailedRegisterGraphicTheme", reason)

        with mock.patch.object(managerModule, "MAX_GRAPHIC_THEMES", 1):
            assert self.instance.add_theme(self.create_theme("b")) == False
            assert self.receivedEvents[-1].subEvent == GRAPHIC_THEME_TOO_MANY
        with mock.patch.object(FolderElementStorage, "save_element", return_value=False):
            assert self.instance.add_theme(self.create_theme("b")) == False
            assert self.receivedEvents[-1].subEvent == GRAPHIC_THEME_NOT_SAVED

    def test_remove(self):
        self.instance.add_theme(self.create_theme())
        self.receivedEvents.clear()

        with mock.patch.object(FolderElementStorage, "remove_element", return_value=False):
            assert self.instance.remove_theme("sea") == False
        assert self.instance.remove_theme("sea") == True
        assert self.instance.remove_theme("sea") == self.instance.remove_theme("light") == False
        assert [(type(event).__name__, event.subEvent) for event in self.receivedEvents] == [("FailedUnregisterGraphicTheme", GRAPHIC_THEME_NOT_SAVED), ("GraphicThemeUnregistered", ""), ("GraphicThemeNotFound", ""), ("FailedUnregisterGraphicTheme", GRAPHIC_THEME_PROTECTED)]

    def test_themes_of_a_mod(self):
        assert self.instance.register_theme(self.create_theme()) == True
        assert self.instance.register_theme(self.create_theme()) == False
        assert ("sea" in self.instance.get_themes_names(), self.instance.is_user_theme("sea"), os.path.exists(os.path.join(self.themesDirectory, "sea.json"))) == (True, False, False)
        # another manager does not receive it
        assert self.create_theme_manager().get_theme("sea") is None
        assert self.instance.remove_theme("sea") == False
        assert self.instance.unregister_theme("sea") == True
        assert self.instance.unregister_theme("sea") == False
        assert self.get_events_names() == ["GraphicThemeRegistered", "FailedRegisterGraphicTheme", "FailedUnregisterGraphicTheme", "GraphicThemeUnregistered", "GraphicThemeNotFound"]

    def test_apply(self):
        path = os.path.join(self.directory, "graphicTheme.json")
        assert self.instance.apply_theme("contrast", path) == True
        theme = GraphicTheme(readOnly=False)
        assert theme.load_theme(path) == True
        assert theme.get_theme_values() == self.instance.get_theme("contrast").get_theme_values()

        # the basic theme only writes its name: a mod can still change its colors
        assert self.instance.apply_theme("cards", path) == True
        with open(path, encoding="utf-8") as file:
            assert json.load(file) == {"themeName": "cards"}

        assert self.instance.apply_theme("unknown", path) == self.instance.apply_theme("light", self.directory) == False
        assert self.get_events_names() == ["GraphicThemeApplied", "GraphicThemeApplied", "GraphicThemeNotFound", "FailedApplyGraphicTheme"]

    def test_files_of_the_user(self):
        self.write_file("mine.json", '{"themeName": "other", "themeColors": {"accent": "#2fd6f7"}}')
        self.write_file("light.json", '{"themeColors": {"accent": "#123456"}}')
        self.write_file("bad.json", '{"themeColors": {"accent": "blue"}}')
        assert list(self.instance.get_user_themes()) == ["light", "mine"]
        # the file takes the place of the theme of senna
        assert (self.instance.get_theme("light").themeAccent, len(self.instance.get_themes())) == ("#123456", len(GRAPHIC_THEMES) + 1)
        assert self.instance.remove_theme("light") == True
        assert self.instance.get_theme("light").themeAccent == GRAPHIC_THEMES["light"]["themeColors"]["accent"]

    def test_locked_manager(self):
        self.instance.register_theme(self.create_theme())
        self.instance.readOnly = True
        assert self.instance.add_theme(self.create_theme("b")) == self.instance.remove_theme("sea") == self.instance.register_theme(self.create_theme("b")) == self.instance.unregister_theme("sea") == self.instance.apply_theme("light", os.path.join(self.directory, "a.json")) == False

    def test_event_text(self):
        self.instance.add_theme(self.create_theme())
        assert self.instance.get_event_text(self.receivedEvents[0]) == "graphic theme registered: sea"
