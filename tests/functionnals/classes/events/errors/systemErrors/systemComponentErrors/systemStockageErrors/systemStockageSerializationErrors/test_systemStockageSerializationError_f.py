"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.systemStockageSerializationError import *

class Test_systemStockageSerializationError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageSerializationError

            attribute:
                systemStockageSerializationError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageSerializationError(self, readOnly: bool = False):
        return SystemStockageSerializationError(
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
            eventType="systemStockageSerializationError",
            event="system stockage serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageSerializationError",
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
            self.systemStockageSerializationError = self.build_systemStockageSerializationError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageSerializationError.set_target_from_instance(source) == True
        assert self.systemStockageSerializationError.targetId == 55
        assert self.systemStockageSerializationError.targetClassUuid == source.uuid
        assert self.systemStockageSerializationError.targetComponentName == source.componentName
        assert self.systemStockageSerializationError.targetComponentType == source.componentType
        assert self.systemStockageSerializationError.targetSystemId == source.systemId
        assert self.systemStockageSerializationError.targetFolderPath == source.folderPath
        assert self.systemStockageSerializationError.targetFolderName == source.folderName
        assert self.systemStockageSerializationError.targetFolderSize == source.folderSize
        assert self.systemStockageSerializationError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerializationError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerializationError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerializationError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageSerializationError.treat() == True
        assert self.systemStockageSerializationError.processed == True
        assert self.systemStockageSerializationError.untreat() == True
        assert self.systemStockageSerializationError.processed == False

        assert self.systemStockageSerializationError.lock() == True
        assert self.systemStockageSerializationError.set_target_from_instance(source) == False
        assert self.systemStockageSerializationError.update({"targetId": 1}) == False
        assert self.systemStockageSerializationError.unlock() == True
        assert self.systemStockageSerializationError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageSerializationError
        except SystemStockageSerializationError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageError):
            raise self.systemStockageSerializationError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageSerializationError
        with self.assertRaises(FolderSerializationError):
            raise self.systemStockageSerializationError
        with self.assertRaises(FolderError):
            raise self.systemStockageSerializationError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageSerializationError
        with self.assertRaises(SystemComponentSerializationError):
            raise self.systemStockageSerializationError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageSerializationError
        with self.assertRaises(ClassSerializationError):
            raise self.systemStockageSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemStockageSerializationError
        with self.assertRaises(ClassError):
            raise self.systemStockageSerializationError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageSerializationError
        with self.assertRaises(Error):
            raise self.systemStockageSerializationError
        with self.assertRaises(Event):
            raise self.systemStockageSerializationError
        with self.assertRaises(Exception):
            raise self.systemStockageSerializationError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageSerializationError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageSerializationError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageSerializationError.__init_from_json__(received.to_json())

        assert received == self.systemStockageSerializationError
        assert received.checksum == self.systemStockageSerializationError.checksum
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

        target = SystemStockageSerializationError(readOnly=False)
        assert target.from_bytes(self.systemStockageSerializationError.to_bytes()) == True
        assert target == self.systemStockageSerializationError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageSerializationError.to_dict()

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
            alteredSystemStockageSerializationError = SystemStockageSerializationError(readOnly=False)
            assert alteredSystemStockageSerializationError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageSerializationError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageSerializationError.clone(readOnly=False)
        assert clone != self.systemStockageSerializationError

        clone._uuid = self.systemStockageSerializationError.uuid
        clone._instantiationDatetime = self.systemStockageSerializationError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageSerializationError.lastModificationDatetime
        assert clone == self.systemStockageSerializationError
        assert self.systemStockageSerializationError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageSerializationError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageSerializationError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageSerializationError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageSerializationError.to_dict()) == True
        assert target.checksum == self.systemStockageSerializationError.checksum
