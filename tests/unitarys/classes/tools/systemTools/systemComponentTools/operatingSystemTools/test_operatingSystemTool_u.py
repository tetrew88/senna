"""extra import"""
import json
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *

class Test_operatingSystemTool_u(unittest.TestCase):
    """
        testing class of the OperatingSystemTool

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                get_operating_system_name
                get_operating_system_release
                get_operating_system_version
                get_operating_system_full_name
                is_windows_is_linux_is_macos
                is_raspberry_pi_os
                read_system_file
                get_operating_system_informations
    """

    def setUp(self):
        self.operatingSystemTool = OperatingSystemTool(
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
        assert isinstance(self.operatingSystemTool, OperatingSystemTool)
        assert isinstance(self.operatingSystemTool, Tool)
        assert isinstance(self.operatingSystemTool, MainClass)
        assert self.operatingSystemTool.isConform == True

    def test_creation(self):
        defaultTool = OperatingSystemTool()
        assert defaultTool.readOnly == True
        assert defaultTool.classType == "OperatingSystemTool"
        assert defaultTool.className == "OperatingSystemTool"
        assert defaultTool.toolType == "operatingSystemTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            OperatingSystemTool(toolId="bad_int")

    """init methods tests"""
    def test__init_from_dict__(self):
        createdTool = OperatingSystemTool.__init_from_dict__(self.operatingSystemTool.to_dict())
        assert isinstance(createdTool, OperatingSystemTool)
        assert createdTool == self.operatingSystemTool
        assert createdTool.toolConfig == {"option": {"level": 1}}

        with self.assertRaises(TypeError):
            OperatingSystemTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTool.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdTool = OperatingSystemTool.__init_from_json__(self.operatingSystemTool.to_json())
        assert isinstance(createdTool, OperatingSystemTool)
        assert createdTool == self.operatingSystemTool

        with self.assertRaises(TypeError):
            OperatingSystemTool.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            OperatingSystemTool.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdTool = OperatingSystemTool.__init_from_bytes__(self.operatingSystemTool.to_bytes())
        assert isinstance(createdTool, OperatingSystemTool)
        assert createdTool == self.operatingSystemTool

        with self.assertRaises(TypeError):
            OperatingSystemTool.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            OperatingSystemTool.__init_from_bytes__(b"\xff\xfe")

    """identity methods tests"""
    def test_get_operating_system_name(self):
        with mock.patch("platform.system", return_value="Windows"):
            assert OperatingSystemTool.get_operating_system_name() == "Windows"

        with mock.patch("platform.system", side_effect=OSError):
            assert OperatingSystemTool.get_operating_system_name() == ""

    def test_get_operating_system_release(self):
        with mock.patch("platform.release", return_value="11"):
            assert OperatingSystemTool.get_operating_system_release() == "11"

        with mock.patch("platform.release", side_effect=OSError):
            assert OperatingSystemTool.get_operating_system_release() == ""

    def test_get_operating_system_version(self):
        with mock.patch("platform.version", return_value="10.0.26100"):
            assert OperatingSystemTool.get_operating_system_version() == "10.0.26100"

        with mock.patch("platform.version", side_effect=OSError):
            assert OperatingSystemTool.get_operating_system_version() == ""

    def test_get_operating_system_full_name(self):
        with mock.patch("platform.system", return_value="Windows"), mock.patch("platform.release", return_value="11"):
            assert OperatingSystemTool.get_operating_system_full_name() == "Windows 11"

        with mock.patch("platform.system", return_value="Linux"), mock.patch("platform.release", return_value="6.8"):
            with mock.patch("platform.freedesktop_os_release", return_value={"PRETTY_NAME": "Ubuntu 24.04.1 LTS"}):
                assert OperatingSystemTool.get_operating_system_full_name() == "Ubuntu 24.04.1 LTS"

            # Linux without description file
            with mock.patch("platform.freedesktop_os_release", side_effect=OSError):
                assert OperatingSystemTool.get_operating_system_full_name() == "Linux 6.8"

        with mock.patch("platform.system", return_value="Darwin"):
            with mock.patch("platform.mac_ver", return_value=("15.1", ("", "", ""), "arm64")):
                assert OperatingSystemTool.get_operating_system_full_name() == "macOS 15.1"

            with mock.patch("platform.mac_ver", return_value=("", ("", "", ""), "")):
                assert OperatingSystemTool.get_operating_system_full_name() == "macOS"

    """compare methods tests"""
    def test_is_windows_is_linux_is_macos(self):
        for systemName, awaitedValues in [("Windows", (True, False, False)), ("Linux", (False, True, False)), ("Darwin", (False, False, True)), ("", (False, False, False))]:
            with mock.patch("platform.system", return_value=systemName):
                assert (OperatingSystemTool.is_windows(), OperatingSystemTool.is_linux(), OperatingSystemTool.is_macos()) == awaitedValues

    def test_is_raspberry_pi_os(self):
        with mock.patch("platform.system", return_value="Linux"):
            # Raspberry Pi OS, 64 bits version
            with mock.patch.object(OperatingSystemTool, "read_system_file", return_value="Raspberry Pi reference 2025-05-13"):
                assert OperatingSystemTool.is_raspberry_pi_os() == True

            with mock.patch.object(OperatingSystemTool, "read_system_file", return_value=""):
                # Raspbian, 32 bits version
                with mock.patch("platform.freedesktop_os_release", return_value={"ID": "raspbian"}):
                    assert OperatingSystemTool.is_raspberry_pi_os() == True

                # other systems of the Raspberry Pi
                for systemId in ["ubuntu", "debian"]:
                    with mock.patch("platform.freedesktop_os_release", return_value={"ID": systemId}):
                        assert OperatingSystemTool.is_raspberry_pi_os() == False

                with mock.patch("platform.freedesktop_os_release", side_effect=OSError):
                    assert OperatingSystemTool.is_raspberry_pi_os() == False

        with mock.patch("platform.system", return_value="Windows"):
            assert OperatingSystemTool.is_raspberry_pi_os() == False

    """read methods tests"""
    def test_read_system_file(self):
        with mock.patch("builtins.open", mock.mock_open(read_data=b"  content of the file\n")):
            assert OperatingSystemTool.read_system_file("information") == "content of the file"

        with mock.patch("builtins.open", mock.mock_open(read_data=b"bad\xffcharacter")):
            assert OperatingSystemTool.read_system_file("information") == "bad\ufffdcharacter"

        with mock.patch("builtins.open", side_effect=PermissionError):
            assert OperatingSystemTool.read_system_file("information") == ""

    """informations methods tests"""
    def test_get_operating_system_informations(self):
        with mock.patch("platform.system", return_value="Windows"), mock.patch("platform.release", return_value="11"), mock.patch("platform.version", return_value="10.0.26100"):
            assert OperatingSystemTool.get_operating_system_informations() == {"name": "Windows", "release": "11", "version": "10.0.26100"}
