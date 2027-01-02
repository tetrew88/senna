"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from tests.commons.testHelpers.testHome import *
from classes.users.userIdentifiers.userClient import UserClient
from classes.users.userSession import UserSession

class Test_graphicInterfaceApplicationUsers_u(HomeUsersTests, unittest.TestCase):
    """
        testing class of the login and of the accounts pages of the GraphicInterfaceApplication

            heritage:
                HomeUsersTests

            test list:
                page without accounts
                user of the computer
                category text
                messages of a refused login
                password of the account page
                key Enter
                only one work at the same time
                password reset
                account removed by another program
                check of the session
                accounts of another computer
                page of the rights
                right removed since the creation of the page
    """

    def test_page_without_accounts(self):
        GraphicInterfaceApplication.create_user_identifier = lambda home: None
        self.home = self.create_home()
        home = self.open_home()
        home.load_session()
        home.show_page("account")
        assert (home.get_window().windowPage, home.is_login_needed(), home.is_allowed("manageUsers")) == ("home", False, True)

    def test_user_of_the_computer(self):
        # password good for the computer, but too short for senna
        self.systemAnswer = True
        assert self.home.create_system_user("short") == False
        assert (self.home._systemUserIsProposed, self.home.get_user_identifier().get_users()) == (False, [])

        # name that senna can not use
        self.home._systemUserIsProposed = True
        with mock.patch.object(UserTool, "get_system_user_name", return_value="a" * 40):
            self.open_home()
            assert self.home.get_element("firstName").inputValue == ""

        self.home._accountWorkInProgress = True
        self.home.ask_system_user()
        assert self.home.get_user_identifier().get_users() == []

    def test_category_text(self):
        assert self.home.get_category_text("Admin") == "Administrateur"
        assert self.home.get_category_text("Child") == "Child"

    def test_messages_of_a_refused_login(self):
        self.connect("Invited")
        self.home.forget_session()
        manager = self.home.get_user_identifier()

        with mock.patch.object(manager, "login", return_value=False):
            with mock.patch.object(manager, "get_waiting_time", return_value=60):
                assert self.home.login_user("lea", "a", False) == False
                assert self.home._accountMessage["displayText"] == HOME_TEXTS["loginPaused"].format(60)
            with mock.patch.object(manager, "is_available", return_value=False):
                assert self.home.login_user("lea", "a", False) == False
                assert self.home._accountMessage["displayText"] == HOME_TEXTS["loginUnavailable"]

    def test_password_of_the_account_page(self):
        self.connect("Invited")
        self.home.show_account_page("account")
        assert self.home.get_element("showUsers") is None
        self.write_in(oldPassword="motdepasse2", newPassword="motdepasse3", newPasswordAgain="other")
        self.touch("changePassword")
        self.wait_message("account", "passwordFailed")

    def test_key_enter(self):
        self.connect("Invited")
        self.home.show_account_page("account")
        self.write_in(oldPassword="motdepasse2", newPassword="motdepasse3")
        # a field is still empty: nothing is asked
        self.home.get_element("newPassword").receive_return()
        assert self.home._accountMessage is None or self.home._accountMessage["bannerTitle"] != HOME_TEXTS["passwordFailed"]
        self.write_in(newPasswordAgain="other")
        QTest.keyClick(self.home.get_element("newPasswordAgain")._field, Qt.Key.Key_Return)
        self.wait_message("account", "passwordFailed")

        # login page
        self.home.forget_session()
        self.home.refresh()
        self.wait_page("login")
        self.write_in(loginName="lea", loginPassword="bad password")

        with mock.patch.object(self.home, "execute_account_work") as execute:
            QTest.keyClick(self.home.get_element("loginPassword")._field, Qt.Key.Key_Enter)

        assert execute.call_args.args[:3] == (self.home.login_user, "lea", "bad password")

    def test_only_one_work(self):
        self.connect("Admin")
        calls = []
        self.home._accountWorkInProgress = True

        with mock.patch.object(self.home, "execute_in_thread", side_effect=lambda *values: calls.append(values)):
            for page, method in [("login", self.home.ask_login), ("login", self.home.ask_first_user), ("account", self.home.ask_password_change), ("users", self.home.ask_new_user)]:
                method()
            self.home.execute_account_work(self.home.logout_user)
            self.home._sessionCheckInProgress = True
            self.home.watch_user_session()
        assert calls == []

    def test_password_reset(self):
        self.connect("Admin")
        self.home.show_user("tetrew")
        self.write_in(resetPassword="motdepasse3", resetPasswordAgain="other")
        self.touch("resetButton")
        self.wait_message("user", "passwordFailed")
        self.home.show_account_page("users")
        self.write_in(newUserPassword="motdepasse3", newUserPasswordAgain="other")
        self.touch("createUser")
        self.wait_message("users", "passwordFailed")

    def test_account_removed_by_another_program(self):
        self.connect("Admin")
        manager = self.home.get_user_identifier()
        assert manager.create_user("tom", "motdepasse3") == True
        self.home.show_user("tom")
        assert self.home.get_window().windowPage == "user"
        assert manager.remove_user("tom") == True
        self.home.refresh()
        self.wait_page("users")

    def test_check_of_the_session(self):
        self.connect("Admin")
        manager = self.home.get_user_identifier()
        token = self.home._userSessionToken

        # the accounts do not answer: nobody is disconnected
        with mock.patch.object(manager, "is_available", return_value=False):
            self.home.check_user_session()
        assert self.home._userSession.userName == "lea"

        # another login during the check: its session is not replaced by the answer about the old one
        def change_user():
            self.home._userSessionToken = "other"
            return False

        with mock.patch.object(self.home, "get_user_session", side_effect=change_user):
            self.home.check_user_session()
        assert self.home._userSession.userName == "lea"
        self.home._userSessionToken = token

    def test_accounts_of_another_computer(self):
        # a home page which asks homeAutomationSystem: nobody can create the first administrator there, or manage the accounts
        GraphicInterfaceApplication.create_user_identifier = lambda home: UserClient(readOnly=False)
        self.home = self.create_home()
        home = self.open_home()
        assert (home.is_first_start(), home.is_manager_shown()) == (False, False)
        assert home.get_element("loginText").displayText == HOME_TEXTS["loginUnavailable"]
        home._userSession = UserSession(userName="tetrew", userCategories=["Admin", "SuperUser", "User"])
        home.refresh()
        home.show_account_page("account")
        assert home.get_element("showUsers") is None

    def test_page_of_the_rights(self):
        home = self.connect("Admin")
        manager = home.get_user_identifier()
        assert manager.create_user("tom", "motdepasse3") == True
        home.show_user("tetrew")
        assert home.get_element("showUserRights") is None
        home.show_user("tom")
        home.get_element("showUserRights")
        home.show_account_page("userRights")
        assert home.get_window().windowPage == "userRights"
        assert (home.get_element("right:controlLights").switchIsOn, home.get_element("right:openDoors").switchIsOn) == (True, False)
        assert (home.get_element("right:manageUsers"), home.get_element("resetRights")) == (None, None)

        assert manager.set_user_right("tom", "openDoors", "allowed") == True
        home.refresh()
        assert (home.get_element("right:openDoors").switchIsOn, home.get_element("resetRights") is not None) == (True, True)

        # removed by another program
        assert manager.remove_user("tom") == True
        home.refresh()
        assert home.get_window().windowPage == "users"

    def test_right_removed_since_the_creation_of_the_page(self):
        home = self.connect("SuperUser")
        manager = home.get_user_identifier()

        with mock.patch.object(home, "execute_in_thread") as execute:
            home.execute_with_right("useApplications", print, 1)
            execute.assert_called_once_with(print, 1)
            assert manager.set_user_right("lea", "useApplications", "refused") == True
            home.check_user_session()
            home.execute_with_right("useApplications", print, 1)
            assert execute.call_count == 1

        assert manager.set_user_right("lea", "customizeHome", "refused") == manager.set_user_right("lea", "seeNotifications", "refused") == True
        home.check_user_session()
        home.show_widget("music", True)
        assert home.get_choices()["widgets"] == []

        for page in ("widgets", "notifications"):
            home.show_page(page)
            assert home.get_window().windowPage == "home"
