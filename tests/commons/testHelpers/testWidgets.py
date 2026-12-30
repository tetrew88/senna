"""
    tools shared by the tests of the link between an application and the home page
"""

"""extra import"""
import time
from unittest import mock

"""core imports"""
from tests.commons.commonClassTests_u import CommonClassTests_u
from tests.commons.testHelpers.testGraphicApplications import *
from classes.applications.widgets.widgetClient import *
from classes.applications.widgets.widgetServer import *

class WidgetTests(GraphicApplicationTests):
    """
        mother of the tests of the widgets: a widget with a slider, a button in another container, and a label
    """
    coreClass = None

    def setUp(self):
        GraphicApplicationTests.setUp(self)
        self.applicationDirectory = self.create_folder("music", GRAPHIC_CODE)
        os.mkdir(os.path.join(self.applicationDirectory, "data"))
        self.linkPath = os.path.join(self.applicationDirectory, "data", APPLICATION_WIDGET_FILE_NAME)
        self.widget = GraphicElement.get_element_class("GraphicContainer")(elementName="music", containerColumns=1, readOnly=False)
        self.inside = GraphicElement.get_element_class("GraphicContainer")(elementName="inside", containerColumns=1, readOnly=False)
        self.button = GraphicElement.get_element_class("Button")(elementName="next", inputText="Next", readOnly=False)
        self.slider = GraphicElement.get_element_class("Slider")(elementName="volume", sliderValue=20, readOnly=False)
        self.label = GraphicElement.get_element_class("Label")(elementName="title", displayText="one", readOnly=False)
        self.inside.add_element(self.button)

        for element in [self.inside, self.slider, self.label]:
            assert self.widget.add_element(element) == True

        if self.coreClass is not None:
            self.instance = self.coreClass(applicationDirectory=self.applicationDirectory, readOnly=False)

    def create_server(self):
        """
            method used for start the end of the application, stopped at the end of the test
        """
        server = WidgetServer(applicationDirectory=self.applicationDirectory, readOnly=False)
        assert server.set_widget(self.widget) == True
        assert server.start() == True
        self.addCleanup(server.stop)
        assert self.wait_until(lambda: os.path.exists(self.linkPath)) == True

        return server

    def create_client(self):
        """
            method used for start the end of the home page, stopped at the end of the test
        """
        client = WidgetClient(applicationDirectory=self.applicationDirectory, readOnly=False)
        assert client.start() == True
        self.addCleanup(client.stop)

        return client

    def get_texts(self, client):
        """
            method used for get the text of the label received by the home page

                return:
                    list ([] if nothing is received)
        """
        return [element["displayText"] for element in client.get_description().get("containerElements", []) if element["elementName"] == "title"]

class CommonLinkTests_u(WidgetTests, CommonClassTests_u):
    """
        unitary tests shared by the two ends of the link

            test list (in addition to the tests of CommonClassTests_u):
                class conformity
                attribute applicationDirectory
                start and stop
    """
    def test_class_conformity(self):
        assert (self.instance.isConform, self.instance.className) == (True, self.coreClass.__name__)
        assert self.coreClass().readOnly == True

    def test_applicationDirectory(self):
        with self.assertRaises(TypeError):
            self.coreClass(applicationDirectory=1)
        with self.assertRaises(TypeError):
            self.instance.applicationDirectory = 1
        with self.assertRaises(PermissionError):
            self.coreClass().applicationDirectory = "a"

        assert self.instance.update({"applicationDirectory": "a"}) == True
        assert self.instance.applicationDirectory == "a"
        assert self.instance.update({"id": 5}) == True
        assert self.instance.update({"unknown": 5}) == False
        assert "applicationDirectory: a" in str(self.instance)

        other = self.coreClass(applicationDirectory="b")
        # a class which takes a locked description becomes locked
        data = other.to_dict() | {"readOnly": False}
        assert self.instance.from_dict(data) == True
        assert self.instance.applicationDirectory == "b"
        assert self.instance.from_dict(data | {"applicationDirectory": 1}) == False
        assert self.instance.applicationDirectory == "b"
        assert self.instance.from_dict({name: value for name, value in data.items() if name != "id"}) == False
        assert (other.update({"applicationDirectory": "c"}), other.from_dict(self.instance.to_dict())) == (False, False)

        self.instance._applicationDirectory = 1
        assert self.instance.check_applicationDirectory_conformity() == False
        assert (self.instance.to_dict(), str(self.instance)) == ({}, NOT_CONFORM_TEXT)
        self.instance._id = "1"
        assert self.instance.check_attributes_conformity() == False

    def test_start_and_stop(self):
        assert self.coreClass().start() == False
        assert (self.instance.is_started(), self.instance.stop()) == (False, False)
