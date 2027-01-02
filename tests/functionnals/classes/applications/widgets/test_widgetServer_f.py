"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWidgets import *

class Test_widgetServer_f(WidgetTests, unittest.TestCase):
    """
        functional testing class of the WidgetServer

            test scenarios:
                1. The home page is closed, then opened again: the application gives its widget again
                2. Two home pages show the widget at the same time
                3. The application changes its widget: the home page follows, elements added and removed included
                4. An application without widget shares its window: the home page sees it, and asks to show it or to close it
    """

    def test_scenario_home_opened_again(self):
        self.create_server()

        for text in ["one", "two"]:
            self.label.displayText = text
            client = self.create_client()
            assert self.wait_until(lambda: self.get_texts(client) == [text]) == True
            assert client.stop() == True

    def test_scenario_several_homes(self):
        server = self.create_server()
        clients = [self.create_client() for number in range(2)]

        for text in ["one", "two"]:
            self.label.displayText = text

            for client in clients:
                assert self.wait_until(lambda: self.get_texts(client) == [text]) == True

        # too many home pages: the next one waits its turn
        with mock.patch("classes.applications.widgets.widgetServer.MAX_WIDGET_HOMES", 2):
            other = self.create_client()
            assert self.wait_until(lambda: self.get_texts(other) == ["two"], 1) == False
            assert clients[0].stop() == True
            assert self.wait_until(lambda: self.get_texts(other) == ["two"]) == True

    def test_scenario_changes(self):
        self.create_server()
        client = self.create_client()
        assert self.wait_until(lambda: self.get_texts(client) == ["one"]) == True
        self.label.displayText = "two"
        assert self.wait_until(lambda: self.get_texts(client) == ["two"]) == True
        self.widget.remove_element("title")
        assert self.wait_until(lambda: self.get_texts(client) == []) == True
        self.widget.add_element(self.label)
        assert self.wait_until(lambda: self.get_texts(client) == ["two"]) == True

    def test_scenario_window(self):
        actions = []
        server = WidgetServer(applicationDirectory=self.applicationDirectory, readOnly=False)
        assert server.set_window_method(actions.append) == True
        assert server.start() == True
        self.addCleanup(server.stop)
        client = self.create_client()
        state = {"title": "Timer", "isVisible": True, "picture": ""}
        assert server.set_window_state(state) == True
        assert self.wait_until(lambda: client.get_window_state() == state) == True
        # no widget
        assert (client.get_description(), client.send_change(["volume"], 5)) == ({}, False)

        for action in WINDOW_ACTIONS:
            assert client.send_window_action(action) == True

        assert self.wait_until(lambda: actions == WINDOW_ACTIONS) == True
        assert server.set_window_state(state | {"isVisible": False}) == True
        assert self.wait_until(lambda: client.get_window_state()["isVisible"] == False) == True
        assert server.stop() == True
        assert self.wait_until(lambda: client.get_window_state() == {}) == True
        assert client.send_window_action("show") == False
