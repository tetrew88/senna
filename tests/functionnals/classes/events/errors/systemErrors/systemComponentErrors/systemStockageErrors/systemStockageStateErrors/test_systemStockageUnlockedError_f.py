"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageUnlockedError import *

class Test_systemStockageUnlockedError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageUnlockedError

            attribute:
                systemStockageUnlockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageUnlockedError(self, readOnly: bool = False):
        return SystemStockageUnlockedError(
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
            eventType="systemStockageUnlockedError",
            event="system stockage unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageUnlockedError",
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
            self.systemStockageUnlockedError = self.build_systemStockageUnlockedError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageUnlockedError.set_target_from_instance(source) == True
        assert self.systemStockageUnlockedError.targetId == 55
        assert self.systemStockageUnlockedError.targetClassUuid == source.uuid
        assert self.systemStockageUnlockedError.targetComponentName == source.componentName
        assert self.systemStockageUnlockedError.targetComponentType == source.componentType
        assert self.systemStockageUnlockedError.targetSystemId == source.systemId
        assert self.systemStockageUnlockedError.targetFolderPath == source.folderPath
        assert self.systemStockageUnlockedError.targetFolderName == source.folderName
        assert self.systemStockageUnlockedError.targetFolderSize == source.folderSize
        assert self.systemStockageUnlockedError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnlockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnlockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnlockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageUnlockedError.treat() == True
        assert self.systemStockageUnlockedError.processed == True
        assert self.systemStockageUnlockedError.untreat() == True
        assert self.systemStockageUnlockedError.processed == False

        assert self.systemStockageUnlockedError.lock() == True
        assert self.systemStockageUnlockedError.set_target_from_instance(source) == False
        assert self.systemStockageUnlockedError.update({"targetId": 1}) == False
        assert self.systemStockageUnlockedError.unlock() == True
        assert self.systemStockageUnlockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageUnlockedError
        except SystemStockageUnlockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(SystemStockageError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageUnlockedError
        with self.assertRaises(FolderUnlockedError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(FolderStateError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(FolderError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageUnlockedError
        with self.assertRaises(SystemComponentUnlockedError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageUnlockedError
        with self.assertRaises(ClassStateError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageUnlockedError
        with self.assertRaises(ClassError):
            raise self.systemStockageUnlockedError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageUnlockedError
        with self.assertRaises(Error):
            raise self.systemStockageUnlockedError
        with self.assertRaises(Event):
            raise self.systemStockageUnlockedError
        with self.assertRaises(Exception):
            raise self.systemStockageUnlockedError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageUnlockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageUnlockedError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageUnlockedError.__init_from_json__(received.to_json())

        assert received == self.systemStockageUnlockedError
        assert received.checksum == self.systemStockageUnlockedError.checksum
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

        target = SystemStockageUnlockedError(readOnly=False)
        assert target.from_bytes(self.systemStockageUnlockedError.to_bytes()) == True
        assert target == self.systemStockageUnlockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageUnlockedError.to_dict()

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
            alteredSystemStockageUnlockedError = SystemStockageUnlockedError(readOnly=False)
            assert alteredSystemStockageUnlockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageUnlockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageUnlockedError.clone(readOnly=False)
        assert clone != self.systemStockageUnlockedError

        clone._uuid = self.systemStockageUnlockedError.uuid
        clone._instantiationDatetime = self.systemStockageUnlockedError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageUnlockedError.lastModificationDatetime
        assert clone == self.systemStockageUnlockedError
        assert self.systemStockageUnlockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageUnlockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageUnlockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageUnlockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageUnlockedError.to_dict()) == True
        assert target.checksum == self.systemStockageUnlockedError.checksum
