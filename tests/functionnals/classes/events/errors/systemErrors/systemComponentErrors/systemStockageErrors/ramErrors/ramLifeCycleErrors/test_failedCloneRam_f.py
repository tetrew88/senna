"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCloneRam import *

class Test_failedCloneRam_f(unittest.TestCase):
    """
        functional testing class of the FailedCloneRam

            attribute:
                failedCloneRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCloneRam(self, readOnly: bool = False):
        return FailedCloneRam(
            id=1,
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
            eventType="failedCloneRam",
            event="failed clone ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneRam",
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
            self.failedCloneRam = self.build_failedCloneRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCloneRam.set_target_from_instance(source) == True
        assert self.failedCloneRam.targetId == 55
        assert self.failedCloneRam.targetClassUuid == source.uuid
        assert self.failedCloneRam.targetComponentName == source.componentName
        assert self.failedCloneRam.targetComponentType == source.componentType
        assert self.failedCloneRam.targetSystemId == source.systemId
        assert self.failedCloneRam.targetFolderPath == ""
        assert self.failedCloneRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCloneRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCloneRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedCloneRam.treat() == True
        assert self.failedCloneRam.processed == True
        assert self.failedCloneRam.untreat() == True
        assert self.failedCloneRam.processed == False

        assert self.failedCloneRam.lock() == True
        assert self.failedCloneRam.set_target_from_instance(source) == False
        assert self.failedCloneRam.update({"targetId": 1}) == False
        assert self.failedCloneRam.unlock() == True
        assert self.failedCloneRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCloneRam
        except FailedCloneRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleError):
            raise self.failedCloneRam
        with self.assertRaises(RamError):
            raise self.failedCloneRam
        with self.assertRaises(RamEvent):
            raise self.failedCloneRam
        with self.assertRaises(FailedCloneSystemStockage):
            raise self.failedCloneRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedCloneRam
        with self.assertRaises(SystemStockageError):
            raise self.failedCloneRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedCloneRam
        with self.assertRaises(FailedCloneFolder):
            raise self.failedCloneRam
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedCloneRam
        with self.assertRaises(FolderError):
            raise self.failedCloneRam
        with self.assertRaises(FolderEvent):
            raise self.failedCloneRam
        with self.assertRaises(FailedCloneSystemComponent):
            raise self.failedCloneRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedCloneRam
        with self.assertRaises(SystemComponentError):
            raise self.failedCloneRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCloneRam
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedCloneRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedCloneRam
        with self.assertRaises(ClassError):
            raise self.failedCloneRam
        with self.assertRaises(ClassEvent):
            raise self.failedCloneRam
        with self.assertRaises(Error):
            raise self.failedCloneRam
        with self.assertRaises(Event):
            raise self.failedCloneRam
        with self.assertRaises(Exception):
            raise self.failedCloneRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedCloneRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCloneRam.__init_from_bytes__(received.to_bytes())
                received = FailedCloneRam.__init_from_json__(received.to_json())

        assert received == self.failedCloneRam
        assert received.checksum == self.failedCloneRam.checksum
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

        target = FailedCloneRam(readOnly=False)
        assert target.from_bytes(self.failedCloneRam.to_bytes()) == True
        assert target == self.failedCloneRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCloneRam.to_dict()

        for key, alteredValue in [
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
            alteredFailedCloneRam = FailedCloneRam(readOnly=False)
            assert alteredFailedCloneRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCloneRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCloneRam.clone(readOnly=False)
        assert clone != self.failedCloneRam

        clone._uuid = self.failedCloneRam.uuid
        clone._instantiationDatetime = self.failedCloneRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedCloneRam.lastModificationDatetime
        assert clone == self.failedCloneRam
        assert self.failedCloneRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCloneRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCloneRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCloneRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCloneRam.to_dict()) == True
        assert target.checksum == self.failedCloneRam.checksum
