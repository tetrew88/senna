"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageInactiveError import *

class Test_systemStockageInactiveError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageInactiveError

            attribute:
                systemStockageInactiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageInactiveError(self, readOnly: bool = False):
        return SystemStockageInactiveError(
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
            eventType="systemStockageInactiveError",
            event="system stockage inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageInactiveError",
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
            self.systemStockageInactiveError = self.build_systemStockageInactiveError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageInactiveError.set_target_from_instance(source) == True
        assert self.systemStockageInactiveError.targetId == 55
        assert self.systemStockageInactiveError.targetClassUuid == source.uuid
        assert self.systemStockageInactiveError.targetComponentName == source.componentName
        assert self.systemStockageInactiveError.targetComponentType == source.componentType
        assert self.systemStockageInactiveError.targetSystemId == source.systemId
        assert self.systemStockageInactiveError.targetFolderPath == source.folderPath
        assert self.systemStockageInactiveError.targetFolderName == source.folderName
        assert self.systemStockageInactiveError.targetFolderSize == source.folderSize
        assert self.systemStockageInactiveError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInactiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInactiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInactiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageInactiveError.treat() == True
        assert self.systemStockageInactiveError.processed == True
        assert self.systemStockageInactiveError.untreat() == True
        assert self.systemStockageInactiveError.processed == False

        assert self.systemStockageInactiveError.lock() == True
        assert self.systemStockageInactiveError.set_target_from_instance(source) == False
        assert self.systemStockageInactiveError.update({"targetId": 1}) == False
        assert self.systemStockageInactiveError.unlock() == True
        assert self.systemStockageInactiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageInactiveError
        except SystemStockageInactiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.systemStockageInactiveError
        with self.assertRaises(SystemStockageError):
            raise self.systemStockageInactiveError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageInactiveError
        with self.assertRaises(FolderInactiveError):
            raise self.systemStockageInactiveError
        with self.assertRaises(FolderStateError):
            raise self.systemStockageInactiveError
        with self.assertRaises(FolderError):
            raise self.systemStockageInactiveError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageInactiveError
        with self.assertRaises(SystemComponentInactiveError):
            raise self.systemStockageInactiveError
        with self.assertRaises(SystemComponentStateError):
            raise self.systemStockageInactiveError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageInactiveError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageInactiveError
        with self.assertRaises(ClassStateError):
            raise self.systemStockageInactiveError
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageInactiveError
        with self.assertRaises(ClassError):
            raise self.systemStockageInactiveError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageInactiveError
        with self.assertRaises(Error):
            raise self.systemStockageInactiveError
        with self.assertRaises(Event):
            raise self.systemStockageInactiveError
        with self.assertRaises(Exception):
            raise self.systemStockageInactiveError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageInactiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageInactiveError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageInactiveError.__init_from_json__(received.to_json())

        assert received == self.systemStockageInactiveError
        assert received.checksum == self.systemStockageInactiveError.checksum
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

        target = SystemStockageInactiveError(readOnly=False)
        assert target.from_bytes(self.systemStockageInactiveError.to_bytes()) == True
        assert target == self.systemStockageInactiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageInactiveError.to_dict()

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
            alteredSystemStockageInactiveError = SystemStockageInactiveError(readOnly=False)
            assert alteredSystemStockageInactiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageInactiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageInactiveError.clone(readOnly=False)
        assert clone != self.systemStockageInactiveError

        clone._uuid = self.systemStockageInactiveError.uuid
        clone._instantiationDatetime = self.systemStockageInactiveError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageInactiveError.lastModificationDatetime
        assert clone == self.systemStockageInactiveError
        assert self.systemStockageInactiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageInactiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageInactiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageInactiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageInactiveError.to_dict()) == True
        assert target.checksum == self.systemStockageInactiveError.checksum
