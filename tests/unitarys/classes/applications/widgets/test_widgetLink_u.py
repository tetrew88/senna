"""extra import"""
import unittest

"""core imports"""
from classes.applications.widgets.widgetLink import *
from tests.commons.testHelpers.testWidgets import *

class Test_widgetLink_u(CommonLinkTests_u, unittest.TestCase):
    """
        testing class of the WidgetLink

            heritage:
                CommonLinkTests_u

            test list (in addition to the inherited tests):
                methods written again by the daughters
                messages
    """

    coreClass = WidgetLink

    def test_methods_written_again(self):
        # the mother does nothing: its thread ends immediately
        assert self.instance.start() == True
        assert self.wait_until(lambda: self.instance.is_started() == False) == True
        assert self.instance.wake() is None

    def test_messages(self):
        connection = mock.Mock()
        self.instance.send_message(connection, {"text": "été"})
        sent = connection.send_bytes.call_args.args[0]
        connection.recv_bytes.return_value = sent
        assert self.instance.receive_message(connection) == {"text": "été"}
        connection.recv_bytes.assert_called_with(MAX_WIDGET_MESSAGE_SIZE)

        for content in [b"[1]", b"{", b"\xff"]:
            connection.recv_bytes.return_value = content
            with self.assertRaises(ValueError):
                self.instance.receive_message(connection)
