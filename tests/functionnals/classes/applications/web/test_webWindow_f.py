"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

LONG_CODE = """
from classes.applications.graphicApplication import GraphicApplication

class TestedApplication(GraphicApplication):
    def create_window(self):
        return self.get_element_class("PagedWindow")(elementName="window", windowIsFullScreen=True, windowPages=[{"name": "one", "icon": "1", "elements": []}, {"name": "two", "icon": "2", "elements": []}], windowPage="one", readOnly=False)

    def create_content(self, window):
        for number in range(20):
            window.add_page_element("one", self.get_element_class("Button")(elementName=f"button{number}", inputText="a", elementRows=2, readOnly=False))

    def create_widget(self):
        self.write_log("widget created")
        return self.get_element_class("GraphicContainer")(elementName="widget", readOnly=False)
"""

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webWindow_f(WebTests, unittest.TestCase):
    """
        functional testing class of the WebWindow

            test scenarios:
                1. A long page is given entirely to the browser, then the visitor changes the page with the bar
                2. The visitor turns its phone
                3. The application started on the computer is not disturbed by a visitor
    """

    def open_long_application(self):
        self.application = self.create_web_application_folder("weather", LONG_CODE)
        visitor = self.create_visitor(self.create_server())
        visitor.enter()
        visitor.open_application(width=400, height=600)

        return visitor

    def get_picture_size(self, visitor):
        return struct.unpack("<HH", visitor.receive("picture")[:4])

    def test_scenario_pages(self):
        visitor = self.open_long_application()
        layout = visitor.receive("layout")
        assert layout["page"] == "one"
        assert layout["fixedWidth"] > 20
        width, height = self.get_picture_size(visitor)
        assert width == 400
        assert height > 1000

        # second page: under the button which hides the bar, and the one of the first page
        for gesture in (TOUCH_PRESS, TOUCH_RELEASE):
            visitor.send(kind="touch", gesture=gesture, x=layout["fixedWidth"] / 2, y=150)

        assert visitor.receive("layout")["page"] == "two"
        assert self.get_picture_size(visitor) == (400, 600)

    def test_scenario_turned_phone(self):
        visitor = self.open_long_application()
        self.get_picture_size(visitor)
        visitor.send(kind="size", width=600, height=400)
        width = 400

        # a picture of the old size can still be on its way
        while width == 400:
            width = self.get_picture_size(visitor)[0]

        assert width == 600

    def test_scenario_application_of_the_computer(self):
        visitor = self.open_long_application()
        assert visitor.receive("picture") is not None
        assert "widget created" in self.read_log(self.application)
        # the visitor does not start the application of the computer, nor give a second widget
        self.application.refresh()
        assert self.application.applicationState == APPLICATION_STOPPED
        assert os.path.exists(self.application.get_data_path(APPLICATION_WIDGET_FILE_NAME)) == False
