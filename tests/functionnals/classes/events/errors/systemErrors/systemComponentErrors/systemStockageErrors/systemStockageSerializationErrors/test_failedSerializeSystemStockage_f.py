"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.failedSerializeSystemStockage import *

class Test_failedSerializeSystemStockage_f(unittest.TestCase):
    """
        functional testing class of the FailedSerializeSystemStockage

            attribute:
                failedSerializeSystemStockage: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSerializeSystemStockage(self, readOnly: bool = False):
        return FailedSerializeSystemStockage(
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
            eventType="failedSerializeSystemStockage",
            event="failed serialize system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeSystemStockage",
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
            self.failedSerializeSystemStockage = self.build_failedSerializeSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSerializeSystemStockage.set_target_from_instance(source) == True
        assert self.failedSerializeSystemStockage.targetId == 55
        assert self.failedSerializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedSerializeSystemStockage.targetComponentName == source.componentName
        assert self.failedSerializeSystemStockage.targetComponentType == source.componentType
        assert self.failedSerializeSystemStockage.targetSystemId == source.systemId
        assert self.failedSerializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedSerializeSystemStockage.targetFolderName == source.folderName
        assert self.failedSerializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedSerializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedSerializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSerializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSerializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedSerializeSystemStockage.treat() == True
        assert self.failedSerializeSystemStockage.processed == True
        assert self.failedSerializeSystemStockage.untreat() == True
        assert self.failedSerializeSystemStockage.processed == False

        assert self.failedSerializeSystemStockage.lock() == True
        assert self.failedSerializeSystemStockage.set_target_from_instance(source) == False
        assert self.failedSerializeSystemStockage.update({"targetId": 1}) == False
        assert self.failedSerializeSystemStockage.unlock() == True
        assert self.failedSerializeSystemStockage.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSerializeSystemStockage
        except FailedSerializeSystemStockage as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageSerializationError):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(SystemStockageError):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(FailedSerializeFolder):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(FolderSerializationError):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(FolderError):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(FolderEvent):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(FailedSerializeSystemComponent):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(SystemComponentSerializationError):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(SystemComponentError):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(ClassSerializationError):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(ClassError):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(ClassEvent):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(Error):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(Event):
            raise self.failedSerializeSystemStockage
        with self.assertRaises(Exception):
            raise self.failedSerializeSystemStockage

    def test_scenario_serialization_pipeline(self):
        received = self.failedSerializeSystemStockage

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSerializeSystemStockage.__init_from_bytes__(received.to_bytes())
                received = FailedSerializeSystemStockage.__init_from_json__(received.to_json())

        assert received == self.failedSerializeSystemStockage
        assert received.checksum == self.failedSerializeSystemStockage.checksum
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

        target = FailedSerializeSystemStockage(readOnly=False)
        assert target.from_bytes(self.failedSerializeSystemStockage.to_bytes()) == True
        assert target == self.failedSerializeSystemStockage

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSerializeSystemStockage.to_dict()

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
            alteredFailedSerializeSystemStockage = FailedSerializeSystemStockage(readOnly=False)
            assert alteredFailedSerializeSystemStockage.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSerializeSystemStockage.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSerializeSystemStockage.clone(readOnly=False)
        assert clone != self.failedSerializeSystemStockage

        clone._uuid = self.failedSerializeSystemStockage.uuid
        clone._instantiationDatetime = self.failedSerializeSystemStockage.instantiationDatetime
        clone._lastModificationDatetime = self.failedSerializeSystemStockage.lastModificationDatetime
        assert clone == self.failedSerializeSystemStockage
        assert self.failedSerializeSystemStockage.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSerializeSystemStockage.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSerializeSystemStockage(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSerializeSystemStockage.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSerializeSystemStockage.to_dict()) == True
        assert target.checksum == self.failedSerializeSystemStockage.checksum
