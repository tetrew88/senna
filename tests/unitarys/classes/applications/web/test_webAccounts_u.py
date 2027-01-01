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
