"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *
from classes.applications.web import webServer as serverModule

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webAccounts_s(WebTests, unittest.TestCase):
    """
        security testing class of the accounts in a browser: WebServer, WebWindow and WebApplication with a UserIdentifier

            heritage:
                WebTests

            test list:
                refused visitors
                pause
                damaged accounts
                disabled account loses its window
                secrets
    """

    def setUp(self):
        WebTests.setUp(self)
        self.manager = self.create_accounts()
        self.create_web_application_folder()
        self.server = self.create_server()
        self.server.set_user_identifier(self.manager)

    def get_refusal(self, **message):
        """
            method used for send the first message of a visitor (return: str (reason of the refusal))
        """
        visitor = self.create_visitor(self.server)
        visitor.send(**message)

        return visitor.receive("reason")

    def test_security_refused_visitors(self):
        # the password of the house does not work anymore without a name
        assert self.get_refusal(password=TESTED_PASSWORD) == "badLogin"
        assert self.get_refusal(userName="lea", password="bad password") == "badLogin"
        assert self.get_refusal(userName=[], password=TESTED_PASSWORD) == "badLogin"
        assert self.get_refusal(session="unknown") == "sessionEnded"

        # a guest never opens an application
        assert self.get_refusal(userName="tom", password=TESTED_PASSWORD) == "notAllowed"

    def test_security_pause(self):
        for index in range(5):
            assert self.server.check_visitor("lea", "bad password", "127.0.0.1") == ""
        assert self.get_refusal(userName="lea", password=TESTED_PASSWORD) == "tooManyFailures"
        assert self.manager.get_waiting_time("lea") == 0

    def test_security_damaged_accounts(self):
        with open(self.manager._userStorage.storagePath, "wb") as openedFile:
            openedFile.write(b"damaged")
        assert self.get_refusal(userName="lea", password=TESTED_PASSWORD) == "accountsUnavailable"

        # the password of the house never replaces accounts which can not be read
        assert WebApplication(readOnly=False).get_user_identifier() is not None

    def test_security_disabled_account_loses_its_window(self):
        with mock.patch.object(serverModule, "WEB_SESSION_CHECK_INTERVAL", 0):
            visitor = self.create_visitor(self.server)
            visitor.enter(userName="lea")
            visitor.open_application()
            assert visitor.receive("picture") is not None
            assert self.manager.set_user_active("lea", False) == True
            visitor.send(kind="seen")
            assert visitor.receive("reason") == "sessionEnded"

    def test_security_secrets(self):
        visitor = self.create_visitor(self.server)
        visitor.enter(userName="lea")

        for exported in [str(self.server), self.server.to_json()]:
            for secret in [TESTED_PASSWORD, visitor.session]:
                assert secret not in exported
