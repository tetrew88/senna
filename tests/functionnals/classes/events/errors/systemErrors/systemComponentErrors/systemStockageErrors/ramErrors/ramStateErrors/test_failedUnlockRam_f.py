"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedUnlockRam import *

class Test_failedUnlockRam_f(unittest.TestCase):
    """
        functional testing class of the FailedUnlockRam

            attribute:
                failedUnlockRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnlockRam(self, readOnly: bool = False):
        return FailedUnlockRam(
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
            eventType="failedUnlockRam",
            event="failed unlock ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockRam",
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
            self.failedUnlockRam = self.build_failedUnlockRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnlockRam.set_target_from_instance(source) == True
        assert self.failedUnlockRam.targetId == 55
        assert self.failedUnlockRam.targetClassUuid == source.uuid
        assert self.failedUnlockRam.targetComponentName == source.componentName
        assert self.failedUnlockRam.targetComponentType == source.componentType
        assert self.failedUnlockRam.targetSystemId == source.systemId
        assert self.failedUnlockRam.targetFolderPath == ""
        assert self.failedUnlockRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnlockRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnlockRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUnlockRam.treat() == True
        assert self.failedUnlockRam.processed == True
        assert self.failedUnlockRam.untreat() == True
        assert self.failedUnlockRam.processed == False

        assert self.failedUnlockRam.lock() == True
        assert self.failedUnlockRam.set_target_from_instance(source) == False
        assert self.failedUnlockRam.update({"targetId": 1}) == False
        assert self.failedUnlockRam.unlock() == True
        assert self.failedUnlockRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnlockRam
        except FailedUnlockRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.failedUnlockRam
        with self.assertRaises(RamError):
            raise self.failedUnlockRam
        with self.assertRaises(RamEvent):
            raise self.failedUnlockRam
        with self.assertRaises(FailedUnlockSystemStockage):
            raise self.failedUnlockRam
        with self.assertRaises(SystemStockageStateError):
            raise self.failedUnlockRam
        with self.assertRaises(SystemStockageError):
            raise self.failedUnlockRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUnlockRam
        with self.assertRaises(FailedUnlockFolder):
            raise self.failedUnlockRam
        with self.assertRaises(FolderStateError):
            raise self.failedUnlockRam
        with self.assertRaises(FolderError):
            raise self.failedUnlockRam
        with self.assertRaises(FolderEvent):
            raise self.failedUnlockRam
        with self.assertRaises(FailedUnlockSystemComponent):
            raise self.failedUnlockRam
        with self.assertRaises(SystemComponentStateError):
            raise self.failedUnlockRam
        with self.assertRaises(SystemComponentError):
            raise self.failedUnlockRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnlockRam
        with self.assertRaises(ClassStateError):
            raise self.failedUnlockRam
        with self.assertRaises(ClassStateEvent):
            raise self.failedUnlockRam
        with self.assertRaises(ClassError):
            raise self.failedUnlockRam
        with self.assertRaises(ClassEvent):
            raise self.failedUnlockRam
        with self.assertRaises(Error):
            raise self.failedUnlockRam
        with self.assertRaises(Event):
            raise self.failedUnlockRam
        with self.assertRaises(Exception):
            raise self.failedUnlockRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnlockRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnlockRam.__init_from_bytes__(received.to_bytes())
                received = FailedUnlockRam.__init_from_json__(received.to_json())

        assert received == self.failedUnlockRam
        assert received.checksum == self.failedUnlockRam.checksum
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

        target = FailedUnlockRam(readOnly=False)
        assert target.from_bytes(self.failedUnlockRam.to_bytes()) == True
        assert target == self.failedUnlockRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnlockRam.to_dict()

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
            alteredFailedUnlockRam = FailedUnlockRam(readOnly=False)
            assert alteredFailedUnlockRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnlockRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnlockRam.clone(readOnly=False)
        assert clone != self.failedUnlockRam

        clone._uuid = self.failedUnlockRam.uuid
        clone._instantiationDatetime = self.failedUnlockRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnlockRam.lastModificationDatetime
        assert clone == self.failedUnlockRam
        assert self.failedUnlockRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnlockRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnlockRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnlockRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnlockRam.to_dict()) == True
        assert target.checksum == self.failedUnlockRam.checksum
