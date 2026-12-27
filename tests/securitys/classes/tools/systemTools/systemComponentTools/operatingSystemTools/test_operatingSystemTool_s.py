"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *
from tests.commons.commonSystemToolTests_s import *

class Test_operatingSystemTool_s(CommonSystemToolTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemTool

            heritage:
                CommonSystemToolTests_s

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                description_file_without_name
    """

    coreClass = OperatingSystemTool

    def test_security_no_exception_when_the_system_refuses_all(self):
        with mock.patch("platform.system", side_effect=PermissionError), mock.patch("platform.release", side_effect=PermissionError), mock.patch("platform.version", side_effect=PermissionError):
            assert OperatingSystemTool.get_operating_system_informations() == {"name": "", "release": "", "version": ""}
            assert OperatingSystemTool.get_operating_system_full_name() == ""
            assert OperatingSystemTool.is_windows() == False
            assert OperatingSystemTool.is_linux() == False
            assert OperatingSystemTool.is_macos() == False

    def test_security_description_file_without_name(self):
        with mock.patch("platform.system", return_value="Linux"), mock.patch("platform.release", return_value="6.8"):
            with mock.patch("platform.freedesktop_os_release", return_value={}):
                assert OperatingSystemTool.get_operating_system_full_name() == "Linux 6.8"
