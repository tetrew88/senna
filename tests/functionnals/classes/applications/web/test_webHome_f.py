"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webHome_f(WebTests, unittest.TestCase):
    """
        functional testing class of the home page in a browser: WebServer, WebWindow and GraphicInterfaceApplication

            test scenarios:
                1. A visitor opens the home page, opens an application, uses it, and comes back to the home page
                2. An application without window: the visitor stays on the home page
                3. Two visitors have each one their home page
    """

    # first icon of the page of the applications
    ICON = (190, 120)

    def open_first_application(self, visitor):
        """
            method used for touch the icon until the application is opened: the home page needs a short time for find the applications
        """
        title = None
        endTime = time.monotonic() + 30

        while title is None and time.monotonic() < endTime:
            visitor.tap(*self.ICON)
            title = visitor.receive("window", 2)

        return title

    def test_scenario_application(self):
        server = self.create_home_server()
        directory = self.install_application()
        assert server.start() == True
        visitor = self.create_visitor(server)
        assert struct.unpack("<HH", visitor.enter_home()[:4]) == (1280, 760)
        assert self.open_first_application(visitor) == "weather"
        visitor.send(kind="size", width=1000, height=700, pixelRatio=1)
        assert visitor.receive("picture") is not None
        logPath = os.path.join(directory, "data", APPLICATION_LOG_FILE_NAME)

        def is_touched():
            visitor.tap(200, 100)

            return "touched" in (FileTool.read_file(logPath) or "")

        assert self.wait_until(is_touched) == True
        # one place for the visitor, with its two windows
        assert (server._windowsCount, len(server._windows)) == (1, 1)

        visitor.send(kind="back")
        assert visitor.receive("window") == ""
        # all the home page is sent again, with the last size of the screen
        assert struct.unpack("<HH", visitor.receive("picture")[:4]) == (1000, 700)
        visitor.send(kind="back")
        assert self.open_first_application(visitor) == "weather"

        # the visitor leaves during the use of the application: the two programs end
        window = next(iter(server._windows.values()))
        programs = [window["program"], window["application"]]
        visitor.close()
        assert self.wait_until(lambda: server._windowsCount == 0) == True
        assert self.wait_until(lambda: all(program.poll() is not None for program in programs)) == True

    def test_scenario_application_without_window(self):
        server = self.create_home_server()
        self.install_application("timer", "from classes.applications.application import Application\n\nclass Timer(Application):\n    pass\n")
        assert server.start() == True
        visitor = self.create_visitor(server)
        visitor.enter_home()
        assert self.open_first_application(visitor) == "timer"
        assert visitor.receive("window") == ""
        assert visitor.receive("picture") is not None
        assert server._windowsCount == 1

    def test_scenario_two_visitors(self):
        server = self.create_home_server("home")
        assert server.start() == True
        sizes = []

        for width in (400, 800):
            visitor = self.create_visitor(server)
            sizes.append(struct.unpack("<H", visitor.enter_home(width=width)[:2])[0])

        assert sizes == [400, 800]
        assert server._windowsCount == 2
