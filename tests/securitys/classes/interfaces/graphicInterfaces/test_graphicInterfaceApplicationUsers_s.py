"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from tests.commons.testHelpers.testHome import *

class Test_graphicInterfaceApplicationUsers_s(HomeUsersTests, unittest.TestCase):
    """
        security testing class of the login and of the rights of the GraphicInterfaceApplication

            heritage:
                HomeUsersTests

            test list:
                nothing before the login
                rights of a guest
                rights of a resident
                rights of an administrator
                rights lost during the use
                a visitor of the network never creates the first administrator
                a closed session of a visitor does not close the one of the screen
                damaged accounts
                secrets never saved
                notifications hidden from a guest
                right given to a guest
                refused action gives an event
    """

    def get_shown(self, page: str, names: list):
        """
            method used for know which elements a page shows (return: list(str))
        """
        self.home.show_page(page)

        return [name for name in names if self.home.get_element(name) is not None]

    def get_all_rights(self):
        """
            method used for get the actions that the connected user can do (return: list(str))
        """
        return (self.get_shown("home", ["addWidget"]) + self.get_shown("applications", ["addApplication", "applicationsDrop"]) + self.get_shown("mods", ["addMod", "modsDrop"])
                + self.get_shown("settings", ["fullScreen", "quit", "colorsCard", "showAccount"]))

    def test_nothing_before_the_login(self):
        home = self.open_home()

        for page in ["home", "applications", "application", "widgets", "mods", "settings", "notifications", "notification", "account", "users", "user"]:
            home.show_page(page)
            assert home.get_window().windowPage == "login", page
        home.import_dropped_folders([self.sourcePath])
        assert self.wait_for(lambda: home.get_applications_names() != [], 0.5) == False

    def test_rights_of_a_guest(self):
        home = self.connect("Invited")
        self.install()
        assert self.get_all_rights() == ["showAccount"]

        for page in ["users", "user", "widgets", "notifications", "notification"]:
            home.show_page(page)
            assert home.get_window().windowPage == "home"

        # the methods refuse too
        home.show_application("music")
        assert [name for name in ["authorize", "start", "stop", "revoke"] if home.get_element(name) is not None] == []
        home.create_new_user("thief", "motdepasse3")
        home.change_user("set_user_category", "lea", "Admin")
        home.authorize_mod("spaceship", "", True)
        assert (home.get_user_identifier().get_user("thief"), home.get_user_identifier().get_user("lea").userCategory) == (None, "Invited")

        with mock.patch.object(QtTool, "choose_folder") as choose:
            home.choose_folder()
        assert choose.called == False

    def test_rights_of_a_resident(self):
        home = self.connect("SuperUser")
        self.install()
        assert self.get_all_rights() == ["addWidget", "fullScreen", "showAccount"]
        home.show_page("users")
        assert home.get_window().windowPage == "home"
        home.show_application("music")
        assert [name for name in ["authorize", "revoke"] if home.get_element(name) is not None] == []

    def test_rights_of_an_administrator(self):
        self.connect("Admin")
        assert set(self.get_all_rights()) >= {"addWidget", "addApplication", "applicationsDrop", "addMod", "modsDrop", "fullScreen", "quit", "showAccount"}

    def test_rights_lost_during_the_use(self):
        home = self.connect("Admin")
        home.show_page("users")
        assert home.get_window().windowPage == "users"
        assert home.get_user_identifier().set_user_category("lea", "Invited") == True
        home.watch_user_session()
        self.wait_page("home")
        assert home.get_user_identifier().remove_user("lea") == True
        home.watch_user_session()
        self.wait_page("login")

    def test_visitor_never_creates_the_first_administrator(self):
        assert self.home.set_user_session_token("unknown token") == True
        home = self.open_home()
        assert home.get_element("loginText").displayText == HOME_TEXTS["loginVisitor"]
        assert home.get_element("createFirst") is None
        self.systemAnswer = True
        assert home.create_first_user("thief", "motdepasse1") == home.create_system_user("motdepasse1") == False
        assert home.get_user_identifier().get_users() == []
        assert UserTool.check_system_password.called == False

    def test_closed_session_of_a_visitor(self):
        path = self.home.get_data_path(HOME_SESSION_FILE_NAME)
        assert SecretKeyTool.save_secret_key("session-of-the-screen-0123456789abcdef", path) == True
        home = self.connect("Admin", isVisitor=True)
        assert home._userSession.userName == "lea"

        # the folders of the computer are not shown to a visitor
        with mock.patch.object(QtTool, "choose_folder") as choose:
            home.choose_folder()
        assert choose.called == False
        home.logout_user()
        home.refresh()
        self.wait_page("login")
        assert SecretKeyTool.read_secret_key(path) == "session-of-the-screen-0123456789abcdef"

    def test_damaged_accounts(self):
        assert self.home.get_user_identifier().create_first_administrator("tetrew", "motdepasse1") == True

        with open(self.home.get_user_identifier()._userStorage.storagePath, "wb") as openedFile:
            openedFile.write(b"damaged")
        self.home = self.create_home()
        home = self.open_home()
        assert home.get_window().windowPage == "login"
        assert (home.get_element("createFirst"), home.get_element("loginButton")) == (None, None)
        assert home.create_first_user("thief", "motdepasse1") == False

    def test_secrets_never_saved(self):
        home = self.connect("Admin")
        token = home._userSessionToken
        assert os.path.exists(home.get_data_path(HOME_SESSION_FILE_NAME)) == False
        home.set_user_session(home._userSession, True)
        assert SecretKeyTool.is_secret_key_file_protected(home.get_data_path(HOME_SESSION_FILE_NAME)) == True

        for folder, folders, files in os.walk(self.userDirectory):
            for name in files:
                with open(os.path.join(folder, name), "rb") as openedFile:
                    content = openedFile.read()
                assert b"motdepasse" not in content, name
                assert token.encode() not in content or name == HOME_SESSION_FILE_NAME, name
        assert token not in str(home) + home.to_json()

    def test_notifications_of_a_guest(self):
        home = self.connect("Invited")
        assert home.get_notification_manager().notify("door", "the code is 4812") == True
        home.refresh()
        assert (home.get_shown_notifications(), home.get_unread_notifications(), "notifications" in home.get_window()._sideBar.get_elements()) == ([], [], False)
        home.show_notification(home.get_notification_manager().get_notifications()[0].uuid)
        assert home.get_window().windowPage == "home"

    def test_right_given_to_a_guest(self):
        home = self.connect("Invited")
        self.install()
        assert home.get_user_identifier().set_user_right("lea", "useApplications", "allowed") == True
        home.check_user_session()
        home.show_application("music")
        # only this right: nothing of an administrator, nor the choice of the widgets
        assert home.get_element("start") is not None
        assert [name for name in ["authorize", "revoke", "widget:music"] if home.get_element(name) is not None] == []

        # a guest never changes its own rights
        home.show_account_page("userRights")
        assert home.get_window().windowPage == "home"
        home.manage_user("set_user_right", "openDoors", "allowed")
        home.change_user("set_user_right", "lea", "openDoors", "allowed")
        assert home.get_user_identifier().get_user("lea").userAllowedRights == ["useApplications"]

    def test_refused_action_gives_an_event(self):
        home = self.connect("Invited")
        events = []
        home.get_right_manager().on_event = events.append
        home.create_new_user("thief", "motdepasse3")
        home.authorize_mod("spaceship", "", True)
        assert [(type(event).__name__, event.targetUserRightName, event.refusedUserName) for event in events] == [("UserRightRefused", "manageUsers", "lea"), ("UserRightRefused", "manageMods", "lea")]
