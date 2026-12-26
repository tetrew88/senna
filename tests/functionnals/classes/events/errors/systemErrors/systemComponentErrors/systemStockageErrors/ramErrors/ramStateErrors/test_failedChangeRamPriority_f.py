"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamPriority import *

class Test_failedChangeRamPriority_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeRamPriority

            attribute:
                failedChangeRamPriority: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeRamPriority(self, readOnly: bool = False):
        return FailedChangeRamPriority(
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
            eventType="failedChangeRamPriority",
            event="failed change ram priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeRamPriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeRamPriority",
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
            self.failedChangeRamPriority = self.build_failedChangeRamPriority()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeRamPriority.set_target_from_instance(source) == True
        assert self.failedChangeRamPriority.targetId == 55
        assert self.failedChangeRamPriority.targetClassUuid == source.uuid
        assert self.failedChangeRamPriority.targetComponentName == source.componentName
        assert self.failedChangeRamPriority.targetComponentType == source.componentType
        assert self.failedChangeRamPriority.targetSystemId == source.systemId
        assert self.failedChangeRamPriority.targetFolderPath == ""
        assert self.failedChangeRamPriority.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeRamPriority.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeRamPriority.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedChangeRamPriority.treat() == True
        assert self.failedChangeRamPriority.processed == True
        assert self.failedChangeRamPriority.untreat() == True
        assert self.failedChangeRamPriority.processed == False

        assert self.failedChangeRamPriority.lock() == True
        assert self.failedChangeRamPriority.set_target_from_instance(source) == False
        assert self.failedChangeRamPriority.update({"targetId": 1}) == False
        assert self.failedChangeRamPriority.unlock() == True
        assert self.failedChangeRamPriority.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeRamPriority
        except FailedChangeRamPriority as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.failedChangeRamPriority
        with self.assertRaises(RamError):
            raise self.failedChangeRamPriority
        with self.assertRaises(RamEvent):
            raise self.failedChangeRamPriority
        with self.assertRaises(FailedChangeSystemStockagePriority):
            raise self.failedChangeRamPriority
        with self.assertRaises(SystemStockageStateError):
            raise self.failedChangeRamPriority
        with self.assertRaises(SystemStockageError):
            raise self.failedChangeRamPriority
        with self.assertRaises(SystemStockageEvent):
            raise self.failedChangeRamPriority
        with self.assertRaises(FailedChangeFolderPriority):
            raise self.failedChangeRamPriority
        with self.assertRaises(FolderStateError):
            raise self.failedChangeRamPriority
        with self.assertRaises(FolderError):
            raise self.failedChangeRamPriority
        with self.assertRaises(FolderEvent):
            raise self.failedChangeRamPriority
        with self.assertRaises(FailedChangeSystemComponentPriority):
            raise self.failedChangeRamPriority
        with self.assertRaises(SystemComponentStateError):
            raise self.failedChangeRamPriority
        with self.assertRaises(SystemComponentError):
            raise self.failedChangeRamPriority
        with self.assertRaises(SystemComponentEvent):
            raise self.failedChangeRamPriority
        with self.assertRaises(ClassStateError):
            raise self.failedChangeRamPriority
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeRamPriority
        with self.assertRaises(ClassError):
            raise self.failedChangeRamPriority
        with self.assertRaises(ClassEvent):
            raise self.failedChangeRamPriority
        with self.assertRaises(Error):
            raise self.failedChangeRamPriority
        with self.assertRaises(Event):
            raise self.failedChangeRamPriority
        with self.assertRaises(Exception):
            raise self.failedChangeRamPriority

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeRamPriority

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeRamPriority.__init_from_bytes__(received.to_bytes())
                received = FailedChangeRamPriority.__init_from_json__(received.to_json())

        assert received == self.failedChangeRamPriority
        assert received.checksum == self.failedChangeRamPriority.checksum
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

        target = FailedChangeRamPriority(readOnly=False)
        assert target.from_bytes(self.failedChangeRamPriority.to_bytes()) == True
        assert target == self.failedChangeRamPriority

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeRamPriority.to_dict()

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
            alteredFailedChangeRamPriority = FailedChangeRamPriority(readOnly=False)
            assert alteredFailedChangeRamPriority.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeRamPriority.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeRamPriority.clone(readOnly=False)
        assert clone != self.failedChangeRamPriority

        clone._uuid = self.failedChangeRamPriority.uuid
        clone._instantiationDatetime = self.failedChangeRamPriority.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeRamPriority.lastModificationDatetime
        assert clone == self.failedChangeRamPriority
        assert self.failedChangeRamPriority.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeRamPriority.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeRamPriority(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeRamPriority.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeRamPriority.to_dict()) == True
        assert target.checksum == self.failedChangeRamPriority.checksum
