"""extra import"""
import io
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

SIZE = {"width": 400, "height": 400, "pixelRatio": 1.0}

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webHome_u(WebTests, unittest.TestCase):
    """
        testing class of the home page in a browser: WebServer and WebWindow

            test list:
                set home directory
                start window
                set home launcher
                open spare window
                give message
                give content
                open and close application
                end of the programs
                home page closed
                launch home
                hidden window
    """

    def setUp(self):
        WebTests.setUp(self)
        self.server = self.create_home_server()
        self.link = mock.Mock()
        self.program = mock.Mock()
        self.server._visitorsSessions[self.link] = self.server.create_session()
        self.window = {"program": self.program, "application": None, "applicationName": "", "spareIsUsed": False, "isClosed": False, "size": SIZE, "lock": threading.RLock()}
        self.server._windows[self.link] = self.window

    def read_messages(self, program):
        """
            method used for read the messages received by a false program
        """
        messages = [json.loads(call.args[0][4:]) for call in program.stdin.write.call_args_list]
        program.stdin.write.reset_mock()

        return messages

    def create_pictures(self, *contents):
        """
            method used for create the output of a false program
        """
        output = io.BytesIO()

        for content in contents:
            WebTool.send_to_program(output, content)

        output.seek(0)

        return output

    def test_set_home_directory(self):
        assert (self.server.set_home_directory(5), WebServer().set_home_directory("home")) == (False, False)
        assert self.server.set_home_directory("home") == True

    def test_start_window(self):
        with mock.patch("subprocess.Popen") as popen:
            assert self.server.start_window("", SIZE) is popen.return_value
        assert popen.call_args.args[0][2:] == [self.homeDirectory, WEB_HOME_MARK]
        assert popen.call_args.kwargs["env"]["QT_QPA_PLATFORM"] == "offscreen"
        self.server.set_home_directory(os.path.join(self.directory, "unknown"))
        assert self.server.start_window("", SIZE) is None

    def test_set_home_launcher(self):
        assert (self.server.set_home_launcher(5), self.server.set_home_launcher("", 1), WebServer().set_home_launcher("")) == (False, False, False)
        launcherPath = self.write_launcher()

        with mock.patch("subprocess.Popen") as popen:
            assert self.server.start_window("", SIZE) is popen.return_value
            assert popen.call_args.args[0][2:] == [self.homeDirectory, WEB_INTERFACE_MARK, launcherPath]
            # the one of senna takes its place
            assert self.server.start_window("", SIZE, homeIsSpare=True) is popen.return_value
            assert popen.call_args.args[0][2:] == [self.homeDirectory, WEB_HOME_MARK]

    def write_launcher(self, isSpared: bool = True):
        """
            method used for give to the server the interface of a system
        """
        launcherPath = os.path.join(self.directory, "launcher.py")
        self.write_file(launcherPath, "")
        assert self.server.set_home_launcher(launcherPath, isSpared) == True

        return launcherPath

    def test_open_spare_window(self):
        # it is already the one of senna
        assert self.server.open_spare_window(self.link, self.program) == False
        self.write_launcher(isSpared=False)
        assert self.server.open_spare_window(self.link, self.program) == False
        self.write_launcher()
        spare = mock.Mock()

        with mock.patch.object(self.server, "start_window", return_value=spare) as start, mock.patch.object(self.server, "give_pictures"), mock.patch.object(self.server, "end_window") as end:
            # the message of the visitor waits the spare interface
            self.program.stdin.write.side_effect = OSError("ended")
            assert self.server.give_message(self.link, {"kind": "seen"}) == True
            assert self.server.open_spare_window(self.link, self.program) == True
            assert (self.window["program"], start.call_args.kwargs) == (spare, {"homeIsSpare": True})
            end.assert_called_once_with(self.program)
            # only one time
            assert self.server.open_spare_window(self.link, spare) == False

            # the visitor leaves during the start
            self.window |= {"spareIsUsed": False, "isClosed": True, "program": self.program}
            assert self.server.open_spare_window(self.link, self.program) == False
            assert end.call_args.args == (spare,)
            start.return_value = None
            self.window |= {"spareIsUsed": False, "isClosed": False}
            assert self.server.open_spare_window(self.link, self.program) == False

    def test_give_message(self):
        assert self.server.give_message(self.link, {"kind": "seen"}) == True
        assert self.server.give_message(self.link, {"kind": "size"} | SIZE | {"width": 500}) == True
        assert self.window["size"] == SIZE | {"width": 500}
        # nothing to close
        assert self.server.give_message(self.link, {"kind": "back"}) == True
        assert [message["kind"] for message in self.read_messages(self.program)] == ["seen", "size"]

        # over the home page, the application receives the messages, and its end does not close the link
        self.window["application"] = mock.Mock()
        self.window["application"].stdin.write.side_effect = OSError("ended")
        assert self.server.give_message(self.link, {"kind": "seen"}) == True
        assert self.read_messages(self.program) == []
        self.window["application"] = None
        self.program.stdin.write.side_effect = OSError("ended")
        assert self.server.give_message(self.link, {"kind": "seen"}) == False

    def test_give_content(self):
        assert self.server.give_content(self.program, self.link, WEB_PICTURE_MARK + b"picture") == True
        assert self.server.give_content(self.program, self.link, WEB_TEXT_MARK + b"{}") == True
        assert [call.args[0] for call in self.link.send.call_args_list] == [b"picture", "{}"]
        # the hidden home page
        self.window["application"] = mock.Mock()
        assert self.server.give_content(self.program, self.link, WEB_PICTURE_MARK + b"picture") == True
        assert self.server.give_content(self.program, self.link, WEB_REQUEST_MARK + b'{"kind": "unknown"}') == True
        assert self.link.send.call_count == 2
        # the visitor left
        assert self.server.give_content(self.program, mock.Mock(), WEB_TEXT_MARK + b"{}") == False

    def test_open_and_close_application(self):
        self.install_application()
        application = mock.Mock()
        self.server.set_user_identifier(self.create_accounts())
        self.server._visitorsSessions[self.link] = self.server.check_visitor("lea", TESTED_PASSWORD, "phone")

        with mock.patch.object(self.server, "start_window", return_value=application), mock.patch.object(self.server, "give_pictures"):
            self.server.answer_window(self.link, {"kind": "open", "application": "weather"})
            assert self.window["application"] is application
            # only one application over the home page
            assert self.server.open_application(self.link, "weather") == False

        assert [message["kind"] for message in self.read_messages(application)] == ["user", "size"]
        assert [message["kind"] for message in self.read_messages(self.program)] == ["hide", "show"]
        assert json.loads(self.link.send.call_args.args[0]) == {"window": "weather"}
        assert self.server.close_application(self.link, mock.Mock()) == False
        assert self.server.close_application(self.link, application) == True
        assert json.loads(self.link.send.call_args.args[0]) == {"window": ""}
        assert self.read_messages(self.program) == [{"kind": "size"} | SIZE, {"kind": "show", "application": "weather", "isFailed": False}]
        assert self.wait_until(lambda: application.wait.called) == True

    def test_end_of_the_programs(self):
        # an application which showed something, then one which showed nothing
        for contents, isFailed in [([WEB_TEXT_MARK + b"{}", WEB_PICTURE_MARK + b"picture"], False), ([WEB_TEXT_MARK + b"{}"], True)]:
            application = mock.Mock()
            application.stdout = self.create_pictures(*contents)
            self.window["application"] = application
            self.server.give_pictures(application, self.link)
            assert self.read_messages(self.program)[-1]["isFailed"] == isFailed
            assert self.link.close.called == False

        # the home page itself
        self.program.stdout = self.create_pictures()
        self.server.give_pictures(self.program, self.link)
        assert json.loads(self.link.send.call_args.args[0])["reason"] == "windowFailed"
        assert self.link.close.called == True

    def test_home_page_closed(self):
        # the visitor leaves during the use of an application: the two programs are ended
        application = mock.Mock()

        def leave(connection):
            self.server._windows[connection]["application"] = application

        with mock.patch.object(self.server, "start_window", return_value=self.program), mock.patch.object(self.server, "give_pictures"), mock.patch.object(self.server, "give_messages", side_effect=leave):
            self.server.open_window(self.link, "", SIZE)
        assert (application.wait.called, self.program.wait.called, self.server._windows) == (True, True, {})

    def test_launch_home(self):
        inputFile = self.create_pictures(json.dumps({"kind": "size"} | SIZE).encode())
        outputFile = io.BytesIO()

        with mock.patch.object(WebWindow, "take_program_files", return_value=(inputFile, outputFile)), mock.patch.object(ProcessTool, "set_senna_program_name"):
            # the visitor leaves immediately
            assert WebWindow.launch_home(self.homeDirectory) == APPLICATION_SUCCESS_CODE

    def test_hidden_window(self):
        application = self.create_graphic_application()
        application._window = application.create_window()
        self.addCleanup(application.end_window)
        output = io.BytesIO()
        webWindow = WebWindow(readOnly=False)
        webWindow.set_link(application, self.create_pictures(json.dumps({"kind": "size"} | SIZE).encode()), output)
        assert webWindow.open(application.get_window()) == True
        webWindow.refresh()
        assert webWindow.use_message({"kind": "hide"}) == True
        size = len(output.getvalue())
        webWindow.refresh()
        assert len(output.getvalue()) == size

        with mock.patch.object(application, "on_visitor_return") as onReturn:
            assert webWindow.use_message({"kind": "show", "application": "weather", "isFailed": False}) == True
        assert onReturn.call_args.args == ("weather", False)
        assert application.on_visitor_return("weather", False) is None
        # the whole window is sent again
        webWindow.refresh()
        assert len(output.getvalue()) >= 2 * size - 100
        size = len(output.getvalue())
        assert webWindow.ask_server({"kind": "logout"}) == True
        assert output.getvalue()[size + 4:] == WEB_REQUEST_MARK + b'{"kind": "logout"}'
