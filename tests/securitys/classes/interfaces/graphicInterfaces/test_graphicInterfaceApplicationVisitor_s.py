"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_graphicInterfaceApplicationVisitor_s(HomeUsersTests, unittest.TestCase):
    """
        security testing class of the GraphicInterfaceApplication shown to a visitor in a browser

            test list:
                password of the house
                name of the file
                end of the session
    """

    def setUp(self):
        HomeUsersTests.setUp(self)
        self.webWindow = mock.Mock()
        self.home._webWindow = self.webWindow

    def test_password_of_the_house(self):
        # the session of the screen is never given to a visitor
        assert SecretKeyTool.save_secret_key("session-of-the-screen-0123456789abcdef", self.home.get_data_path(HOME_SESSION_FILE_NAME)) == True
        home = self.open_home()
        assert (home._userSessionToken, home.is_login_needed(), home.is_first_start()) == ("", False, False)
        assert home.get_window().windowPage == "home"
        assert [home.is_allowed(name) for name in ("controlLights", "useApplications", "manageUsers")] == [True, True, False]
        assert (home.can_add_folders(), home.is_manager_shown()) == (False, False)

        with mock.patch.object(home, "execute_in_thread") as execute:
            home.import_dropped_folders([self.sourcePath])
        assert execute.called == False

        for page in ("users", "account"):
            home.show_page(page)
            assert home.get_window().windowPage == "home", page

        home.show_page("settings")
        assert home.get_element(HOME_COLORS[0]) is None

    def test_name_of_the_file(self):
        folder = os.path.join(self.home.get_data_path(HOME_VISITORS_FOLDER_NAME))

        for name in ("../../home", "a/b", "C:\\windows", "\u00e9" * 32):
            self.home._visitorName = name
            assert os.path.dirname(os.path.abspath(self.home.get_choices_path())) == os.path.abspath(folder), name

    def test_end_of_the_session(self):
        manager = self.home.get_user_identifier()
        assert manager.create_first_administrator("tetrew", "motdepasse1") == True
        assert self.home.set_user_session_token(manager.login("tetrew", "motdepasse1", "phone").userSessionToken) == True
        home = self.open_home()
        assert (home.is_allowed("manageUsers"), home.can_add_folders()) == (True, False)
        home.logout_user()
        home.refresh()
        # the rights of the password of the house are not given to a finished session
        assert (home.is_login_needed(), home.is_allowed("controlLights"), home.is_allowed("useApplications")) == (True, False, False)
        assert self.webWindow.ask_server.call_args.args == ({"kind": "logout"},)
