"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

class Test_graphicInterfaceApplicationUsers_f(HomeUsersTests, unittest.TestCase):
    """
        functional testing class of the login and of the accounts pages of the GraphicInterfaceApplication

            heritage:
                HomeUsersTests

            test scenarios:
                1. First start: creation of the administrator, logout, login
                2. Stay connected: the next home page does not ask the password
                3. Management of the accounts by the administrator
                4. Change of its own password
                5. First account with the user of the computer
                6. Password that the computer can not check
                rights of a person
                pin
    """

    def test_scenario_first_start(self):
        home = self.open_home()
        assert (home.get_window().windowPage, home.get_window().sideBarIsVisible) == ("login", False)
        self.touch_choose_first()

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

    def test_scenario_user_of_the_computer(self):
        home = self.open_home()
        assert home.get_element("systemUser").displayText == HOME_TEXTS["systemUser"].format("senna")

        # wrong password, then too many ones
        self.systemAnswer = False
        for index in range(5):
            self.write_in(systemPassword="wrong password")
            self.touch("createSystem")
            self.wait_message("login", "passwordFailed")
        assert home._accountMessage["displayText"] == HOME_TEXTS["loginPaused"].format(60)
        home.get_user_identifier()._loginErrors.clear()

        self.systemAnswer = True
        self.write_in(systemPassword="motdepasse1")
        self.touch("createSystem")
        self.wait_page("home")
        assert (home._userSession.userName, home._userSession.userCategory) == ("senna", "Admin")
        # then the account does not depend on the computer anymore
        self.systemAnswer = False
        assert home.get_user_identifier().login("senna", "motdepasse1") is not False

    def test_scenario_password_that_the_computer_can_not_check(self):
        home = self.open_home()
        self.write_in(systemPassword="1234")
        self.touch("createSystem")
        self.wait_message("login", "passwordFailed")
        # same name, other password
        assert home.get_element("firstName").inputValue == "senna"
        self.write_in(firstPassword="motdepasse1", firstPasswordAgain="motdepasse1")
        self.touch("createFirst")
        self.wait_page("home")
        assert home._userSession.userName == "senna"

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
        # the lock is not used: a PIN code would be useless
        assert home.get_element("pinCard") is None

        for old, title in [("motdepasse9", "passwordFailed"), ("motdepasse1", "passwordChanged")]:
            self.write_in(oldPassword=old, newPassword="motdepasse2", newPasswordAgain="motdepasse2")
            self.touch("changePassword")
            self.wait_message("account", title)

        assert home.get_user_identifier().login("tetrew", "motdepasse2") is not False

    def test_functional_notifications(self):
        # each account has its own unread notifications
        home = self.connect("SuperUser")
        manager = home.get_notification_manager()
        assert manager.notify("motion", "corridor") == True
        home.refresh()
        notification = manager.get_notifications()[0]
        self.touch(f"notification:{notification.uuid}")
        assert self.wait_for(lambda: home.get_unread_notifications() == []) == True
        assert manager.get_notification(notification.uuid).notificationReaders == ["lea"]
        assert len(manager.get_unread_notifications("tetrew")) == 1

        # only an administrator erases all of them
        home.show_page("notifications")
        assert home.get_element("eraseNotifications") is None

    def test_scenario_rights_of_a_person(self):
        home = self.connect("Admin")
        manager = home.get_user_identifier()
        assert manager.create_user("tom", "motdepasse3") == True
        home.show_user("tom")
        self.touch("showUserRights")
        self.touch("right:openDoors")
        self.wait_message("userRights", "userChanged")
        assert manager.get_user("tom").userAllowedRights == ["openDoors"]
        assert self.wait_for(lambda: home.get_element("resetRights") is not None) == True
        self.touch("right:controlLights")
        assert self.wait_for(lambda: manager.get_user("tom").userRefusedRights == ["controlLights"]) == True
        assert self.wait_for(lambda: home._accountWorkInProgress == False) == True
        self.touch("resetRights")
        assert self.wait_for(lambda: manager.get_user("tom").userAllowedRights + manager.get_user("tom").userRefusedRights == []) == True
        assert self.wait_for(lambda: home._accountWorkInProgress == False) == True
        self.touch("rightsBack")
        assert home.get_window().windowPage == "user"

    def test_scenario_pin(self):
        home = self.open_home()
        self.create_admin()
        with mock.patch.object(type(home), "is_lock_used", return_value=True):
            home.show_account_page("account")

            for password, pin, pinAgain, title in [("motdepasse1", "1234", "4321", "pinFailed"), ("motdepasse1", "12", "12", "pinFailed"), ("motdepasse9", "1234", "1234", "pinFailed"), ("motdepasse1", "1234", "1234", "pinChanged")]:
                home._accountMessage = None
                self.write_in(pinPassword=password, newPin=pin, newPinAgain=pinAgain)
                self.touch("changePin")
                self.wait_message("account", title)

            assert home.get_user_identifier().can_use_pin(home._userSessionToken) == True

            for title in ["pinRemoved", "pinFailed"]:
                self.touch("removePin")
                self.wait_message("account", title)
