"""extra import"""
import subprocess
import unittest

"""core imports"""
from tests.commons.commonClassTests_u import CommonClassTests_u
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webServer_u(WebTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the WebServer

            heritage:
                WebTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation and properties
                check methods
                update, from_dict and str
                set methods
                start and stop
                get_url
                check_visitor
                sessions
                get_applications
                start_window and end_window
                send and receive methods with a closed link
    """

    coreClass = WebServer

    def setUp(self):
        WebTests.setUp(self)
        self.instance = WebServer(serverPort=9000, serverIsOpen=True, id=1, readOnly=False, tags=["web"])

    def test_creation_and_properties(self):
        server = WebServer()
        assert (server.serverPort, server.serverIsOpen, server.readOnly, server.className) == (WEB_PORT, False, True, "WebServer")

        with self.assertRaises(ValueError):
            WebServer(serverPort=0)
        with self.assertRaises(TypeError):
            WebServer(serverIsOpen=1)

        for name, value in [("serverPort", 9001), ("serverIsOpen", False)]:
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            with self.assertRaises((TypeError, ValueError)):
                setattr(self.instance, name, "bad")
            with self.assertRaises(PermissionError):
                setattr(server, name, value)

    def test_check_methods(self):
        assert (self.instance.check_serverPort_conformity(), self.instance.check_serverIsOpen_conformity()) == (True, True)

        for name in ("_serverPort", "_serverIsOpen"):
            server = WebServer()
            setattr(server, name, "bad")
            assert server.check_attributes_conformity() == False
            assert server.isConform == False
            assert (server.to_dict(), str(server)) == ({}, NOT_CONFORM_TEXT)

        server = WebServer()
        server._id = "bad"
        assert server.check_attributes_conformity() == False

    def test_update_from_dict_and_str(self):
        assert self.instance.update({"serverPort": 9002, "unknown": 1}) == True
        assert self.instance.update({"tags": ["a"]}) == True
        assert (self.instance.update({}), self.instance.update(None), WebServer().update({"serverPort": 9002})) == (False, False, False)
        assert "serverPort: 9002" in str(self.instance)
        data = self.instance.to_dict()
        other = WebServer(readOnly=False)
        assert other.from_dict(data) == True
        assert other.serverPort == 9002
        assert other.from_dict(data | {"serverIsOpen": "bad", "serverPort": 9003}) == False
        assert other.serverPort == 9002
        assert (other.from_dict(None), WebServer().from_dict(data)) == (False, False)

    def test_set_methods(self):
        for method, value in [("set_password_record", {}), ("set_certificate_path", "path"), ("set_applications_method", list)]:
            assert getattr(self.instance, method)(value) == True
            assert getattr(self.instance, method)(5) == False
            assert getattr(WebServer(), method)(value) == False

    def test_start_and_stop(self):
        server = self.create_server()
        assert (server.is_started(), server.start()) == (True, False)
        other = WebServer(serverPort=server.serverPort, readOnly=False)
        assert (other.start(), other.is_started(), other.stop()) == (False, False, False)
        visitor = self.create_visitor(server)
        visitor.enter()
        assert server.stop() == True
        assert visitor.receive("nothing") is None
        assert (server.is_started(), server.stop(), WebServer().start()) == (False, False, False)

    def test_get_url(self):
        assert WebServer(serverPort=9000).get_url() == "http://127.0.0.1:9000"
        self.instance.set_certificate_path("path")
        assert self.instance.get_url() == f"https://{WebTool.get_house_address()}:9000"

    def test_check_visitor(self):
        server = self.create_server(isStarted=False)
        assert server.check_visitor("", TESTED_PASSWORD, "a") != ""

        for number in range(WEB_MAX_FAILURES):
            assert server.get_waiting_time("", "a") == 0
            assert server.check_visitor("", "a bad password", "a") == ""

        assert 0 < server.get_waiting_time("", "a") <= WEB_FAILURES_PAUSE
        assert server.check_visitor("", TESTED_PASSWORD, "a") == ""
        # the other visitors are not blocked
        assert server.check_visitor("", TESTED_PASSWORD, "b") != ""

        # the pause is finished: all the tries again
        server._failures["a"] = (WEB_MAX_FAILURES, time.monotonic() - WEB_FAILURES_PAUSE)
        assert server.check_visitor("", "a bad password", "a") == ""
        assert server._failures["a"][0] == 1
        assert server.check_visitor("", TESTED_PASSWORD, "a") != ""
        assert "a" not in server._failures

    def test_sessions(self):
        sessions = [self.instance.create_session() for number in range(MAX_WEB_SESSIONS + 1)]
        assert len(set(sessions)) == MAX_WEB_SESSIONS + 1
        assert (self.instance.check_session(sessions[0]), self.instance.check_session(sessions[1])) == ("", "senna")
        assert (self.instance.check_session("unknown"), self.instance.check_session([])) == ("", "")
        self.instance._sessions[sessions[1]] = time.monotonic() - 1
        assert self.instance.check_session(sessions[1]) == ""
        # a new password closes the sessions
        self.instance.set_password_record({})
        assert self.instance.check_session(sessions[2]) == ""

    def test_get_applications(self):
        assert self.instance.get_applications() == {}
        application = self.create_web_application_folder()
        self.create_web_application_folder("music", isAuthorized=False)
        self.instance.set_applications_method(lambda: self.folders)
        assert self.instance.get_applications() == {"weather": ("weather", application.applicationDirectory)}

    def test_start_and_end_window(self):
        size = {"width": 400, "height": 400, "pixelRatio": 1.0}
        assert self.instance.start_window(self.directory, size) is None
        application = self.create_web_application_folder()

        with mock.patch("subprocess.Popen", side_effect=OSError("refused")):
            assert self.instance.start_window(application.applicationDirectory, size) is None

        # a program which does not stop is killed
        program = mock.Mock()
        program.stdin.close.side_effect = OSError("already ended")
        program.wait.side_effect = [subprocess.TimeoutExpired("program", 1), 0]
        self.instance.end_window(program)
        assert program.kill.call_count == 1

    def test_closed_link(self):
        link = mock.Mock()
        link.send.side_effect = ConnectionClosed(None, None)
        link.recv.side_effect = TimeoutError()
        assert self.instance.refuse(link, "badPassword") == False
        assert self.instance.receive_message(link, 1) == {}
        # the window can not be started: the visitor is told, and its place is given back
        link.send.side_effect = None
        self.instance.open_window(link, self.directory, {"pixelRatio": 1.0})
        assert json.loads(link.send.call_args.args[0])["reason"] == "windowFailed"
        assert self.instance._windowsCount == 0
