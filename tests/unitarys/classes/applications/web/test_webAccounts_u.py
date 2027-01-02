"""extra import"""
import contextlib
import io
import unittest
import urllib.request

"""core imports"""
from tests.commons.testHelpers.testWebs import *
from classes.users.userIdentifiers.userClient import UserClient

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webAccounts_u(WebTests, unittest.TestCase):
    """
        testing class of the accounts in a browser: WebServer, WebWindow and WebApplication with a UserIdentifier

            heritage:
                WebTests

            test list:
                set user identifier
                sessions
                is visitor allowed
                without account
                page
                start of the application
                application
                right to open the applications
    """

    def setUp(self):
        WebTests.setUp(self)
        self.manager = self.create_accounts()
        self.server = self.create_server(isStarted=False)

    def test_set_user_identifier(self):
        assert self.server.set_user_identifier("bad") == WebServer().set_user_identifier(self.manager) == False
        assert self.server.set_user_identifier(self.manager) == True

    def test_sessions(self):
        self.server.set_user_identifier(self.manager)
        assert self.server.check_visitor("lea", "bad password", "phone") == self.server.check_visitor("", TESTED_PASSWORD, "phone") == ""
        session = self.server.check_visitor("lea", TESTED_PASSWORD, "phone")
        assert self.server.check_session(session) == "lea"
        assert (self.server.check_session("bad"), self.server.check_session(None)) == ("", "")
        assert (self.server.close_session(session), self.server.close_session(session), self.server.check_session(session)) == (True, False, "")

    def test_is_visitor_allowed(self):
        self.server.set_user_identifier(self.manager)
        assert [self.server.is_visitor_allowed(self.server.check_visitor(name, TESTED_PASSWORD, "phone")) for name in ["tetrew", "lea", "tom", "unknown"]] == [True, True, False, False]

    def test_without_account(self):
        session = self.server.create_session()
        assert self.server.is_visitor_allowed(session) == True
        assert (self.server.close_session(session), self.server.close_session(session), self.server.is_visitor_allowed(session)) == (True, False, False)

    def test_page(self):
        def get_page():
            with urllib.request.urlopen(self.server.get_url()) as answer:
                return answer.read()

        assert self.server.start() == True
        assert WEB_ACCOUNTS_MARK in get_page()
        assert self.server.set_user_identifier(self.manager) == True
        assert WEB_ACCOUNTS_IN_USE_MARK in get_page()

    def test_colors_of_the_page(self):
        assert (self.server.set_colors_method(1), WebServer().set_colors_method(dict)) == (False, False)
        assert self.server.get_colors_style() == ""
        # only the real colors, and only the awaited names
        assert self.server.set_colors_method(lambda: {"accent": "#112233", "text": "red;} body{", "other": "#112233"}) == True
        assert self.server.get_colors_style() == ":root{--accent:#112233}"
        assert self.server.start() == True
        with urllib.request.urlopen(self.server.get_url()) as answer:
            page = answer.read()
        assert (b":root{--accent:#112233}" in page, WEB_COLORS_MARK in page) == (True, False)

        # the theme of the screen
        application = WebApplication(readOnly=False)
        home = os.path.join(self.directory, "home")
        os.makedirs(os.path.join(home, APPLICATION_DATA_FOLDER_NAME))
        assert application.set_home_choices(home) == True
        assert all(WebTool.check_color_conformity(color) for color in application.get_page_colors().values())
        assert set(WEB_PAGE_COLORS) <= set(application.get_page_colors())

    def test_has_no_account(self):
        assert self.server.has_no_account() == False
        self.server.set_user_identifier(self.manager)
        assert self.server.has_no_account() == False
        self.server.set_user_identifier(UserManager.create_computer_manager(os.path.join(self.directory, "empty")))
        assert self.server.has_no_account() == True
        self.server.set_user_identifier(UserClient(readOnly=False))
        assert self.server.has_no_account() == False

    def test_launch_interface(self):
        directory = os.path.join(self.directory, "web")
        home = os.path.join(self.directory, "home")
        path = os.path.join(directory, APPLICATION_DATA_FOLDER_NAME, INTERFACE_CHOICES_FILE_NAME)
        os.makedirs(os.path.dirname(path))
        port = get_free_port()
        assert JsonFileTool.write_json_file(path, {"port": port, "isOpenToTheHouse": False, "homeDirectory": home, "launcherPath": "mine.py", "isSpared": False}) == True
        applications = []

        def end(application, timeout=None):
            applications.append(application)
            application.ask_stop()

        with mock.patch.object(WebApplication, "listen_system_requests"), mock.patch.object(WebApplication, "wait_stop", end), contextlib.redirect_stdout(io.StringIO()):
            assert WebApplication.launch_interface(directory) == APPLICATION_SUCCESS_CODE
            application = applications[0]
            assert (application._port, application._homeDirectory, application._homeLauncherPath, application._homeIsSpared) == (port, home, "mine.py", False)
            # the accounts are needed, never the password of the house
            assert application.get_user_identifier() is not None
            assert os.path.exists(os.path.join(directory, APPLICATION_DATA_FOLDER_NAME, WEB_PASSWORD_FILE_NAME)) == False

            # a server is already opened
            with mock.patch.object(ApplicationTool, "read_process_record", return_value={"pid": 1, "identity": "a"}), mock.patch("classes.applications.webApplication.ProcessTool.process_exists", return_value=True):
                assert WebApplication.launch_interface(directory) == APPLICATION_REFUSED_CODE

        # the wrong values are ignored
        for values in ([], {"port": "bad"}, {"homeDirectory": 5}):
            JsonFileTool.write_json_file(path, values)
            other = WebApplication(applicationDirectory=directory, readOnly=False)
            other.read_interface_choices()
            assert (other._port, other._homeDirectory) == (WEB_PORT, "")
        assert WebApplication().set_home_choices("a") == False

    def test_start_of_the_application(self):
        directory = os.path.join(self.directory, "web")
        os.makedirs(os.path.join(directory, APPLICATION_DATA_FOLDER_NAME))
        texts = io.StringIO()

        # the stop is asked before the start: the application ends immediately
        with contextlib.redirect_stdout(texts), mock.patch.object(WebApplication, "listen_system_requests"), mock.patch.object(WebApplication, "wait_stop", lambda application, timeout=None: application.ask_stop()):
            assert WebApplication.launch_web(directory, port=get_free_port()) == APPLICATION_SUCCESS_CODE
        assert "Connexion avec les comptes" in texts.getvalue()
        assert "Mot de passe" not in texts.getvalue()

        # the password of the house is not created
        assert os.path.exists(os.path.join(directory, APPLICATION_DATA_FOLDER_NAME, WEB_PASSWORD_FILE_NAME)) == False

    def test_application(self):
        application = WebApplication(readOnly=False)
        assert type(application.get_user_identifier()) is UserManager
        assert application.get_user_identifier() is application.get_user_identifier()

        # no account: the password of the house stays in use
        with mock.patch.object(WebApplication, "create_user_identifier", return_value=UserManager.create_computer_manager(os.path.join(self.directory, "empty"))):
            assert WebApplication(readOnly=False).get_user_identifier() is None
        # accounts of homeAutomationSystem
        with mock.patch.object(WebApplication, "create_user_identifier", return_value=UserClient(readOnly=False)):
            assert type(WebApplication(readOnly=False).get_user_identifier()) is UserClient

    def test_right_to_open_the_applications(self):
        events = []
        self.server.set_user_identifier(self.manager)
        self.manager.get_right_manager().on_event = events.append
        session = self.server.check_visitor("tom", TESTED_PASSWORD, "phone")
        assert (self.server.is_visitor_allowed(session), len(events)) == (False, 0)
        # the visitor tries to open one: the refusal gives an event
        assert (self.server.is_visitor_allowed(session, True), len(events)) == (False, 1)
        assert self.manager.set_user_right("tom", "useApplications", "allowed") == True
        assert self.server.is_visitor_allowed(session) == self.server.is_visitor_allowed(session, True) == True
