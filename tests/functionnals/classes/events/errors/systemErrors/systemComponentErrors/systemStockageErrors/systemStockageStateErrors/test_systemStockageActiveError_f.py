"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageActiveError import *

class Test_systemStockageActiveError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageActiveError

            attribute:
                systemStockageActiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageActiveError(self, readOnly: bool = False):
        return SystemStockageActiveError(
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
            eventType="systemStockageActiveError",
            event="system stockage active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageActiveError",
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
            self.systemStockageActiveError = self.build_systemStockageActiveError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageActiveError.set_target_from_instance(source) == True
        assert self.systemStockageActiveError.targetId == 55
        assert self.systemStockageActiveError.targetClassUuid == source.uuid
        assert self.systemStockageActiveError.targetComponentName == source.componentName
        assert self.systemStockageActiveError.targetComponentType == source.componentType
        assert self.systemStockageActiveError.targetSystemId == source.systemId
        assert self.systemStockageActiveError.targetFolderPath == source.folderPath
        assert self.systemStockageActiveError.targetFolderName == source.folderName
        assert self.systemStockageActiveError.targetFolderSize == source.folderSize
        assert self.systemStockageActiveError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageActiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageActiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageActiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageActiveError.treat() == True
        assert self.systemStockageActiveError.processed == True
        assert self.systemStockageActiveError.untreat() == True
        assert self.systemStockageActiveError.processed == False

        assert self.systemStockageActiveError.lock() == True
        assert self.systemStockageActiveError.set_target_from_instance(source) == False
        assert self.systemStockageActiveError.update({"targetId": 1}) == False
        assert self.systemStockageActiveError.unlock() == True
        assert self.systemStockageActiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageActiveError
        except SystemStockageActiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.systemStockageActiveError
        with self.assertRaises(SystemStockageError):
            raise self.systemStockageActiveError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageActiveError
        with self.assertRaises(FolderActiveError):
            raise self.systemStockageActiveError
        with self.assertRaises(FolderStateError):
            raise self.systemStockageActiveError
        with self.assertRaises(FolderError):
            raise self.systemStockageActiveError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageActiveError
        with self.assertRaises(SystemComponentActiveError):
            raise self.systemStockageActiveError
        with self.assertRaises(SystemComponentStateError):
            raise self.systemStockageActiveError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageActiveError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageActiveError
        with self.assertRaises(ClassStateError):
            raise self.systemStockageActiveError
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageActiveError
        with self.assertRaises(ClassError):
            raise self.systemStockageActiveError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageActiveError
        with self.assertRaises(Error):
            raise self.systemStockageActiveError
        with self.assertRaises(Event):
            raise self.systemStockageActiveError
        with self.assertRaises(Exception):
            raise self.systemStockageActiveError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageActiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageActiveError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageActiveError.__init_from_json__(received.to_json())

        assert received == self.systemStockageActiveError
        assert received.checksum == self.systemStockageActiveError.checksum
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

        target = SystemStockageActiveError(readOnly=False)
        assert target.from_bytes(self.systemStockageActiveError.to_bytes()) == True
        assert target == self.systemStockageActiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageActiveError.to_dict()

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
            alteredSystemStockageActiveError = SystemStockageActiveError(readOnly=False)
            assert alteredSystemStockageActiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageActiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageActiveError.clone(readOnly=False)
        assert clone != self.systemStockageActiveError

        clone._uuid = self.systemStockageActiveError.uuid
        clone._instantiationDatetime = self.systemStockageActiveError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageActiveError.lastModificationDatetime
        assert clone == self.systemStockageActiveError
        assert self.systemStockageActiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageActiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageActiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageActiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageActiveError.to_dict()) == True
        assert target.checksum == self.systemStockageActiveError.checksum
