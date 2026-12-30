"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.users.userServer import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_userServer_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserServer

            heritage:
                UsersTests
                CommonClassTests_u

            test list:
                start and stop
                receive message
                answer requests
                get answer
                bad creation
    """

    coreClass = UserServer

    def setUp(self):
        UsersTests.setUp(self)
        self.instance = UserServer(readOnly=False)
        self.manager = self.create_manager()

    def test_start_and_stop(self):
        server = NetworkServer(networkServerName="server")
        assert self.instance.stop() == UserServer().start(self.manager, server) == self.instance.start("bad", server) == self.instance.start(self.manager, "bad") == False
        assert self.instance.start(self.manager, server) == True
        assert (self.instance.is_running(), self.instance.start(self.manager, server)) == (True, False)
        assert (self.instance.stop(), self.instance.is_running()) == (True, False)

    def test_receive_message(self):
        request = Message(messageSubject=USER_REQUEST_SUBJECT, messageContent={})
        assert self.instance.receive_message(Message(messageSubject="other")) == self.instance.receive_message(None) == False
        assert self.instance.receive_message(request) == True

        # full queue: the request is forgotten
        self.instance._requests = queue.Queue(1)
        with mock.patch.object(self.instance, "is_running", return_value=True):
            assert self.instance.receive_message(request) == self.instance.receive_message(request) == True
        assert self.instance._requests.qsize() == 1

    def test_answer_requests(self):
        requests = queue.Queue()
        self.instance._userIdentifier = self.manager
        self.instance._networkServer = mock.Mock()

        # a bad request does not stop the thread
        for message in ["bad", Message(messageSubject=USER_REQUEST_SUBJECT, messageSender="media", messageContent={"requestId": "a", "action": "unknown", "values": {}}), None]:
            requests.put(message)
        self.instance.answer_requests(requests)
        name, answer = self.instance._networkServer.send_message.call_args[0]
        assert (name, answer.messageSubject, answer.messageContent) == ("media", USER_ANSWER_SUBJECT, {"requestId": "a", "result": None})

    def test_get_answer(self):
        self.instance._userIdentifier = self.manager
        answer = self.instance.get_answer("media", "login", {"userName": "lea", "password": OTHER_PASSWORD, "userAddress": "", "stayConnected": False})
        assert (answer["session"]["userName"], answer["session"]["userAddress"]) == ("lea", "media:")
        values = {"sessionToken": answer["token"], "password": OTHER_PASSWORD, "newPassword": PASSWORD, "userName": "lea"}
        assert self.instance.get_answer("media", "checkSession", values)["token"] == answer["token"]
        assert [self.instance.get_answer("media", action, values) for action in ["changePassword", "getWaitingTime", "logout", "checkSession", "create_user"]] == [True, 0, True, False, None]
        assert self.instance.get_answer("media", "login", None) is None

    def test_bad_creation(self):
        with self.assertRaises(TypeError):
            UserServer(id="bad")
