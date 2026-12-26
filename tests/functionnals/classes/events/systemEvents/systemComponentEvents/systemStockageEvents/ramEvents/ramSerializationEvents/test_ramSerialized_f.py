"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerialized import *

class Test_ramSerialized_f(unittest.TestCase):
    """
        functional testing class of the RamSerialized

            attribute:
                ramSerialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramSerialized(self, readOnly: bool = False):
        return RamSerialized(
            id=1,
            serializationFormat="json",
            targetFolderPath="data/disk",
            targetFolderName="disk",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetStockageTotalMemory=1000,
            targetStockageAvailableMemory=750,
            targetStockageUsagePercentage=25.0,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="ramSerialized",
            event="ram serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.ramSerialized = self.build_ramSerialized()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramSerialized.set_target_from_instance(source) == True
        assert self.ramSerialized.targetId == 55
        assert self.ramSerialized.targetClassUuid == source.uuid
        assert self.ramSerialized.targetComponentName == source.componentName
        assert self.ramSerialized.targetComponentType == source.componentType
        assert self.ramSerialized.targetSystemId == source.systemId
        assert self.ramSerialized.targetFolderPath == ""
        assert self.ramSerialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramSerialized.treat() == True
        assert self.ramSerialized.processed == True
        assert self.ramSerialized.untreat() == True
        assert self.ramSerialized.processed == False

        assert self.ramSerialized.lock() == True
        assert self.ramSerialized.set_target_from_instance(source) == False
        assert self.ramSerialized.update({"targetId": 1}) == False
        assert self.ramSerialized.unlock() == True
        assert self.ramSerialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramSerialized
        except RamSerialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamSerializationEvent):
            raise self.ramSerialized
        with self.assertRaises(RamEvent):
            raise self.ramSerialized
        with self.assertRaises(SystemStockageSerialized):
            raise self.ramSerialized
        with self.assertRaises(SystemStockageSerializationEvent):
            raise self.ramSerialized
        with self.assertRaises(SystemStockageEvent):
            raise self.ramSerialized
        with self.assertRaises(FolderSerialized):
            raise self.ramSerialized
        with self.assertRaises(FolderSerializationEvent):
            raise self.ramSerialized
        with self.assertRaises(FolderEvent):
            raise self.ramSerialized
        with self.assertRaises(SystemComponentSerialized):
            raise self.ramSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.ramSerialized
        with self.assertRaises(SystemComponentEvent):
            raise self.ramSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.ramSerialized
        with self.assertRaises(ClassEvent):
            raise self.ramSerialized
        with self.assertRaises(Event):
            raise self.ramSerialized
        with self.assertRaises(Exception):
            raise self.ramSerialized

    def test_scenario_serialization_pipeline(self):
        received = self.ramSerialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamSerialized.__init_from_bytes__(received.to_bytes())
                received = RamSerialized.__init_from_json__(received.to_json())

        assert received == self.ramSerialized
        assert received.checksum == self.ramSerialized.checksum
        assert received.serializationFormat == "json"
        assert received.targetFolderPath == "data/disk"
        assert received.targetFolderName == "disk"
        assert received.targetFolderSize == 100
        assert received.targetFolderFileCount == 12
        assert received.targetStockageTotalMemory == 1000
        assert received.targetStockageAvailableMemory == 750
        assert received.targetStockageUsagePercentage == 25.0
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = RamSerialized(readOnly=False)
        assert target.from_bytes(self.ramSerialized.to_bytes()) == True
        assert target == self.ramSerialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramSerialized.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
            ("targetFolderPath", "data/new"),
            ("targetFolderName", "new"),
            ("targetFolderSize", 200),
            ("targetFolderFileCount", 13),
            ("targetStockageTotalMemory", 2000),
            ("targetStockageAvailableMemory", 100),
            ("targetStockageUsagePercentage", 95.5),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredRamSerialized = RamSerialized(readOnly=False)
            assert alteredRamSerialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamSerialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramSerialized.clone(readOnly=False)
        assert clone != self.ramSerialized

        clone._uuid = self.ramSerialized.uuid
        clone._instantiationDatetime = self.ramSerialized.instantiationDatetime
        clone._lastModificationDatetime = self.ramSerialized.lastModificationDatetime
        assert clone == self.ramSerialized
        assert self.ramSerialized.diff(clone) == {}

        clone.targetId = 88
        assert self.ramSerialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamSerialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramSerialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramSerialized.to_dict()) == True
        assert target.checksum == self.ramSerialized.checksum
