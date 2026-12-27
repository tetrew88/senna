"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import psutil
from tests.commons.commonSystemToolTests_s import *

class Test_processorTool_s(CommonSystemToolTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTool

            heritage:
                CommonSystemToolTests_s

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                forged_durations
                corrupted_processor_file
    """

    coreClass = ProcessorTool

    def test_security_no_exception_when_the_system_refuses_all(self):
        with mock.patch.object(psutil, "cpu_count", side_effect=PermissionError), mock.patch.object(psutil, "cpu_freq", create=True, side_effect=PermissionError):
            with mock.patch.object(psutil, "cpu_percent", side_effect=PermissionError), mock.patch("platform.processor", side_effect=PermissionError):
                with mock.patch("platform.system", side_effect=PermissionError), mock.patch("platform.machine", side_effect=PermissionError):
                    assert ProcessorTool.get_processor_informations() == {
                        "name": "",
                        "maxFrequency": -1.0,
                        "minFrequency": -1.0,
                        "currentFrequency": -1.0,
                        "usagePercentage": -1.0,
                        "coreCount": -1,
                        "threadCount": -1
                    }

    def test_security_forged_durations(self):
        for forgedDuration in [float("nan"), float("-inf"), -1e300, [], {}, "1; import os", b"1"]:
            assert ProcessorTool.get_processor_usage_percentage(forgedDuration) == -1.0
            assert ProcessorTool.get_processor_usage_by_thread(forgedDuration) == []

    def test_security_corrupted_processor_file(self):
        with mock.patch.object(OperatingSystemTool, "read_system_file", return_value="model name without separator"):
            assert ProcessorTool.read_linux_processor_name() == ""
