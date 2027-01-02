"""extra import"""
import socket
import unittest
from multiprocessing.connection import Client

"""core imports"""
from tests.commons.testHelpers.testWidgets import *

class Test_widgetServer_s(WidgetTests, unittest.TestCase):
    """
        security testing class of the WidgetServer

            test list:
                the link stays in the computer
                a program without the key is refused, and the home page can still enter
                bad messages
                a program which never answers does not block the stop
                key and permissions of the file
                bad actions and bad states of the window
                elements locked by the application
    """

    def read_link(self):
        with open(self.linkPath, encoding="utf-8") as linkFile:
            return json.load(linkFile)

    def test_local_address(self):
        server = self.create_server()
        assert server._address[0] == "127.0.0.1"

    def test_bad_key(self):
        self.create_server()

        with self.assertRaises((AuthenticationError, OSError, EOFError)):
            Client((WIDGET_ADDRESS, self.read_link()["port"]), authkey=b"bad")

        client = self.create_client()
        assert self.wait_until(lambda: self.get_texts(client) == ["one"]) == True

    def test_bad_messages(self):
        self.create_server()

        for content in [b"bad", b"[1]", b'{"path": [1, {}], "value": 1}', b'{"path": [[]], "value": 1}']:
            link = self.read_link()

            with Client((WIDGET_ADDRESS, link["port"]), authkey=link["key"].encode(BYTES_ENCODING)) as connection:
                connection.send_bytes(content)
                time.sleep(0.2)

        client = self.create_client()
        assert self.wait_until(lambda: self.get_texts(client) == ["one"]) == True

    def test_silent_program(self):
        server = self.create_server()

        # the port of an ended server can be taken by another program, which accepts nobody
        with socket.create_server((WIDGET_ADDRESS, 0)) as silentProgram:
            realAddress = server._address
            server._address = silentProgram.getsockname()
            start = time.monotonic()
            assert server.wake() is None
            assert time.monotonic() - start < 2
            server._address = realAddress

        assert server.stop() == True

    def test_file(self):
        keys = []

        for number in range(2):
            server = self.create_server()
            keys.append(self.read_link()["key"])

            # windows does not use these permissions: the folder of the user is protected
            if os.name != "nt":
                assert os.stat(self.linkPath).st_mode & 0o777 == 0o600

            server.stop()

        assert len(set(keys)) == 2
        assert all(len(key) == 2 * WIDGET_KEY_SIZE for key in keys)
        assert keys[1] not in str(server) + server.to_json()

    def test_locked_element(self):
        locked = GraphicElement.get_element_class("Slider")(elementName="locked", sliderValue=5)
        self.widget.add_element(locked)
        server = WidgetServer(applicationDirectory=self.applicationDirectory, readOnly=False)
        server.set_widget(self.widget)
        assert server.receive_change({"path": ["locked"], "value": 50}) == False
        assert locked.sliderValue == 5

    def test_bad_window(self):
        actions = []
        server = self.create_server()
        # the application shares nothing
        assert server.receive_window_action("show") == False
        assert server.set_window_method("show") == False
        assert server.set_window_method(actions.append) == True

        for action in [None, 1, "", "delete", ["show"], {"show": 1}]:
            assert server.receive_window_action(action) == False

        for state in [None, {}, {"title": 1, "isVisible": True, "picture": ""}, {"title": "a", "isVisible": 1, "picture": ""}, {"title": "a", "isVisible": True, "picture": b"a"}]:
            assert server.set_window_state(state) == False

        assert (actions, server._windowState) == ([], {})
        # an error of the application does not stop the link
        assert server.set_window_method(lambda action: 1 / 0) == True
        assert server.receive_window_action("show") == False
