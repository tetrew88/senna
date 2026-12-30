"""extra import"""
import pickle
import unittest

"""core imports"""
from tests.commons.testHelpers.testWidgets import *

class Test_widgetLink_s(WidgetTests, unittest.TestCase):
    """
        security testing class of the WidgetLink

            test list:
                a received pickle is never executed
                a too deep message is refused
    """

    def test_pickle_is_never_executed(self):
        class Trap:
            def __reduce__(self):
                return (os.mkdir, (trapDirectory,))

        trapDirectory = os.path.join(self.directory, "trap")
        connection = mock.Mock()
        connection.recv_bytes.return_value = pickle.dumps(Trap())

        with self.assertRaises(ValueError):
            WidgetLink().receive_message(connection)

        assert os.path.exists(trapDirectory) == False

    def test_deep_message(self):
        connection = mock.Mock()
        connection.recv_bytes.return_value = b'{"a":' * 100000 + b"1" + b"}" * 100000

        with self.assertRaises(ValueError):
            WidgetLink().receive_message(connection)
