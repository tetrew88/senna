"""extra import"""
import unittest
from datetime import datetime, timezone
from unittest import mock

"""core imports"""
from classes.systems.mainSystem import *

class Test_mainSystem_s(unittest.TestCase):
    """
        security testing class of the MainSystem

            test scenarios:
                locked_system_can_not_be_changed
                corrupted_payloads
                computer_without_answer
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        self.informations = {
            "name": "office-computer",
            "machine": "AMD64",
            "macAddress": "02:00:00:aa:bb:01",
            "ip": "198.51.100.7",
            "bootDatetime": datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc),
            "datetime": datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc)
        }

        for tool, methodName, value in [
            (SystemTool, "get_system_informations", self.informations),
            (SystemStockageTool, "get_stockage_paths", ["first/disk", "second/disk"]),
            (ProcessorTool, "get_processor_usage_percentage", 12.5)
        ]:
            toolPatch = mock.patch.object(tool, methodName, return_value=value)
            toolPatch.start()
            self.addCleanup(toolPatch.stop)

        self.mainSystem = MainSystem(id=1, readOnly=False, description="testDescription", timeToLive=60)

    def test_security_locked_system_can_not_be_changed(self):
        self.mainSystem.lock()
        checksum = self.mainSystem.checksum
        self.informations["name"] = "forged"

        assert self.mainSystem.refresh() == False
        assert self.mainSystem.update({"description": "forged"}) == False
        assert self.mainSystem.remove_component("ram") == False
        self.mainSystem.systemComponents.clear()
        self.mainSystem.systemComponents["stockages"].clear()
        assert self.mainSystem.checksum == checksum

    def test_security_corrupted_payloads(self):
        checksum = self.mainSystem.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.mainSystem.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.mainSystem.from_bytes(payload) == False

        assert self.mainSystem.from_dict(self.mainSystem.to_dict() | {"systemIp": 123}) == False
        assert self.mainSystem.checksum == checksum

    def test_security_computer_without_answer(self):
        unknownInformations = {"name": "", "machine": "", "macAddress": "", "ip": "", "bootDatetime": None, "datetime": None}

        with mock.patch.object(SystemTool, "get_system_informations", return_value=unknownInformations):
            with mock.patch.object(SystemStockageTool, "get_stockage_paths", return_value=[]):
                system = MainSystem()

        assert system.isConform == True
        assert system.systemComponents["stockages"] == []
        assert system == MainSystem.__init_from_json__(system.to_json())
