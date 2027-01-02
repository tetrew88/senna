"""extra import"""
import importlib.util
import io
import subprocess
import sys
import unittest

"""core imports"""
from tests.commons.commonClassTests_u import CommonClassTests_u
from tests.commons.testHelpers.testWebs import *

class Test_webTool_u(ApplicationTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the WebTool

            heritage:
                ApplicationTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                password methods
                is_house_address
                get_house_address
                get_window_command
                write_private_file
                certificate methods
                read_message
                read_visitor_size
                read_window_message
                get_home_command
                window environment
                messages between programs
                create_server
                create_page_answer
                websockets not installed
    """

    coreClass = WebTool

    def setUp(self):
        ApplicationTests.setUp(self)
        self.instance = WebTool(id=1, toolId=10, toolConfig={"timeout": 5}, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, Tool)
        assert (self.instance.classType, self.instance.className, self.instance.toolType, self.instance.toolName) == ("WebTool", "WebTool", "webTool", "WebTool")
        assert self.instance.isConform == True

    def test_creation(self):
        tool = WebTool()
        assert tool.readOnly == True
        assert (tool.toolVersion, tool.description) == ("1.0.0", "instance of web tool")

        with self.assertRaises(TypeError):
            WebTool(toolName=1)

    def test_password_methods(self):
        password = WebTool.create_password()
        assert len(password) == 19
        assert password != WebTool.create_password()
        record = WebTool.create_password_record(password)
        assert sorted(record) == ["fingerprint", "salt"]
        assert WebTool.check_password(password, record) == True
        assert WebTool.check_password(password + "a", record) == False
        assert WebTool.create_password_record("short") == {}

        for badRecord in (None, {}, {"salt": 1, "fingerprint": "a"}, {"salt": "", "fingerprint": ""}, record | {"salt": "xy"}, record | {"fingerprint": "xy"}):
            assert WebTool.check_password(password, badRecord) == False, badRecord

        for value, isConform in [("a" * 10, True), ("a" * 9, False), ("a" * 201, False), (None, False)]:
            assert WebTool.check_password_conformity(value) == isConform

    def test_is_house_address(self):
        for address in ("192.168.1.20", "10.0.0.1", "127.0.0.1", "::1", "::ffff:192.168.1.20", "fe80::1%eth0"):
            assert WebTool.is_house_address(address) == True, address
        for address in ("8.8.8.8", "::ffff:8.8.8.8", "2606:4700::1111", "house", "", None):
            assert WebTool.is_house_address(address) == False, address

    def test_get_house_address(self):
        assert ipaddress.ip_address(WebTool.get_house_address()) is not None

        with mock.patch("socket.socket", side_effect=OSError("no network")):
            assert WebTool.get_house_address() == WEB_LOCAL_ADDRESS

    def test_get_window_command(self):
        application = self.create_application(isAuthorized=False)
        assert WebTool.get_window_command(application.applicationDirectory) == []
        application.authorize()
        command = WebTool.get_window_command(application.applicationDirectory)
        assert command[2:] == [application.applicationDirectory, application.applicationChecksum]
        assert os.path.basename(command[1]) == WEB_WINDOW_LAUNCHER_FILE_NAME
        assert os.path.exists(command[1]) == True
        assert WebTool.get_window_command(self.directory) == []

    def test_check_color_conformity(self):
        assert WebTool.check_color_conformity("#1b2A4d") == True
        for color in ("#1b2a4", "red", "#1b2a4d;}", None, 1, "#1b2a4d\n"):
            assert WebTool.check_color_conformity(color) == False

    def test_get_interface_command(self):
        launcherPath = os.path.join(self.directory, "interface.py")
        # the launcher does not exist
        assert WebTool.get_home_command(self.directory, launcherPath) == []
        open(launcherPath, "w").close()
        assert WebTool.get_home_command(self.directory, launcherPath)[2:] == [self.directory, WEB_INTERFACE_MARK, launcherPath]

    def test_get_home_command(self):
        assert WebTool.get_home_command(self.directory)[2:] == [self.directory, WEB_HOME_MARK]
        assert WebTool.get_home_command(os.path.join(self.directory, "unknown")) == WebTool.get_home_command("") == []

    def test_window_environment(self):
        # started from a screen, then from linux without screen
        for screen, platform, expected in [({"DISPLAY": ":0"}, "linux", None), ({}, "linux", "offscreen"), ({}, "win32", None)]:
            with mock.patch.dict(os.environ, screen), mock.patch("sys.platform", platform):
                for name in {"QT_QPA_PLATFORM", "QT_SCALE_FACTOR", "DISPLAY", "WAYLAND_DISPLAY"} - set(screen):
                    os.environ.pop(name, None)

                environment = WebTool.get_window_environment(2.0)
                assert (environment["QT_QPA_PLATFORM"], environment["QT_SCALE_FACTOR"]) == ("offscreen", "2.0")
                os.environ.update(environment)
                assert (WebTool.restore_environment(), WebTool.restore_environment()) == (True, False)
                assert (os.environ.get("QT_QPA_PLATFORM"), os.environ.get("QT_SCALE_FACTOR"), WEB_ENVIRONMENT_VARIABLE in os.environ) == (expected, None, False)

    def test_get_window_environment_fonts(self):
        # windows only, and never in place of the choice of the user
        for platform, first, expected in [("win32", {"WINDIR": "windows"}, os.path.join("windows", "Fonts")), ("win32", {"QT_QPA_FONTDIR": "mine"}, "mine"), ("linux", {}, None)]:
            with mock.patch.dict(os.environ, first), mock.patch("classes.tools.webTools.webTool.sys.platform", platform):
                if "QT_QPA_FONTDIR" not in first:
                    os.environ.pop("QT_QPA_FONTDIR", None)

                environment = WebTool.get_window_environment(1.0)
                assert environment.get("QT_QPA_FONTDIR") == expected

                # Qt needs it after the opening of the window
                os.environ.update(environment)
                assert WebTool.restore_environment() == True
                assert os.environ.get("QT_QPA_FONTDIR") == expected

    def test_fonts_after_restore_environment(self):
        # same order as in WebWindow.open: Qt starts, the environment is restored, then the first text is drawn
        code = "from classes.tools.webTools.webTool import WebTool; from classes.tools.qtTools.qtTool import *; QtTool.create_application('senna'); assert WebTool.restore_environment(); print(len(QFontDatabase.families()))"

        with mock.patch.dict(os.environ):
            # chosen by the tests of the graphic classes: a real server does not have it
            os.environ.pop("QT_QPA_FONTDIR", None)
            environment = WebTool.get_window_environment(1.0)

        result = subprocess.run([sys.executable, "-c", code], cwd=os.getcwd(), env=environment, capture_output=True, text=True, timeout=60)
        assert result.returncode == 0, result.stderr
        assert int(result.stdout) > 0

    def test_write_private_file(self):
        path = os.path.join(self.directory, "private")

        for content in (b"one", b"two"):
            assert WebTool.write_private_file(path, content) == True
            with open(path, "rb") as privateFile:
                assert privateFile.read() == content

        assert WebTool.write_private_file(path, "text") == False
        assert WebTool.write_private_file(os.path.join(self.directory, "unknown", "file"), b"a") == False

    def test_certificate_methods(self):
        path = os.path.join(self.directory, "certificate.pem")
        assert WebTool.is_certificate_usable(path, "192.168.1.20") == False
        assert WebTool.create_certificate(path, "192.168.1.20") == True

        for address, isUsable in [("192.168.1.20", True), (WEB_LOCAL_ADDRESS, True), ("192.168.1.21", False)]:
            assert WebTool.is_certificate_usable(path, address) == isUsable

        # it ends soon
        with mock.patch("classes.tools.webTools.webTool.WEB_CERTIFICATE_MINIMUM_DURATION", WEB_CERTIFICATE_DURATION + 1):
            assert WebTool.is_certificate_usable(path, "192.168.1.20") == False

        assert WebTool.create_certificate(path, "house") == False

    def test_read_message(self):
        assert WebTool.read_message('{"kind": "seen"}') == {"kind": "seen"}

        for text in ("bad", "[1]", "1", b"{}", None, "[" * 9000, '{"a": "' + "a" * MAX_WEB_MESSAGE_SIZE + '"}'):
            assert WebTool.read_message(text) == {}

    def test_read_visitor_size(self):
        assert WebTool.read_visitor_size({"width": 390.4, "height": 780, "pixelRatio": 3}) == {"width": 390, "height": 780, "pixelRatio": 2.0}
        assert WebTool.read_visitor_size({}) == {"width": 240, "height": 240, "pixelRatio": 1.0}
        assert WebTool.read_visitor_size({"width": float("inf"), "height": float("nan"), "pixelRatio": True}) == {"width": 2560, "height": 240, "pixelRatio": 1.0}

    def test_read_window_message(self):
        for message in ({"kind": "seen"}, {"kind": "size", "width": 400, "height": 500, "pixelRatio": 1.0}, {"kind": "text", "field": 0, "text": "a", "revision": 3}, {"kind": "return", "field": 2}, {"kind": "arrow", "arrow": "left"}):
            assert WebTool.read_window_message(message | {"other": 1}) == message

        for gesture in (TOUCH_PRESS, TOUCH_DRAG, TOUCH_RELEASE, TOUCH_CANCEL):
            assert WebTool.read_window_message({"kind": "touch", "gesture": gesture, "x": 1, "y": 2.5}) == {"kind": "touch", "gesture": gesture, "point": [1, 2.5]}

        assert WebTool.read_window_message({"kind": "wheel", "x": 1, "y": 2, "movement": -10 ** 9}) == {"kind": "wheel", "movement": -WEB_MAXIMUM_WHEEL_MOVEMENT, "point": [1, 2]}
        assert WebTool.read_window_message({"kind": "text", "field": 0, "text": "a", "revision": "1"})["revision"] == 0

        for message in ({"kind": "wheel", "x": 1, "y": 2}, {"kind": "wheel", "movement": 5}, {"kind": "return"}, {"kind": "return", "field": -1}, {"kind": "arrow", "arrow": "other"}, {"kind": "arrow", "arrow": []}, {}, {"kind": "other"}, {"kind": []}, {"kind": "touch", "gesture": "tap", "x": 1, "y": 1}, {"kind": "touch", "gesture": [], "x": 1, "y": 1}, {"kind": "touch", "gesture": TOUCH_PRESS, "x": 1},
                        {"kind": "text", "field": -1, "text": "a"}, {"kind": "text", "field": "0", "text": "a"}, {"kind": "text", "field": 0, "text": 1}):
            assert WebTool.read_window_message(message) == {}, message

    def test_messages_between_programs(self):
        link = io.BytesIO()
        assert WebTool.send_to_program(link, b"one") == True
        assert WebTool.send_to_program(link, b"") == True
        link.seek(0)
        assert [WebTool.receive_from_program(link) for number in range(3)] == [b"one", b"", None]

        # message cut, message too big
        for content in (struct.pack(">I", 5) + b"one", struct.pack(">I", MAX_WEB_WINDOW_MESSAGE_SIZE + 1) + b"one"):
            assert WebTool.receive_from_program(io.BytesIO(content)) is None

        link.close()
        assert WebTool.send_to_program(link, b"one") == False
        assert WebTool.receive_from_program(link) is None

    @unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
    def test_create_server(self):
        assert WebTool.is_web_installed() == True

        server = WebTool.create_server(print, print, WEB_LOCAL_ADDRESS, 0)
        self.addCleanup(server.socket.close)
        # the port is already used
        assert WebTool.create_server(print, print, WEB_LOCAL_ADDRESS, server.socket.getsockname()[1]) is None
        assert WebTool.create_server(None, print, WEB_LOCAL_ADDRESS, 0) is None
        assert WebTool.create_server(print, print, WEB_LOCAL_ADDRESS, -1) is None
        assert WebTool.create_server(print, print, WEB_LOCAL_ADDRESS, 0, os.path.join(self.directory, "unknown")) is None

    @unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
    def test_create_page_answer(self):
        answer = WebTool.create_page_answer(b"page")
        assert (answer.status_code, answer.body, answer.headers["Content-Length"]) == (200, b"page", "4")
        assert "frame-ancestors 'none'" in answer.headers["Content-Security-Policy"]

    def test_websockets_not_installed(self):
        # the file is loaded a second time, under another name: python can not find websockets
        specification = importlib.util.spec_from_file_location("webToolWithoutWeb", sys.modules[WebTool.__module__].__file__)
        module = importlib.util.module_from_spec(specification)

        with mock.patch.dict(sys.modules, {name: None for name in ("websockets.datastructures", "websockets.http11", "websockets.sync.server")}):
            specification.loader.exec_module(module)

        tool = module.WebTool
        assert tool().isConform == True
        assert tool.is_web_installed() == False
        assert tool.create_server(print, print, WEB_LOCAL_ADDRESS, 0) is None
        assert tool.create_page_answer(b"page") is None
