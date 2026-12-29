"""extra import"""
import unittest

"""core imports"""
from tests.commons.testWidgets import *

class Test_widgetServer_f(WidgetTests, unittest.TestCase):
    """
        functional testing class of the WidgetServer

            test scenarios:
                1. The home page is closed, then opened again: the application gives its widget again
                2. The application changes its widget: the home page follows, elements added and removed included
    """

    def test_scenario_home_opened_again(self):
        self.create_server()

        for text in ["one", "two"]:
            self.label.displayText = text
            client = self.create_client()
            assert self.wait_until(lambda: self.get_texts(client) == [text]) == True
            assert client.stop() == True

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
