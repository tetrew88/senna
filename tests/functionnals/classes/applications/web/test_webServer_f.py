"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webServer_f(WebTests, unittest.TestCase):
    """
        functional testing class of the WebServer

            test scenarios:
                1. A visitor gives its password, opens an application, touches a button, writes a text, then leaves
                2. A visitor comes back with its session
                3. Two visitors have each one their window
                4. An application without window, and an application which stops by itself
    """

    def test_scenario_visit(self):
        application = self.create_web_application_folder()
        server = self.create_server()
        visitor = self.create_visitor(server)
        assert visitor.enter() == {"weather": "weather"}
        visitor.open_application()
        layout = visitor.receive("layout")
        assert len(layout["fields"]) == 1
        picture = visitor.receive("picture")
        assert struct.unpack("<HHH", picture[:6]) == (400, 600, 1)

        for gesture in (TOUCH_PRESS, TOUCH_RELEASE):
            visitor.send(kind="touch", gesture=gesture, x=200, y=100)

        assert self.wait_until(lambda: "touched" in self.read_log(application)) == True
        visitor.send(kind="text", field=0, text="Paris")
        assert self.wait_until(lambda: "written Paris" in self.read_log(application)) == True
        assert server._windowsCount == 1
        visitor.close()
        assert self.wait_until(lambda: server._windowsCount == 0) == True

    def test_scenario_session(self):
        self.create_web_application_folder()
        server = self.create_server()
        visitor = self.create_visitor(server)
        visitor.enter()
        visitor.close()

        other = self.create_visitor(server)
        other.send(session=visitor.session)
        assert other.receive("applications") == [{"name": "weather", "title": "weather"}]

    def test_scenario_two_visitors(self):
        self.create_web_application_folder()
        server = self.create_server()
        sizes = []

        for width in (400, 800):
            visitor = self.create_visitor(server)
            visitor.enter()
            visitor.open_application(width=width)
            sizes.append(struct.unpack("<H", visitor.receive("picture")[:2])[0])

        assert sizes == [400, 800]
        assert server._windowsCount == 2

    def test_scenario_application_without_window(self):
        self.create_web_application_folder("music", FAILING_WINDOW_CODE)
        self.create_web_application_folder("timer", "from classes.applications.application import Application\n\nclass Timer(Application):\n    pass\n")
        server = self.create_server()

        for name in ("music", "timer"):
            visitor = self.create_visitor(server)
            visitor.enter()
            visitor.open_application(name)
            assert visitor.receive("reason") == "windowFailed"
