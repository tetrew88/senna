"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webHome_s(WebTests, unittest.TestCase):
    """
        security testing class of the home page in a browser

            test list:
                guest
                closed account
                requests of an application
                false application
    """

    def create_fake_window(self, server, session: str):
        """
            method used for add a visitor whose home page is a false program

                return:
                    link of the visitor
        """
        link = mock.Mock()
        server._visitorsSessions[link] = session
        server._windows[link] = {"program": mock.Mock(), "application": None, "applicationName": "", "size": {"width": 400, "height": 400, "pixelRatio": 1.0}, "lock": threading.RLock()}

        return link

    def read_answers(self, program):
        """
            method used for read the messages received by a false program
        """
        return [json.loads(call.args[0][4:]) for call in program.stdin.write.call_args_list]

    def test_security_guest(self):
        server = self.create_home_server("home")
        server.set_user_identifier(self.create_accounts())
        self.install_application()
        assert server.start() == True
        visitor = self.create_visitor(server)
        # the home page is opened, with the widgets only
        assert visitor.enter_home(userName="tom") is not None
        link = self.create_fake_window(server, visitor.session)

        # even if its home page asks it
        with mock.patch.object(server, "start_window") as start:
            assert server.open_application(link, "weather") == False
        assert start.called == False
        assert self.read_answers(server._windows[link]["program"]) == [{"kind": "show", "application": "weather", "isFailed": True}]
        assert server.is_window_allowed(link, visitor.session) == True
        server._windows[link]["application"] = mock.Mock()
        assert server.is_window_allowed(link, visitor.session) == False

    def test_security_closed_account(self):
        server = self.create_home_server("home")
        manager = self.create_accounts()
        server.set_user_identifier(manager)
        assert server.start() == True
        visitor = self.create_visitor(server)
        assert visitor.enter_home(userName="lea") is not None
        assert manager.set_user_active("lea", False) == True
        # the home page follows its account itself: the visitor does nothing
        assert visitor.receive("reason") == "loggedOut"
        assert self.wait_until(lambda: server._windowsCount == 0) == True

    def test_security_requests_of_an_application(self):
        server = self.create_home_server()
        link = self.create_fake_window(server, server.create_session())
        window = server._windows[link]
        window["application"] = mock.Mock()
        request = WEB_REQUEST_MARK + b'{"kind": "logout"}'
        # only the home page asks something to the server
        assert server.give_content(window["application"], link, request) == True
        assert (link.send.called, link.close.called) == (False, False)
        assert server.give_content(window["program"], link, request) == True
        assert json.loads(link.send.call_args.args[0])["reason"] == "loggedOut"
        assert server.check_session(server._visitorsSessions[link]) == ""

    def test_security_false_application(self):
        server = self.create_home_server()
        self.install_application()
        link = self.create_fake_window(server, server.create_session())
        directory = self.create_folder("music")
        self.folders.append(directory)

        with mock.patch.object(server, "start_window") as start:
            for name in ("music", "../weather", directory, "", None, ["weather"]):
                assert server.open_application(link, name) == False, name
        assert start.called == False
