"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWidgets import *

class Test_widgetClient_u(CommonLinkTests_u, unittest.TestCase):
    """
        testing class of the WidgetClient

            heritage:
                CommonLinkTests_u

            test list (in addition to the inherited tests):
                read address
                application stopped
                link with an application
    """

    coreClass = WidgetClient

    def test_read_address(self):
        assert self.instance.read_address() == {}

        for content, address in [('{"port": 1, "key": "a"}', {"port": 1, "key": "a"}), ('{"port": "1", "key": "a"}', {}), ('{"port": 1}', {}), ("[1]", {}), ("{", {})]:
            self.write_file(self.linkPath, content)
            assert self.instance.read_address() == address, content

    def test_application_stopped(self):
        assert self.instance.get_description() == {}
        assert self.instance.send_change(["volume"], 1) == False

        # the file of an application which crashed: nobody answers, or the number of the port is not possible
        for port in [1, 70000]:
            self.write_file(self.linkPath, json.dumps({"port": port, "key": "a"}))
            assert self.instance.start() == True
            time.sleep(0.1)
            assert self.instance.is_started() == True
            assert self.instance.stop() == True
            assert self.instance.get_description() == {}

    def test_link(self):
        self.create_server()
        client = self.create_client()
        assert self.wait_until(lambda: self.get_texts(client) == ["one"]) == True
        assert client.send_change(["volume"], 90) == True
        assert self.wait_until(lambda: self.slider.sliderValue == 90) == True
        assert client.stop() == True
        assert client.get_description() == {}
