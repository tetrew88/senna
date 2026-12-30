"""extra import"""
import threading
import unittest

"""core imports"""
from tests.commons.testHelpers.testWidgets import *

class Test_widgetServer_u(CommonLinkTests_u, unittest.TestCase):
    """
        testing class of the WidgetServer

            heritage:
                CommonLinkTests_u

            test list (in addition to the inherited tests):
                set methods
                find element
                receive change
                description created only after a change
                start refused by the computer
                stop
    """

    coreClass = WidgetServer

    def test_set_methods(self):
        assert self.instance.set_widget(self.label) == False
        assert self.instance.set_widget(self.widget) == True
        assert WidgetServer().set_widget(self.widget) == False
        assert self.instance.set_change_method("print") == False
        assert self.instance.set_change_method(None) == True

    def test_find_element(self):
        self.instance.set_widget(self.widget)
        assert self.instance.find_element(["volume"]) is self.slider
        assert self.instance.find_element(["inside", "next"]) is self.button

        for path in [[], ["title"], ["unknown"], ["inside"], ["volume", "a"], ["next"]]:
            assert self.instance.find_element(path) is None, path

    def test_receive_change(self):
        received = []
        self.instance.set_widget(self.widget)
        self.button.set_change_method(received.append)
        assert self.instance.receive_change({"path": ["volume"], "value": 60}) == True
        assert self.slider.sliderValue == 60
        assert self.instance.receive_change({"path": ["inside", "next"], "value": "next"}) == True
        assert received == ["next"]

        for message in [{}, {"path": "volume", "value": 1}, {"path": ["volume"]}, {"path": ["unknown"], "value": 1}, {"path": ["volume"], "value": "1"}]:
            assert self.instance.receive_change(message) == False, message

        for name in ["elementIsVisible", "elementIsEnabled"]:
            setattr(self.slider, name, False)
            assert self.instance.receive_change({"path": ["volume"], "value": 10}) == False
            setattr(self.slider, name, True)

        assert self.slider.sliderValue == 60
        self.instance.set_change_method(lambda element, value: received.append((element, value)))
        assert self.instance.receive_change({"path": ["volume"], "value": 10}) == True
        assert received[-1] == (self.slider, 10)

    def test_serve(self):
        self.instance.set_widget(self.widget)
        stopRequest = threading.Event()
        received = []
        connection = mock.Mock()
        # each look at the messages is a turn: the second one changes nothing, the fourth one is not conform
        turns = iter([lambda: None, lambda: None, lambda: setattr(self.label, "displayText", "two"), lambda: (setattr(self.widget, "_containerColumns", "1"), setattr(self.label, "displayText", "three")), stopRequest.set])

        def poll(timeout):
            next(turns)()

            return False

        connection.poll.side_effect = poll

        with mock.patch.object(self.instance, "send_message", side_effect=lambda connection, message: received.append(message["description"])):
            self.instance.serve(connection, stopRequest)

        assert len(received) == 2
        assert received[0]["elementName"] == "music"
        assert received[0] != received[1]

    def test_start_refused(self):
        self.instance.set_widget(self.widget)

        with mock.patch.object(JsonFileTool, "write_json_file", return_value=False):
            assert self.instance.start() == True
            assert self.wait_until(lambda: self.instance.is_started() == False) == True

        assert [type(error) for error in self.receivedErrors] == [OSError]

    def test_stop(self):
        server = self.create_server()
        assert (server.is_started(), server.start()) == (True, False)
        assert server.stop() == True
        assert os.path.exists(self.linkPath) == False
        # the port is closed: nothing to wake
        server.wake()
