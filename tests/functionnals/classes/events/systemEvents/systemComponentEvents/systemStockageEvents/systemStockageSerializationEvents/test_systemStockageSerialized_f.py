"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerialized import *

class Test_systemStockageSerialized_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageSerialized

            attribute:
                systemStockageSerialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageSerialized(self, readOnly: bool = False):
        return SystemStockageSerialized(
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
            eventType="systemStockageSerialized",
            event="system stockage serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageSerialized",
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
            self.systemStockageSerialized = self.build_systemStockageSerialized()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageSerialized.set_target_from_instance(source) == True
        assert self.systemStockageSerialized.targetId == 55
        assert self.systemStockageSerialized.targetClassUuid == source.uuid
        assert self.systemStockageSerialized.targetComponentName == source.componentName
        assert self.systemStockageSerialized.targetComponentType == source.componentType
        assert self.systemStockageSerialized.targetSystemId == source.systemId
        assert self.systemStockageSerialized.targetFolderPath == source.folderPath
        assert self.systemStockageSerialized.targetFolderName == source.folderName
        assert self.systemStockageSerialized.targetFolderSize == source.folderSize
        assert self.systemStockageSerialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageSerialized.treat() == True
        assert self.systemStockageSerialized.processed == True
        assert self.systemStockageSerialized.untreat() == True
        assert self.systemStockageSerialized.processed == False

        assert self.systemStockageSerialized.lock() == True
        assert self.systemStockageSerialized.set_target_from_instance(source) == False
        assert self.systemStockageSerialized.update({"targetId": 1}) == False
        assert self.systemStockageSerialized.unlock() == True
        assert self.systemStockageSerialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageSerialized
        except SystemStockageSerialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageSerializationEvent):
            raise self.systemStockageSerialized
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageSerialized
        with self.assertRaises(FolderSerialized):
            raise self.systemStockageSerialized
        with self.assertRaises(FolderSerializationEvent):
            raise self.systemStockageSerialized
        with self.assertRaises(FolderEvent):
            raise self.systemStockageSerialized
        with self.assertRaises(SystemComponentSerialized):
            raise self.systemStockageSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.systemStockageSerialized
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemStockageSerialized
        with self.assertRaises(ClassEvent):
            raise self.systemStockageSerialized
        with self.assertRaises(Event):
            raise self.systemStockageSerialized
        with self.assertRaises(Exception):
            raise self.systemStockageSerialized

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageSerialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageSerialized.__init_from_bytes__(received.to_bytes())
                received = SystemStockageSerialized.__init_from_json__(received.to_json())

        assert received == self.systemStockageSerialized
        assert received.checksum == self.systemStockageSerialized.checksum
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

        target = SystemStockageSerialized(readOnly=False)
        assert target.from_bytes(self.systemStockageSerialized.to_bytes()) == True
        assert target == self.systemStockageSerialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageSerialized.to_dict()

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
            alteredSystemStockageSerialized = SystemStockageSerialized(readOnly=False)
            assert alteredSystemStockageSerialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageSerialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageSerialized.clone(readOnly=False)
        assert clone != self.systemStockageSerialized

        clone._uuid = self.systemStockageSerialized.uuid
        clone._instantiationDatetime = self.systemStockageSerialized.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageSerialized.lastModificationDatetime
        assert clone == self.systemStockageSerialized
        assert self.systemStockageSerialized.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageSerialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageSerialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageSerialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageSerialized.to_dict()) == True
        assert target.checksum == self.systemStockageSerialized.checksum
