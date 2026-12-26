"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import psutil

class Test_processorTool_s(unittest.TestCase):
    """
        security testing class of the ProcessorTool

            test scenarios:
                locked_tool_can_not_be_changed
                corrupted_payloads
                no_exception_when_the_system_refuses_all
                forged_durations
                corrupted_processor_file
    """

    def test_security_locked_tool_can_not_be_changed(self):
        lockedTool = ProcessorTool(id=1, toolName="locked tool", readOnly=True)
        checksum = lockedTool.checksum

        for attributeName, forgedValue in [("toolName", "forged"), ("toolConfig", {"forged": True}), ("description", "forged"), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, attributeName, forgedValue)

        assert lockedTool.update({"toolName": "forged"}) == False
        assert lockedTool.from_dict(ProcessorTool(id=2, readOnly=False).to_dict()) == False
        assert lockedTool.checksum == checksum

    def test_security_corrupted_payloads(self):
        tool = ProcessorTool(id=1, readOnly=False)
        checksum = tool.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert tool.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert tool.from_bytes(payload) == False

        assert tool.checksum == checksum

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
