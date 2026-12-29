"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHome import *

class Test_homeApplicationUsers_f(HomeUsersTests, unittest.TestCase):
    """
        functional testing class of the login and of the accounts pages of the HomeApplication

            heritage:
                HomeUsersTests

            test scenarios:
                1. First start: creation of the administrator, logout, login
                2. Stay connected: the next home page does not ask the password
                3. Management of the accounts by the administrator
                4. Change of its own password
    """

    def test_scenario_first_start(self):
        home = self.open_home()
        assert (home.get_window().windowPage, home.get_window().sideBarIsVisible) == ("login", False)

        self.write_in(firstName="tetrew", firstPassword="motdepasse1", firstPasswordAgain="other")
        self.touch("createFirst")
        self.wait_message("login", "passwordFailed")
        self.write_in(firstName="tetrew", firstPassword="short", firstPasswordAgain="short")
        self.touch("createFirst")
        assert self.wait_for(lambda: home.get_element("loginMessage").displayText == "8 caractères ou plus") == True
        self.write_in(firstPassword="motdepasse1", firstPasswordAgain="motdepasse1", firstName=" ")
        self.touch("createFirst")
        self.wait_message("login", "userFailed")

        self.create_admin()
        assert (home.get_window().sideBarIsVisible, home._userSession.userCategory) == (True, "Admin")

        home.show_page("settings")
        self.touch("showAccount")
        assert home.get_element("accountCategory").displayText == "Administrateur"
        self.touch("logout")
        self.wait_page("login")
        assert home.get_user_session() is False

        self.login("tetrew", "motdepasse2")
        self.wait_message("login", "loginFailed")
        assert (home.get_element("loginName").inputValue, home.get_element("loginPassword").inputValue) == ("tetrew", "")
        self.login("Tetrew", "motdepasse1")
        self.wait_page("settings")

    def test_scenario_stay_connected(self):
        home = self.open_home()
        self.create_admin()
        home.logout_user()
        home.refresh()
        self.touch("loginStay")
        self.login("tetrew", "motdepasse1")
        self.wait_page("home")
        path = home.get_data_path(HOME_SESSION_FILE_NAME)
        assert self.wait_for(lambda: os.path.isfile(path)) == True
        home.end_window()
        home.on_stop()

        self.home = self.create_home()
        home = self.open_home()
        assert (home.get_window().windowPage, home._userSession.userName) == ("home", "tetrew")

        # closed from another place: the login page comes back
        home.get_user_identifier().logout(home._userSessionToken)
        home.watch_user_session()
        self.wait_page("login")
        assert os.path.exists(path) == False

    def test_scenario_management(self):
        home = self.open_home()
        self.create_admin()
        manager = home.get_user_identifier()
        home.show_account_page("account")
        self.touch("showUsers")
        self.write_in(newUserName="Léa", newUserPassword="motdepasse2", newUserPasswordAgain="motdepasse2")
        self.touch("createUser")
        self.wait_message("users", "userCreated")
        assert manager.get_user("léa").userCategory == "Invited"

        self.write_in(newUserName="léa", newUserPassword="motdepasse2", newUserPasswordAgain="motdepasse2")
        self.touch("createUser")
        self.wait_message("users", "userFailed")

        self.touch("user:Léa")
        self.touch("category:SuperUser")
        self.wait_message("user", "userChanged")
        assert manager.get_user("Léa").userCategory == "SuperUser"
        self.touch("userIsActive")
        assert self.wait_for(lambda: manager.get_user("Léa").isActive == False) == True
        assert self.wait_for(lambda: home._accountWorkInProgress == False) == True
        self.write_in(resetPassword="motdepasse3", resetPasswordAgain="motdepasse3")
        self.touch("resetButton")
        assert self.wait_for(lambda: manager.find_user("Léa").check_password("motdepasse3")) == True
        assert self.wait_for(lambda: home._accountWorkInProgress == False) == True

        # two touches for remove
        self.touch("removeUser")
        assert self.wait_for(lambda: home.get_element("removeUser").inputText == HOME_TEXTS["confirmRemoveUser"]) == True
        assert manager.get_user("Léa") is not None
        self.touch("removeUser")
        self.wait_page("users")
        assert manager.get_user("Léa") is None

        # the last administrator stays
        self.touch("user:tetrew")
        self.touch("category:Invited")
        self.wait_message("user", "userFailed")
        self.touch("userBack")
        self.touch("usersBack")
        self.touch("accountBack")
        assert home.get_window().windowPage == "settings"

    def test_scenario_password(self):
        home = self.open_home()
        self.create_admin()
        home.show_account_page("account")

        for old, title in [("motdepasse9", "passwordFailed"), ("motdepasse1", "passwordChanged")]:
            self.write_in(oldPassword=old, newPassword="motdepasse2", newPasswordAgain="motdepasse2")
            self.touch("changePassword")
            self.wait_message("account", title)

        assert home.get_user_identifier().login("tetrew", "motdepasse2") is not False
