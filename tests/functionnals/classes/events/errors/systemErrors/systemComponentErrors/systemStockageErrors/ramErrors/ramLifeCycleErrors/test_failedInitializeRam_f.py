"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedInitializeRam import *

class Test_failedInitializeRam_f(unittest.TestCase):
    """
        functional testing class of the FailedInitializeRam

            attribute:
                failedInitializeRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedInitializeRam(self, readOnly: bool = False):
        return FailedInitializeRam(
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
            eventType="failedInitializeRam",
            event="failed initialize ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeRam",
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
            self.failedInitializeRam = self.build_failedInitializeRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedInitializeRam.set_target_from_instance(source) == True
        assert self.failedInitializeRam.targetId == 55
        assert self.failedInitializeRam.targetClassUuid == source.uuid
        assert self.failedInitializeRam.targetComponentName == source.componentName
        assert self.failedInitializeRam.targetComponentType == source.componentType
        assert self.failedInitializeRam.targetSystemId == source.systemId
        assert self.failedInitializeRam.targetFolderPath == ""
        assert self.failedInitializeRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInitializeRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInitializeRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedInitializeRam.treat() == True
        assert self.failedInitializeRam.processed == True
        assert self.failedInitializeRam.untreat() == True
        assert self.failedInitializeRam.processed == False

        assert self.failedInitializeRam.lock() == True
        assert self.failedInitializeRam.set_target_from_instance(source) == False
        assert self.failedInitializeRam.update({"targetId": 1}) == False
        assert self.failedInitializeRam.unlock() == True
        assert self.failedInitializeRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedInitializeRam
        except FailedInitializeRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleError):
            raise self.failedInitializeRam
        with self.assertRaises(RamError):
            raise self.failedInitializeRam
        with self.assertRaises(RamEvent):
            raise self.failedInitializeRam
        with self.assertRaises(FailedInitializeSystemStockage):
            raise self.failedInitializeRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedInitializeRam
        with self.assertRaises(SystemStockageError):
            raise self.failedInitializeRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedInitializeRam
        with self.assertRaises(FailedInitializeFolder):
            raise self.failedInitializeRam
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedInitializeRam
        with self.assertRaises(FolderError):
            raise self.failedInitializeRam
        with self.assertRaises(FolderEvent):
            raise self.failedInitializeRam
        with self.assertRaises(FailedInitializeSystemComponent):
            raise self.failedInitializeRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedInitializeRam
        with self.assertRaises(SystemComponentError):
            raise self.failedInitializeRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedInitializeRam
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedInitializeRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedInitializeRam
        with self.assertRaises(ClassError):
            raise self.failedInitializeRam
        with self.assertRaises(ClassEvent):
            raise self.failedInitializeRam
        with self.assertRaises(Error):
            raise self.failedInitializeRam
        with self.assertRaises(Event):
            raise self.failedInitializeRam
        with self.assertRaises(Exception):
            raise self.failedInitializeRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedInitializeRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedInitializeRam.__init_from_bytes__(received.to_bytes())
                received = FailedInitializeRam.__init_from_json__(received.to_json())

        assert received == self.failedInitializeRam
        assert received.checksum == self.failedInitializeRam.checksum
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

        target = FailedInitializeRam(readOnly=False)
        assert target.from_bytes(self.failedInitializeRam.to_bytes()) == True
        assert target == self.failedInitializeRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedInitializeRam.to_dict()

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
            alteredFailedInitializeRam = FailedInitializeRam(readOnly=False)
            assert alteredFailedInitializeRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedInitializeRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedInitializeRam.clone(readOnly=False)
        assert clone != self.failedInitializeRam

        clone._uuid = self.failedInitializeRam.uuid
        clone._instantiationDatetime = self.failedInitializeRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedInitializeRam.lastModificationDatetime
        assert clone == self.failedInitializeRam
        assert self.failedInitializeRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedInitializeRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedInitializeRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedInitializeRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedInitializeRam.to_dict()) == True
        assert target.checksum == self.failedInitializeRam.checksum
