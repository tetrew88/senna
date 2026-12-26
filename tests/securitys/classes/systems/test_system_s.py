"""extra import"""
import unittest
from datetime import datetime, timezone

"""core imports"""
from classes.systems.system import *

class Test_system_s(unittest.TestCase):
    """
        security testing class of the System

            test scenarios:
                locked_system_can_not_be_changed
                missing_key_changes_nothing
                corrupted_component_changes_nothing
                corrupted_payloads
    """

    def setUp(self):
        self.processor = Processor(id=2, componentName="test processor", processorCoreCount=8, readOnly=False)
        self.ram = Ram(id=3, componentName="ram", stockageTotalMemory=1000, readOnly=False)
        self.firstStockage = SystemStockage(id=4, componentName="first disk", readOnly=False)
        self.secondStockage = SystemStockage(id=5, componentName="second disk", readOnly=False)

        self.system = System(
            id=1,
            systemName="office-computer",
            systemMachine="AMD64",
            systemMacAddress="02:00:00:aa:bb:01",
            systemIp="198.51.100.7",
            systemBootDatetime=datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc),
            systemDatetime=datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc),
            systemComponents={"processor": self.processor, "ram": self.ram, "stockages": [self.firstStockage, self.secondStockage]},
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["testTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def test_security_locked_system_can_not_be_changed(self):
        self.system.lock()
        checksum = self.system.checksum

        for attributeName, forgedValue in [("systemName", "forged"), ("systemIp", "203.0.113.1"), ("systemComponents", {}), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.system, attributeName, forgedValue)

        # the dict and its lists are copies
        self.system.systemComponents["forged"] = self.ram
        del self.system.systemComponents["processor"]
        self.system.systemComponents["stockages"].clear()

        assert self.system.update({"systemName": "forged"}) == False
        assert self.system.from_dict(System(readOnly=False).to_dict()) == False
        assert self.system.checksum == checksum

    def test_security_missing_key_changes_nothing(self):
        data = self.system.to_dict()

        for key in ["systemName", "systemMachine", "systemMacAddress", "systemIp", "systemBootDatetimeIsoFormat", "systemDatetimeIsoFormat", "systemComponents", "id", "uuid"]:
            target = System(readOnly=False)
            checksum = target.checksum
            truncated = data.copy()
            del truncated[key]
            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key

    def test_security_corrupted_component_changes_nothing(self):
        checksum = self.system.checksum
        processorData = self.processor.to_dict()

        for badComponent in ["bad", 12, None, {}, [processorData, "bad"], processorData | {"processorCoreCount": "bad"}, processorData | {"componentType": ["bad"]}]:
            data = self.system.to_dict()
            data["systemComponents"] = {"processor": badComponent}
            assert self.system.from_dict(data) == False
            assert self.system.checksum == checksum

    def test_security_corrupted_payloads(self):
        checksum = self.system.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.system.from_json(payload) == False

        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.system.from_bytes(payload) == False

        assert self.system.checksum == checksum
