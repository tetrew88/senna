"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedActivateRam import *

class Test_failedActivateRam_f(unittest.TestCase):
    """
        functional testing class of the FailedActivateRam

            attribute:
                failedActivateRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedActivateRam(self, readOnly: bool = False):
        return FailedActivateRam(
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
            eventType="failedActivateRam",
            event="failed activate ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateRam",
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
            self.failedActivateRam = self.build_failedActivateRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedActivateRam.set_target_from_instance(source) == True
        assert self.failedActivateRam.targetId == 55
        assert self.failedActivateRam.targetClassUuid == source.uuid
        assert self.failedActivateRam.targetComponentName == source.componentName
        assert self.failedActivateRam.targetComponentType == source.componentType
        assert self.failedActivateRam.targetSystemId == source.systemId
        assert self.failedActivateRam.targetFolderPath == ""
        assert self.failedActivateRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedActivateRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedActivateRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedActivateRam.treat() == True
        assert self.failedActivateRam.processed == True
        assert self.failedActivateRam.untreat() == True
        assert self.failedActivateRam.processed == False

        assert self.failedActivateRam.lock() == True
        assert self.failedActivateRam.set_target_from_instance(source) == False
        assert self.failedActivateRam.update({"targetId": 1}) == False
        assert self.failedActivateRam.unlock() == True
        assert self.failedActivateRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedActivateRam
        except FailedActivateRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.failedActivateRam
        with self.assertRaises(RamError):
            raise self.failedActivateRam
        with self.assertRaises(RamEvent):
            raise self.failedActivateRam
        with self.assertRaises(FailedActivateSystemStockage):
            raise self.failedActivateRam
        with self.assertRaises(SystemStockageStateError):
            raise self.failedActivateRam
        with self.assertRaises(SystemStockageError):
            raise self.failedActivateRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedActivateRam
        with self.assertRaises(FailedActivateFolder):
            raise self.failedActivateRam
        with self.assertRaises(FolderStateError):
            raise self.failedActivateRam
        with self.assertRaises(FolderError):
            raise self.failedActivateRam
        with self.assertRaises(FolderEvent):
            raise self.failedActivateRam
        with self.assertRaises(FailedActivateSystemComponent):
            raise self.failedActivateRam
        with self.assertRaises(SystemComponentStateError):
            raise self.failedActivateRam
        with self.assertRaises(SystemComponentError):
            raise self.failedActivateRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedActivateRam
        with self.assertRaises(ClassStateError):
            raise self.failedActivateRam
        with self.assertRaises(ClassStateEvent):
            raise self.failedActivateRam
        with self.assertRaises(ClassError):
            raise self.failedActivateRam
        with self.assertRaises(ClassEvent):
            raise self.failedActivateRam
        with self.assertRaises(Error):
            raise self.failedActivateRam
        with self.assertRaises(Event):
            raise self.failedActivateRam
        with self.assertRaises(Exception):
            raise self.failedActivateRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedActivateRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedActivateRam.__init_from_bytes__(received.to_bytes())
                received = FailedActivateRam.__init_from_json__(received.to_json())

        assert received == self.failedActivateRam
        assert received.checksum == self.failedActivateRam.checksum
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

        target = FailedActivateRam(readOnly=False)
        assert target.from_bytes(self.failedActivateRam.to_bytes()) == True
        assert target == self.failedActivateRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedActivateRam.to_dict()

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
            alteredFailedActivateRam = FailedActivateRam(readOnly=False)
            assert alteredFailedActivateRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedActivateRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedActivateRam.clone(readOnly=False)
        assert clone != self.failedActivateRam

        clone._uuid = self.failedActivateRam.uuid
        clone._instantiationDatetime = self.failedActivateRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedActivateRam.lastModificationDatetime
        assert clone == self.failedActivateRam
        assert self.failedActivateRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedActivateRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedActivateRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedActivateRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedActivateRam.to_dict()) == True
        assert target.checksum == self.failedActivateRam.checksum
