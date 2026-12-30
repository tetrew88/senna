"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonToolTests_s import *
from tests.commons.testHelpers.testDevices import *

class Test_homeAutomationDeviceTool_s(DevicesTests, CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTool

            heritage:
                DevicesTests
                CommonToolTests_s

            test list:
                old order never in a record
                class which is not a device refused
    """

    coreClass = HomeAutomationDeviceTool

    def setUp(self):
        DevicesTests.setUp(self)
        self.lockedTool = HomeAutomationDeviceTool()

    def test_security_old_order_never_in_a_record(self):
        relay = self.create_relay()
        assert relay.request_value("open", True) == True
        assert relay.request_value("code", RELAY_CODE) == True
        record = HomeAutomationDeviceTool.get_device_record(relay)
        assert RELAY_CODE not in str(record)
        assert HomeAutomationDeviceTool.build_device(record).get_waiting_values() == []

    def test_security_class_which_is_not_a_device(self):
        # a damaged or modified record can not create another class of the program
        record = HomeAutomationDeviceTool.get_device_record(self.create_relay())

        for name in ["Tool", "HomeAutomationDeviceTool", "MainClass", "Process", "../device", "__class__"]:
            assert HomeAutomationDeviceTool.build_device({**record, "deviceClassesNames": [name]}) is None
