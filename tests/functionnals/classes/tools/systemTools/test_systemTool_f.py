"""extra import"""
import unittest

"""core imports"""
from classes.tools.systemTools.systemTool import *
from classes.tools.systemTools.systemTool import psutil
from tests.commons.commonSystemToolTests_f import *

class Test_systemTool_f(CommonSystemToolTests_f, unittest.TestCase):
    """
        functional testing class of the SystemTool

            heritage:
                CommonSystemToolTests_f

            test scenarios:
                serialization_pipeline
                real_computer
                boot_is_before_now
    """

    coreClass = SystemTool

    def test_scenario_real_computer(self):
        assert isinstance(SystemTool.get_system_name(), str)
        assert SystemTool.get_system_machine() != ""
        assert SystemTool.get_system_process_count() == -1 or SystemTool.get_system_process_count() > 0
        assert isinstance(SystemTool.get_system_battery(), dict)

        ip = SystemTool.get_system_ip()
        assert ip == "" or len(ip.split(".")) == 4

        macAddress = SystemTool.get_system_mac_address()
        assert macAddress == "" or SystemTool.normalize_mac_address(macAddress) == macAddress

        for networkInterface in SystemTool.get_system_network_interfaces():
            assert list(networkInterface.keys()) == ["name", "ip", "macAddress", "isActive"]

    def test_scenario_boot_is_before_now(self):
        bootDatetime = SystemTool.get_system_boot_datetime()

        if bootDatetime is not None:
            assert bootDatetime <= SystemTool.get_system_datetime()
            assert SystemTool.get_system_uptime() >= 0
            # same value at each time
            assert SystemTool.get_system_boot_datetime() == bootDatetime
