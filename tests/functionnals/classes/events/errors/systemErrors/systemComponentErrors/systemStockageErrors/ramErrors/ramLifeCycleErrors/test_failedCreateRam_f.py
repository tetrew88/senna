"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCreateRam import *

class Test_failedCreateRam_f(unittest.TestCase):
    """
        functional testing class of the FailedCreateRam

            attribute:
                failedCreateRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCreateRam(self, readOnly: bool = False):
        return FailedCreateRam(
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
            eventType="failedCreateRam",
            event="failed create ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCreateRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCreateRam",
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
            self.failedCreateRam = self.build_failedCreateRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCreateRam.set_target_from_instance(source) == True
        assert self.failedCreateRam.targetId == 55
        assert self.failedCreateRam.targetClassUuid == source.uuid
        assert self.failedCreateRam.targetComponentName == source.componentName
        assert self.failedCreateRam.targetComponentType == source.componentType
        assert self.failedCreateRam.targetSystemId == source.systemId
        assert self.failedCreateRam.targetFolderPath == ""
        assert self.failedCreateRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCreateRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCreateRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedCreateRam.treat() == True
        assert self.failedCreateRam.processed == True
        assert self.failedCreateRam.untreat() == True
        assert self.failedCreateRam.processed == False

        assert self.failedCreateRam.lock() == True
        assert self.failedCreateRam.set_target_from_instance(source) == False
        assert self.failedCreateRam.update({"targetId": 1}) == False
        assert self.failedCreateRam.unlock() == True
        assert self.failedCreateRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCreateRam
        except FailedCreateRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleError):
            raise self.failedCreateRam
        with self.assertRaises(RamError):
            raise self.failedCreateRam
        with self.assertRaises(RamEvent):
            raise self.failedCreateRam
        with self.assertRaises(FailedCreateSystemStockage):
            raise self.failedCreateRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedCreateRam
        with self.assertRaises(SystemStockageError):
            raise self.failedCreateRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedCreateRam
        with self.assertRaises(FailedCreateFolder):
            raise self.failedCreateRam
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedCreateRam
        with self.assertRaises(FolderError):
            raise self.failedCreateRam
        with self.assertRaises(FolderEvent):
            raise self.failedCreateRam
        with self.assertRaises(FailedCreateSystemComponent):
            raise self.failedCreateRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedCreateRam
        with self.assertRaises(SystemComponentError):
            raise self.failedCreateRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCreateRam
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedCreateRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedCreateRam
        with self.assertRaises(ClassError):
            raise self.failedCreateRam
        with self.assertRaises(ClassEvent):
            raise self.failedCreateRam
        with self.assertRaises(Error):
            raise self.failedCreateRam
        with self.assertRaises(Event):
            raise self.failedCreateRam
        with self.assertRaises(Exception):
            raise self.failedCreateRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedCreateRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCreateRam.__init_from_bytes__(received.to_bytes())
                received = FailedCreateRam.__init_from_json__(received.to_json())

        assert received == self.failedCreateRam
        assert received.checksum == self.failedCreateRam.checksum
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

        target = FailedCreateRam(readOnly=False)
        assert target.from_bytes(self.failedCreateRam.to_bytes()) == True
        assert target == self.failedCreateRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCreateRam.to_dict()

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
            alteredFailedCreateRam = FailedCreateRam(readOnly=False)
            assert alteredFailedCreateRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCreateRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCreateRam.clone(readOnly=False)
        assert clone != self.failedCreateRam

        clone._uuid = self.failedCreateRam.uuid
        clone._instantiationDatetime = self.failedCreateRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedCreateRam.lastModificationDatetime
        assert clone == self.failedCreateRam
        assert self.failedCreateRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCreateRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCreateRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCreateRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCreateRam.to_dict()) == True
        assert target.checksum == self.failedCreateRam.checksum
