"""extra import"""
import unittest

"""core imports"""
from classes.tools.systemTools.systemTool import *
from classes.tools.systemTools.systemTool import psutil

class Test_systemTool_f(unittest.TestCase):
    """
        functional testing class of the SystemTool

            test scenarios:
                serialization_pipeline
                real_computer
                boot_is_before_now
    """

    def test_scenario_serialization_pipeline(self):
        source = SystemTool(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = SystemTool.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum

        target = SystemTool(readOnly=False)
        assert target.from_json(source.to_json()) == True
        assert target == source

        clone = source.clone(readOnly=False)
        assert clone.uuid != source.uuid
        assert clone.toolConfig == source.toolConfig
        assert "toolName: exported tool" in str(clone)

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
