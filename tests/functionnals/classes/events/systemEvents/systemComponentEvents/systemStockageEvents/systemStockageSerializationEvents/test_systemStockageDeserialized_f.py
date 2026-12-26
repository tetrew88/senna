"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageDeserialized import *

class Test_systemStockageDeserialized_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageDeserialized

            attribute:
                systemStockageDeserialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageDeserialized(self, readOnly: bool = False):
        return SystemStockageDeserialized(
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
            eventType="systemStockageDeserialized",
            event="system stockage deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageDeserialized",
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
            self.systemStockageDeserialized = self.build_systemStockageDeserialized()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageDeserialized.set_target_from_instance(source) == True
        assert self.systemStockageDeserialized.targetId == 55
        assert self.systemStockageDeserialized.targetClassUuid == source.uuid
        assert self.systemStockageDeserialized.targetComponentName == source.componentName
        assert self.systemStockageDeserialized.targetComponentType == source.componentType
        assert self.systemStockageDeserialized.targetSystemId == source.systemId
        assert self.systemStockageDeserialized.targetFolderPath == source.folderPath
        assert self.systemStockageDeserialized.targetFolderName == source.folderName
        assert self.systemStockageDeserialized.targetFolderSize == source.folderSize
        assert self.systemStockageDeserialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDeserialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDeserialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDeserialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageDeserialized.treat() == True
        assert self.systemStockageDeserialized.processed == True
        assert self.systemStockageDeserialized.untreat() == True
        assert self.systemStockageDeserialized.processed == False

        assert self.systemStockageDeserialized.lock() == True
        assert self.systemStockageDeserialized.set_target_from_instance(source) == False
        assert self.systemStockageDeserialized.update({"targetId": 1}) == False
        assert self.systemStockageDeserialized.unlock() == True
        assert self.systemStockageDeserialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageDeserialized
        except SystemStockageDeserialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageSerializationEvent):
            raise self.systemStockageDeserialized
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageDeserialized
        with self.assertRaises(FolderDeserialized):
            raise self.systemStockageDeserialized
        with self.assertRaises(FolderSerializationEvent):
            raise self.systemStockageDeserialized
        with self.assertRaises(FolderEvent):
            raise self.systemStockageDeserialized
        with self.assertRaises(SystemComponentDeserialized):
            raise self.systemStockageDeserialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.systemStockageDeserialized
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemStockageDeserialized
        with self.assertRaises(ClassEvent):
            raise self.systemStockageDeserialized
        with self.assertRaises(Event):
            raise self.systemStockageDeserialized
        with self.assertRaises(Exception):
            raise self.systemStockageDeserialized

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageDeserialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageDeserialized.__init_from_bytes__(received.to_bytes())
                received = SystemStockageDeserialized.__init_from_json__(received.to_json())

        assert received == self.systemStockageDeserialized
        assert received.checksum == self.systemStockageDeserialized.checksum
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

        target = SystemStockageDeserialized(readOnly=False)
        assert target.from_bytes(self.systemStockageDeserialized.to_bytes()) == True
        assert target == self.systemStockageDeserialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageDeserialized.to_dict()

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
            alteredSystemStockageDeserialized = SystemStockageDeserialized(readOnly=False)
            assert alteredSystemStockageDeserialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageDeserialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageDeserialized.clone(readOnly=False)
        assert clone != self.systemStockageDeserialized

        clone._uuid = self.systemStockageDeserialized.uuid
        clone._instantiationDatetime = self.systemStockageDeserialized.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageDeserialized.lastModificationDatetime
        assert clone == self.systemStockageDeserialized
        assert self.systemStockageDeserialized.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageDeserialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageDeserialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageDeserialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageDeserialized.to_dict()) == True
        assert target.checksum == self.systemStockageDeserialized.checksum
