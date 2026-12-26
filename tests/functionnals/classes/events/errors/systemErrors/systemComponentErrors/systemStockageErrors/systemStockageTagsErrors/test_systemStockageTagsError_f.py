"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.systemStockageTagsError import *

class Test_systemStockageTagsError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageTagsError

            attribute:
                systemStockageTagsError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageTagsError(self, readOnly: bool = False):
        return SystemStockageTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="systemStockageTagsError",
            event="system stockage tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagsError",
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
            self.systemStockageTagsError = self.build_systemStockageTagsError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageTagsError.set_target_from_instance(source) == True
        assert self.systemStockageTagsError.targetId == 55
        assert self.systemStockageTagsError.targetClassUuid == source.uuid
        assert self.systemStockageTagsError.targetComponentName == source.componentName
        assert self.systemStockageTagsError.targetComponentType == source.componentType
        assert self.systemStockageTagsError.targetSystemId == source.systemId
        assert self.systemStockageTagsError.targetFolderPath == source.folderPath
        assert self.systemStockageTagsError.targetFolderName == source.folderName
        assert self.systemStockageTagsError.targetFolderSize == source.folderSize
        assert self.systemStockageTagsError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageTagsError.treat() == True
        assert self.systemStockageTagsError.processed == True
        assert self.systemStockageTagsError.untreat() == True
        assert self.systemStockageTagsError.processed == False

        assert self.systemStockageTagsError.lock() == True
        assert self.systemStockageTagsError.set_target_from_instance(source) == False
        assert self.systemStockageTagsError.update({"targetId": 1}) == False
        assert self.systemStockageTagsError.unlock() == True
        assert self.systemStockageTagsError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageTagsError
        except SystemStockageTagsError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageError):
            raise self.systemStockageTagsError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageTagsError
        with self.assertRaises(FolderTagsError):
            raise self.systemStockageTagsError
        with self.assertRaises(FolderError):
            raise self.systemStockageTagsError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageTagsError
        with self.assertRaises(SystemComponentTagsError):
            raise self.systemStockageTagsError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageTagsError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageTagsError
        with self.assertRaises(ClassTagsError):
            raise self.systemStockageTagsError
        with self.assertRaises(ClassTagsEvent):
            raise self.systemStockageTagsError
        with self.assertRaises(ClassError):
            raise self.systemStockageTagsError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageTagsError
        with self.assertRaises(Error):
            raise self.systemStockageTagsError
        with self.assertRaises(Event):
            raise self.systemStockageTagsError
        with self.assertRaises(Exception):
            raise self.systemStockageTagsError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageTagsError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageTagsError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageTagsError.__init_from_json__(received.to_json())

        assert received == self.systemStockageTagsError
        assert received.checksum == self.systemStockageTagsError.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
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

        target = SystemStockageTagsError(readOnly=False)
        assert target.from_bytes(self.systemStockageTagsError.to_bytes()) == True
        assert target == self.systemStockageTagsError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageTagsError.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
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
            alteredSystemStockageTagsError = SystemStockageTagsError(readOnly=False)
            assert alteredSystemStockageTagsError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageTagsError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageTagsError.clone(readOnly=False)
        assert clone != self.systemStockageTagsError

        clone._uuid = self.systemStockageTagsError.uuid
        clone._instantiationDatetime = self.systemStockageTagsError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageTagsError.lastModificationDatetime
        assert clone == self.systemStockageTagsError
        assert self.systemStockageTagsError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageTagsError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageTagsError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageTagsError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageTagsError.to_dict()) == True
        assert target.checksum == self.systemStockageTagsError.checksum
