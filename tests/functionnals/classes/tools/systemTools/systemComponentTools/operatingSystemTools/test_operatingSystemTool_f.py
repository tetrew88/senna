"""extra import"""
import unittest

"""core imports"""
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *
from tests.commons.commonSystemToolTests_f import *

class Test_operatingSystemTool_f(CommonSystemToolTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemTool

            heritage:
                CommonSystemToolTests_f

            test scenarios:
                serialization_pipeline
                real_computer
    """

    coreClass = OperatingSystemTool

    def test_scenario_real_computer(self):
        assert OperatingSystemTool.get_operating_system_name() != ""
        assert OperatingSystemTool.get_operating_system_full_name() != ""
        # a computer has only one operating system in progress
        assert [OperatingSystemTool.is_windows(), OperatingSystemTool.is_linux(), OperatingSystemTool.is_macos()].count(True) <= 1

        informations = OperatingSystemTool.get_operating_system_informations()
        assert informations["name"] == OperatingSystemTool.get_operating_system_name()
        assert informations == OperatingSystemTool.get_operating_system_informations()
