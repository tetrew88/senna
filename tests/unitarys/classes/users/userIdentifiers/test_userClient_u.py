"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.users.userIdentifiers import userClient as clientModule
from classes.users.userIdentifiers.userClient import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_userClient_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserClient

            heritage:
                UsersTests
                CommonClassTests_u

            test list:
                start
                without answer
                receive message
                read session
                bad creation
                lock without answer
    """

    coreClass = UserClient

    def setUp(self):
        UsersTests.setUp(self)
        self.instance = UserClient(readOnly=False)

    def test_start(self):
        client = NetworkClient(networkClientName="media")
        assert self.instance.is_available() == UserClient().start(client) == self.instance.start("bad") == False
        assert self.instance.start(client) == True
        assert self.instance.is_available() == False

    def test_without_answer(self):
        assert self.instance.login("a", "b") == self.instance.check_session("a") == self.instance.logout("a") == self.instance.change_password("a", "b", "c") == False
        assert self.instance.get_waiting_time("a") == 0

        # connected, but nobody answers
        self.instance._networkClient = mock.Mock(networkClientIsConnected=True)
        with mock.patch.object(clientModule, "USER_REQUEST_TIMEOUT", 0.01):
            for isSent in [True, False]:
                self.instance._networkClient.send_message.return_value = isSent
                assert self.instance.ask("login", {}) is None
        assert self.instance._requests == {}

    def test_receive_message(self):
        assert self.instance.receive_message(Message(messageSubject="other")) == self.instance.receive_message(None) == False

        # an answer that nobody waits for
        for requestId in ["unknown", 1, None, []]:
            assert self.instance.receive_message(Message(messageSubject=USER_ANSWER_SUBJECT, messageContent={"requestId": requestId})) == True

    def test_read_session(self):
        session = UserSession(userSessionToken="token", userName="tetrew")
        assert self.instance.read_session({"session": session.to_dict(), "token": "token"}).userSessionToken == "token"

        for answer in [None, False, {}, {"session": session.to_dict(), "token": "other"}, {"session": {}, "token": "token"}, {"session": UserSession().to_dict(), "token": ""}]:
            assert self.instance.read_session(answer) == False

    def test_bad_creation(self):
        with self.assertRaises(TypeError):
            UserClient(id="bad")

    def test_lock_without_answer(self):
        assert self.instance.lock_session("a") == self.instance.unlock_session("a", "b") == False
