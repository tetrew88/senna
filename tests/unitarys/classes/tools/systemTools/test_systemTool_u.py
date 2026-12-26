"""extra import"""
import json
import socket
import unittest
from types import SimpleNamespace
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.systemTools.systemTool import *
from classes.tools.systemTools.systemTool import psutil

class Test_systemTool_u(unittest.TestCase):
    """
        testing class of the SystemTool

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                get_system_name
                get_system_machine
                get_system_model
                is_raspberry_pi
                get_system_ip
                get_system_network_interfaces
                normalize_mac_address
                get_system_mac_address
                get_system_datetime
                get_system_boot_datetime
                get_system_uptime
                get_system_process_count
                get_system_battery
                get_system_informations
    """

    def setUp(self):
        self.systemTool = SystemTool(
            id=1,
            toolId=12,
            toolName="test tool",
            toolVersion="1.2.0",
            toolConfig={"option": {"level": 1}},
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["testTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def test_class_conformity(self):
        assert isinstance(self.systemTool, SystemTool)
        assert isinstance(self.systemTool, Tool)
        assert isinstance(self.systemTool, MainClass)
        assert self.systemTool.isConform == True

    def test_creation(self):
        defaultTool = SystemTool()
        assert defaultTool.readOnly == True
        assert defaultTool.classType == "SystemTool"
        assert defaultTool.className == "SystemTool"
        assert defaultTool.toolType == "systemTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            SystemTool(toolId="bad_int")

    """init methods tests"""
    def test__init_from_dict__(self):
        createdTool = SystemTool.__init_from_dict__(self.systemTool.to_dict())
        assert isinstance(createdTool, SystemTool)
        assert createdTool == self.systemTool
        assert createdTool.toolConfig == {"option": {"level": 1}}

        with self.assertRaises(TypeError):
            SystemTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemTool.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdTool = SystemTool.__init_from_json__(self.systemTool.to_json())
        assert isinstance(createdTool, SystemTool)
        assert createdTool == self.systemTool

        with self.assertRaises(TypeError):
            SystemTool.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            SystemTool.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdTool = SystemTool.__init_from_bytes__(self.systemTool.to_bytes())
        assert isinstance(createdTool, SystemTool)
        assert createdTool == self.systemTool

        with self.assertRaises(TypeError):
            SystemTool.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            SystemTool.__init_from_bytes__(b"\xff\xfe")

    """identity methods tests"""
    def test_get_system_name(self):
        with mock.patch("platform.node", return_value="office-computer"):
            assert SystemTool.get_system_name() == "office-computer"

        with mock.patch("platform.node", side_effect=OSError):
            assert SystemTool.get_system_name() == ""

    def test_get_system_machine(self):
        with mock.patch("platform.machine", return_value="AMD64"):
            assert SystemTool.get_system_machine() == "AMD64"

        with mock.patch("platform.machine", side_effect=OSError):
            assert SystemTool.get_system_machine() == ""

    def test_get_system_model(self):
        with mock.patch("platform.system", return_value="Linux"):
            with mock.patch.object(OperatingSystemTool, "read_system_file", return_value="Raspberry Pi 5 Model B Rev 1.0\x00"):
                assert SystemTool.get_system_model() == "Raspberry Pi 5 Model B Rev 1.0"

            with mock.patch.object(OperatingSystemTool, "read_system_file", return_value=""):
                assert SystemTool.get_system_model() == ""

        with mock.patch("platform.system", return_value="Windows"):
            assert SystemTool.get_system_model() == ""

    def test_is_raspberry_pi(self):
        for model, awaitedValue in [("Raspberry Pi 5 Model B Rev 1.0", True), ("Raspberry Pi Zero 2 W Rev 1.0", True), ("Orange Pi 5", False), ("", False)]:
            with mock.patch.object(SystemTool, "get_system_model", return_value=model):
                assert SystemTool.is_raspberry_pi() == awaitedValue

    """network methods tests"""
    def test_get_system_ip(self):
        networkSocket = mock.MagicMock()
        networkSocket.__enter__.return_value.getsockname.return_value = ("198.51.100.7", 5000)

        with mock.patch("socket.socket", return_value=networkSocket):
            assert SystemTool.get_system_ip() == "198.51.100.7"

        networkSocket.__enter__.return_value.connect.assert_called_once_with((NETWORK_TEST_ADDRESS, NETWORK_TEST_PORT))

        # computer without network: address linked to its name
        with mock.patch("socket.socket", side_effect=OSError):
            with mock.patch("socket.gethostbyname", return_value="127.0.0.1"):
                assert SystemTool.get_system_ip() == "127.0.0.1"

            with mock.patch("socket.gethostbyname", side_effect=OSError):
                assert SystemTool.get_system_ip() == ""

    def test_get_system_network_interfaces(self):
        addresses = {
            "Ethernet": [
                SimpleNamespace(family=psutil.AF_LINK, address="02-00-00-AA-BB-01"),
                SimpleNamespace(family=socket.AF_INET, address="198.51.100.7"),
                SimpleNamespace(family=socket.AF_INET, address="198.51.100.8"),
                SimpleNamespace(family=socket.AF_INET6, address="2001:db8::1")
            ],
            "Wifi": []
        }

        with mock.patch.object(psutil, "net_if_addrs", return_value=addresses):
            with mock.patch.object(psutil, "net_if_stats", return_value={"Ethernet": SimpleNamespace(isup=True)}):
                assert SystemTool.get_system_network_interfaces() == [
                    {"name": "Ethernet", "ip": "198.51.100.7", "macAddress": "02:00:00:aa:bb:01", "isActive": True},
                    {"name": "Wifi", "ip": "", "macAddress": "", "isActive": False}
                ]

        with mock.patch.object(psutil, "net_if_addrs", side_effect=OSError):
            assert SystemTool.get_system_network_interfaces() == []

    def test_normalize_mac_address(self):
        assert SystemTool.normalize_mac_address("02-00-00-AA-BB-01") == "02:00:00:aa:bb:01"
        assert SystemTool.normalize_mac_address("02:00:00:aa:bb:01") == "02:00:00:aa:bb:01"
        assert SystemTool.normalize_mac_address(EMPTY_MAC_ADDRESS) == ""

        for badAddress in ["", "02:00:00", "02:00:00:aa:bb:zz", "02:00:00:aa:bb:01:02", None, 12, b"02:00:00:aa:bb:01"]:
            assert SystemTool.normalize_mac_address(badAddress) == ""

    def test_get_system_mac_address(self):
        interfaces = [
            {"name": "Wifi", "ip": "198.51.100.9", "macAddress": "02:00:00:aa:bb:09", "isActive": True},
            {"name": "Ethernet", "ip": "198.51.100.7", "macAddress": "02:00:00:aa:bb:07", "isActive": True}
        ]

        with mock.patch.object(SystemTool, "get_system_network_interfaces", return_value=interfaces):
            with mock.patch.object(SystemTool, "get_system_ip", return_value="198.51.100.7"):
                assert SystemTool.get_system_mac_address() == "02:00:00:aa:bb:07"

            # network card not found: first card found by python
            with mock.patch.object(SystemTool, "get_system_ip", return_value="198.51.100.1"):
                with mock.patch("uuid.getnode", return_value=0x000000AABB05):
                    assert SystemTool.get_system_mac_address() == "00:00:00:aa:bb:05"

        with mock.patch.object(SystemTool, "get_system_ip", return_value=""):
            with mock.patch("uuid.getnode", return_value=0x000000AABB05):
                assert SystemTool.get_system_mac_address() == "00:00:00:aa:bb:05"

            # address invented by python
            with mock.patch("uuid.getnode", return_value=0x010000AABB05):
                assert SystemTool.get_system_mac_address() == ""

            with mock.patch("uuid.getnode", side_effect=OSError):
                assert SystemTool.get_system_mac_address() == ""

    """time methods tests"""
    @freeze_time("2026-01-01 10:00:00")
    def test_get_system_datetime(self):
        assert SystemTool.get_system_datetime() == TimeTool.get_current_utc_datetime()

    def test_get_system_boot_datetime(self):
        with mock.patch.object(psutil, "boot_time", return_value=1_700_000_000.4):
            assert SystemTool.get_system_boot_datetime() == TimeTool.timestamp_to_utc_datetime(1_700_000_000)

        with mock.patch.object(psutil, "boot_time", side_effect=OSError):
            assert SystemTool.get_system_boot_datetime() == None

    def test_get_system_uptime(self):
        bootDatetime = TimeTool.timestamp_to_utc_datetime(1_700_000_000)

        with mock.patch.object(SystemTool, "get_system_boot_datetime", return_value=bootDatetime):
            with mock.patch.object(SystemTool, "get_system_datetime", return_value=TimeTool.timestamp_to_utc_datetime(1_700_000_090)):
                assert SystemTool.get_system_uptime() == 90

            # clock of the computer changed after its start
            with mock.patch.object(SystemTool, "get_system_datetime", return_value=TimeTool.timestamp_to_utc_datetime(1_699_999_000)):
                assert SystemTool.get_system_uptime() == 0

            with mock.patch.object(TimeTool, "get_seconds_between", return_value=None):
                assert SystemTool.get_system_uptime() == -1

        with mock.patch.object(SystemTool, "get_system_boot_datetime", return_value=None):
            assert SystemTool.get_system_uptime() == -1

    """activity methods tests"""
    def test_get_system_process_count(self):
        with mock.patch.object(psutil, "pids", return_value=[1, 2, 3]):
            assert SystemTool.get_system_process_count() == 3

        with mock.patch.object(psutil, "pids", side_effect=OSError):
            assert SystemTool.get_system_process_count() == -1

    def test_get_system_battery(self):
        # create=True: this method of psutil does not exist on all the systems
        with mock.patch.object(psutil, "sensors_battery", create=True, return_value=SimpleNamespace(percent=80, power_plugged=True)):
            assert SystemTool.get_system_battery() == {"percentage": 80.0, "isPlugged": True}

        with mock.patch.object(psutil, "sensors_battery", create=True, return_value=SimpleNamespace(percent=80, power_plugged=None)):
            assert SystemTool.get_system_battery() == {"percentage": 80.0, "isPlugged": False}

        with mock.patch.object(psutil, "sensors_battery", create=True, return_value=None):
            assert SystemTool.get_system_battery() == {}

        with mock.patch.object(psutil, "sensors_battery", create=True, side_effect=OSError):
            assert SystemTool.get_system_battery() == {}

    """informations methods tests"""
    def test_get_system_informations(self):
        informations = SystemTool.get_system_informations()
        assert list(informations.keys()) == ["name", "machine", "macAddress", "ip", "bootDatetime", "datetime"]
        assert informations["name"] == SystemTool.get_system_name()
        assert informations["machine"] == SystemTool.get_system_machine()
