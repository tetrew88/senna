"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageLockedError import *

class Test_systemStockageLockedError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageLockedError

            attribute:
                systemStockageLockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageLockedError(self, readOnly: bool = False):
        return SystemStockageLockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="systemStockageLockedError",
            event="system stockage locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLockedError",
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
            self.systemStockageLockedError = self.build_systemStockageLockedError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageLockedError.set_target_from_instance(source) == True
        assert self.systemStockageLockedError.targetId == 55
        assert self.systemStockageLockedError.targetClassUuid == source.uuid
        assert self.systemStockageLockedError.targetComponentName == source.componentName
        assert self.systemStockageLockedError.targetComponentType == source.componentType
        assert self.systemStockageLockedError.targetSystemId == source.systemId
        assert self.systemStockageLockedError.targetFolderPath == source.folderPath
        assert self.systemStockageLockedError.targetFolderName == source.folderName
        assert self.systemStockageLockedError.targetFolderSize == source.folderSize
        assert self.systemStockageLockedError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageLockedError.treat() == True
        assert self.systemStockageLockedError.processed == True
        assert self.systemStockageLockedError.untreat() == True
        assert self.systemStockageLockedError.processed == False

        assert self.systemStockageLockedError.lock() == True
        assert self.systemStockageLockedError.set_target_from_instance(source) == False
        assert self.systemStockageLockedError.update({"targetId": 1}) == False
        assert self.systemStockageLockedError.unlock() == True
        assert self.systemStockageLockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageLockedError
        except SystemStockageLockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.systemStockageLockedError
        with self.assertRaises(SystemStockageError):
            raise self.systemStockageLockedError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageLockedError
        with self.assertRaises(FolderLockedError):
            raise self.systemStockageLockedError
        with self.assertRaises(FolderStateError):
            raise self.systemStockageLockedError
        with self.assertRaises(FolderError):
            raise self.systemStockageLockedError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageLockedError
        with self.assertRaises(SystemComponentLockedError):
            raise self.systemStockageLockedError
        with self.assertRaises(SystemComponentStateError):
            raise self.systemStockageLockedError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageLockedError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageLockedError
        with self.assertRaises(ClassStateError):
            raise self.systemStockageLockedError
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageLockedError
        with self.assertRaises(ClassError):
            raise self.systemStockageLockedError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageLockedError
        with self.assertRaises(Error):
            raise self.systemStockageLockedError
        with self.assertRaises(Event):
            raise self.systemStockageLockedError
        with self.assertRaises(Exception):
            raise self.systemStockageLockedError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageLockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageLockedError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageLockedError.__init_from_json__(received.to_json())

        assert received == self.systemStockageLockedError
        assert received.checksum == self.systemStockageLockedError.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = SystemStockageLockedError(readOnly=False)
        assert target.from_bytes(self.systemStockageLockedError.to_bytes()) == True
        assert target == self.systemStockageLockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageLockedError.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredSystemStockageLockedError = SystemStockageLockedError(readOnly=False)
            assert alteredSystemStockageLockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageLockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageLockedError.clone(readOnly=False)
        assert clone != self.systemStockageLockedError

        clone._uuid = self.systemStockageLockedError.uuid
        clone._instantiationDatetime = self.systemStockageLockedError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageLockedError.lastModificationDatetime
        assert clone == self.systemStockageLockedError
        assert self.systemStockageLockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageLockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageLockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageLockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageLockedError.to_dict()) == True
        assert target.checksum == self.systemStockageLockedError.checksum
