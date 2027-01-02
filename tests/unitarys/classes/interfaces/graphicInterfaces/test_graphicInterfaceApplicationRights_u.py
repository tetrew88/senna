"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_graphicInterfaceApplicationRights_u(HomeUsersTests, unittest.TestCase):
    """
        testing class of the GraphicInterfaceApplication: what the rights of the user show and allow

            heritage:
                HomeUsersTests

            test list:
                pages of each category
                pages of a system
                shortcuts
                settings refused
                right removed
    """

    def get_shown_pages(self):
        """
            method used for get the pages which have a button in the bar
        """
        return [name for name in self.home.get_window()._sideBar.get_elements() if name != GRAPHIC_MENU_NAME]

    def test_pages_of_a_guest(self):
        home = self.connect("Invited")
        assert self.get_shown_pages() == ["home", "settings"]
        for page in ["applications", "notifications", "mods", "widgets", "users", "userRights"]:
            home.show_page(page)
            assert home.get_window().windowPage == "home", page

    def test_pages_of_an_inhabitant(self):
        self.connect("SuperUser")
        assert self.get_shown_pages() == ["home", "applications", "notifications", "settings"]

    def test_pages_of_an_administrator(self):
        self.connect("Admin")
        assert self.get_shown_pages() == ["home", "applications", "notifications", "mods", "settings"]

    def test_pages_of_a_system(self):
        home = self.connect("Invited")
        home.get_pages_rights = lambda: HOME_PAGES_RIGHTS | {"lights": ["controlLights"], "doors": ["openDoors"]}
        assert (home.is_page_allowed("lights"), home.is_page_allowed("doors"), home.is_page_allowed("other")) == (True, False, True)

    def test_shortcuts(self):
        home = self.connect("SuperUser")
        home.get_actions_rights = lambda: {"lockScreen": "", "allLightsOff": "controlLights", "restart": "changeSettings"}
        create = lambda kind, target: Shortcut(shortcutTitle="a", shortcutKind=kind, shortcutTarget=target)
        allowed = lambda: [home.is_shortcut_allowed(create(*values)) for values in [("page", "home"), ("page", "mods"), ("page", "unknown"), ("application", "music"), ("scenario", "evening"), ("action", "lockScreen"), ("action", "allLightsOff"), ("action", "restart"), ("action", "unknown")]]
        assert allowed() == [True, False, False, True, True, True, True, False, False]

        # an administrator removes two rights: the shortcuts are hidden, they are not removed
        for right in ["useApplications", "launchScenarios"]:
            assert home.get_user_identifier().set_user_right("lea", right, "refused") == True
        home.check_user_session()
        assert allowed() == [True, False, False, False, False, True, True, False, False]

    def test_settings_refused(self):
        home = self.connect("Invited")
        home.get_user_theme_path = lambda: os.path.join(self.directory, "theme.json")
        assert home.set_accent_color("#ff0000") == home.change_lock_delay(60) == False
        home.set_full_screen(True)
        assert (home.get_window().windowIsFullScreen, os.path.exists(home.get_user_theme_path()), home.get_choices()["lockDelay"]) == (False, False, 300)

    def test_right_removed(self):
        home = self.connect("SuperUser")
        home.show_page("applications")
        assert home.get_window().windowPage == "applications"
        assert home.get_user_identifier().set_user_right("lea", "useApplications", "refused") == True
        home.check_user_session()
        home.refresh()
        assert (home.get_window().windowPage, "applications" in self.get_shown_pages()) == ("home", False)
