"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWidgets import *

class Test_widgetClient_s(WidgetTests, unittest.TestCase):
    """
        security testing class of the WidgetClient

            test list:
                a program which does not know the key is refused
                a too big or bad description is refused
    """

    def test_false_application(self):
        # another program took the port of an ended application
        listener = Listener((WIDGET_ADDRESS, 0), authkey=b"other")
        self.addCleanup(listener.close)
        self.write_file(self.linkPath, json.dumps({"port": listener.address[1], "key": "a"}))
        client = self.create_client()

        with self.assertRaises((AuthenticationError, OSError, EOFError)):
            listener.accept()

        assert client.get_description() == {}
        assert client.is_started() == True

    def test_bad_descriptions(self):
        listener = Listener((WIDGET_ADDRESS, 0), authkey=b"key")
        self.addCleanup(listener.close)
        self.write_file(self.linkPath, json.dumps({"port": listener.address[1], "key": "key"}))
        client = self.create_client()

        for content in [b"bad", b'{"description": 1}', b"1" * (MAX_WIDGET_MESSAGE_SIZE + 1)]:
            with listener.accept() as connection:
                try:
                    connection.send_bytes(content)
                except OSError:
                    # a too big message: the client leaves before its end
                    pass

                time.sleep(0.1)
                assert client.get_description() == {}

        # the client is still there for a good one
        with listener.accept() as connection:
            connection.send_bytes(b'{"description": {"elementName": "a"}}')
            assert self.wait_until(lambda: client.get_description() == {"elementName": "a"}) == True
