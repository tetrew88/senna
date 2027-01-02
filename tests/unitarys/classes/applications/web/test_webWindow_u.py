"""extra import"""
import io
import subprocess
import sys
import unittest

"""core imports"""
from tests.commons.commonClassTests_u import CommonClassTests_u
from tests.commons.testHelpers.testWebs import *

SIZE = {"kind": "size", "width": 400, "height": 600, "pixelRatio": 1.0}

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_webWindow_u(WebTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the WebWindow

            heritage:
                WebTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                set_link
                session of a visitor
                open refused
                window of a visitor
                server ended
                slow browser
                launch
                take_program_files
    """

    coreClass = WebWindow

    def setUp(self):
        WebTests.setUp(self)
        self.instance = WebWindow(id=1, readOnly=False, tags=["web"])

    def create_input(self, *messages):
        """
            method used for prepare what the visitor sends, before it leaves
        """
        inputFile = io.BytesIO()

        for message in messages:
            WebTool.send_to_program(inputFile, json.dumps(message).encode(BYTES_ENCODING))

        inputFile.seek(0)

        return inputFile

    def read_output(self, outputFile):
        """
            method used for read what the browser received

                return:
                    tuple (list of layouts, list of pictures)
        """
        outputFile.seek(0)
        contents = []
        content = WebTool.receive_from_program(outputFile)

        while content is not None:
            contents.append(content)
            content = WebTool.receive_from_program(outputFile)

        return [json.loads(content[1:])["layout"] for content in contents if content[:1] == WEB_TEXT_MARK], [content[1:] for content in contents if content[:1] == WEB_PICTURE_MARK]

    def create_opened_window(self):
        """
            method used for show the application in this program: the visitor leaves immediately, the test does its work
        """
        folder = self.create_folder("weather", WEB_CODE)
        self.application = ApplicationTool.load_application_class(folder, GraphicApplication).__init_from_directory__(folder, readOnly=False)
        self.output = io.BytesIO()
        self.instance.set_link(self.application, self.create_input(SIZE), self.output)
        GraphicElement.set_class_registry(self.application.get_class_registry())
        GraphicElement.set_graphic_theme(self.application.create_theme())
        window = self.application.create_window()
        self.application._window = window
        self.application.create_content(window)
        self.addCleanup(self.application.end_window)
        assert self.instance.open(window) == True

        return window

    def test_creation(self):
        assert (WebWindow().readOnly, WebWindow().className) == (True, "WebWindow")

        with self.assertRaises(TypeError):
            WebWindow(id="1")

    def test_set_link(self):
        assert self.instance.set_link(None, None, None) == True
        assert WebWindow().set_link(None, None, None) == False

    def test_receive_user(self):
        application = self.create_graphic_application()
        self.instance.set_link(application, self.create_input({"kind": "user", "session": "token"}, SIZE), io.BytesIO())
        assert self.instance.receive_user() == True
        assert (application._userSessionToken, self.instance.receive_message()) == ("token", SIZE)

        # without account, the first message is kept for the window
        self.instance.set_link(application, self.create_input(SIZE), io.BytesIO())
        assert self.instance.receive_user() == False
        assert self.instance._firstMessage == SIZE

    def test_open_refused(self):
        for messages in ([], [{"kind": "seen"}]):
            application = self.create_graphic_application(name=f"weather{len(messages)}")
            self.instance.set_link(application, self.create_input(*messages), io.BytesIO())
            assert self.instance.open(application.create_window()) == False
            assert application.is_stop_asked() == True

    def test_window(self):
        window = self.create_opened_window()
        assert self.wait_for(lambda: self.application.is_stop_asked()) == True
        self.instance.refresh()
        layouts, pictures = self.read_output(self.output)
        assert (layouts[0]["fixedWidth"], len(layouts[0]["fields"])) == (0, 1)
        assert layouts[0]["keptAreas"] == []
        assert struct.unpack("<HHH", pictures[0][:6]) == (400, 600, 1)
        area = struct.unpack("<HHHHI", pictures[0][6:18])
        assert area[:4] == (0, 0, 400, 600)
        assert len(pictures[0]) == 18 + area[4]

        assert self.instance.use_message({"kind": "text", "field": 0, "text": "Paris"}) == True
        assert window.get_element("city").inputValue == "Paris"
        assert self.instance.use_message({"kind": "text", "field": 1, "text": "Paris"}) == False
        assert self.instance.use_message({"kind": "touch", "gesture": TOUCH_PRESS, "point": [200, 100]}) == True
        assert self.instance.use_message({"kind": "touch", "gesture": TOUCH_RELEASE, "point": [200, 100]}) == True
        assert "touched" in self.read_log(self.application)
        assert self.instance.use_message(SIZE | {"width": 500}) == True
        assert QtTool.get_widget_size(window.get_widget())[0] == 500
        assert (self.instance.use_message({"kind": "seen"}), self.instance.use_message({"kind": "other"})) == (True, False)

    def test_exact_window(self):
        window = self.create_opened_window()
        window.isScrolledByBrowser = False
        received, arrows = [], []
        window.set_arrow_method(arrows.append)
        window.get_element("city").set_return_method(lambda element: received.append("return"))
        self.instance.refresh()
        assert self.instance.use_message({"kind": "text", "field": 0, "text": "Paris", "revision": 4}) == True
        assert self.instance.use_message({"kind": "return", "field": 0}) == True
        assert self.instance.use_message({"kind": "return", "field": 3}) == False
        assert self.instance.use_message({"kind": "arrow", "arrow": "right"}) == True
        assert (received, arrows) == (["return"], ["right"])
        # all is visible: nothing is scrolled
        assert self.instance.use_message({"kind": "wheel", "movement": 10, "point": [50, 50]}) in (True, False)
        self.instance.refresh()
        layout = self.read_output(self.output)[0][-1]
        assert (layout["isScrolled"], layout["textRevision"], len(layout["fields"])) == (False, 4, 1)

        # a field hidden by another element is not given to the browser
        with mock.patch.object(QtTool, "is_field_reachable", return_value=False):
            self.instance.send_layout()
        assert self.read_output(self.output)[0][-1]["fields"] == []

    def test_launch_interface(self):
        application = self.create_web_application_folder()
        launcher = os.path.join(self.directory, "launcher.py")
        code = f"""
import sys
sys.path.insert(0, {os.getcwd()!r})
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.applications.graphicApplication import GraphicApplication
assert sys.argv[1:] == [{application.applicationDirectory!r}]
if __name__ == "__main__":
    applicationClass = ApplicationTool.load_application_class(sys.argv[1], GraphicApplication)
    sys.exit(applicationClass.__init_from_directory__(sys.argv[1], readOnly=False).run())
"""
        argv, path = sys.argv.copy(), sys.path.copy()
        self.addCleanup(lambda: (setattr(sys, "argv", argv), setattr(sys, "path", path)))

        # the launcher opens its window as on the screen, then the visitor leaves
        for text, exitCode in [(code, APPLICATION_SUCCESS_CODE), ("raise ValueError('bad')", APPLICATION_FAILURE_CODE), ("import sys; sys.exit(0)", APPLICATION_FAILURE_CODE)]:
            self.write_file(launcher, text)
            output = io.BytesIO()
            with mock.patch.object(WebWindow, "take_program_files", return_value=(self.create_input(SIZE), output)):
                assert WebWindow.launch_interface(application.applicationDirectory, launcher) == exitCode
            assert GraphicApplication.visitorWindow is None

        assert "can not be shown in the browser" in self.read_log(application)
        # the running file is the one of the application of the screen
        assert ApplicationTool.read_process_record(application.applicationDirectory, APPLICATION_RUNNING_FILE_NAME) == {}

    def test_server_ended(self):
        self.create_opened_window()
        self.application._stopRequest.clear()
        self.output.close()
        self.instance.refresh()
        assert self.application.is_stop_asked() == True

    def test_slow_browser(self):
        window = self.create_opened_window()
        self.instance.refresh()
        self.instance._waitingPictures = MAX_WEB_WAITING_PICTURES
        count = len(self.read_output(self.output)[1])
        window.get_element("light").inputText = "Other"
        self.wait_for(lambda: False, 0.2)
        assert len(self.read_output(self.output)[1]) == count
        # the browser answers: the last picture is sent
        self.instance.use_message({"kind": "seen"})
        assert self.wait_for(lambda: len(self.read_output(self.output)[1]) == count + 1) == True

    def test_launch(self):
        application = self.create_web_application_folder()
        directory, checksum = application.applicationDirectory, application.applicationChecksum

        for badChecksum in ("", "bad"):
            assert WebWindow.launch(directory, badChecksum) == APPLICATION_REFUSED_CODE

        assert "not the authorized ones" in self.read_log(application)

        # the visitor leaves immediately: the application stops normally
        output = io.BytesIO()
        with mock.patch.object(WebWindow, "take_program_files", return_value=(self.create_input(SIZE), output)):
            assert WebWindow.launch(directory, checksum) == APPLICATION_SUCCESS_CODE

        for name, code in [("music", "a = 1"), ("timer", WEB_CODE + "\n    def __init__(self, **values):\n        raise ValueError('bad')\n")]:
            application = self.create_web_application_folder(name, code)
            with mock.patch.object(WebWindow, "take_program_files", return_value=(self.create_input(SIZE), output)):
                assert WebWindow.launch(application.applicationDirectory, application.applicationChecksum) == APPLICATION_FAILURE_CODE
            assert "ERROR" in self.read_log(application)

    def test_take_program_files(self):
        # in another program: the input and the output of the tests are not touched
        code = "from classes.applications.web.webWindow import WebWindow\nfiles = WebWindow.take_program_files()\nprint('lost', flush=True)\nfiles[1].write(files[0].read())\nfiles[1].flush()"
        result = subprocess.run([sys.executable, "-c", code], input=b"kept", capture_output=True, cwd=os.path.dirname(EXAMPLES_DIRECTORY))
        assert result.stdout == b"kept", result.stderr
