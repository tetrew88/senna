"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamIdentity import *

class Test_failedUpdateRamIdentity_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamIdentity

            attribute:
                failedUpdateRamIdentity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateRamIdentity(self, readOnly: bool = False):
        return FailedUpdateRamIdentity(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="failedUpdateRamIdentity",
            event="failed update ram identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamIdentity",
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
            self.failedUpdateRamIdentity = self.build_failedUpdateRamIdentity()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateRamIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateRamIdentity.targetId == 55
        assert self.failedUpdateRamIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateRamIdentity.targetComponentName == source.componentName
        assert self.failedUpdateRamIdentity.targetComponentType == source.componentType
        assert self.failedUpdateRamIdentity.targetSystemId == source.systemId
        assert self.failedUpdateRamIdentity.targetFolderPath == ""
        assert self.failedUpdateRamIdentity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamIdentity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamIdentity.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateRamIdentity.treat() == True
        assert self.failedUpdateRamIdentity.processed == True
        assert self.failedUpdateRamIdentity.untreat() == True
        assert self.failedUpdateRamIdentity.processed == False

        assert self.failedUpdateRamIdentity.lock() == True
        assert self.failedUpdateRamIdentity.set_target_from_instance(source) == False
        assert self.failedUpdateRamIdentity.update({"targetId": 1}) == False
        assert self.failedUpdateRamIdentity.unlock() == True
        assert self.failedUpdateRamIdentity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateRamIdentity
        except FailedUpdateRamIdentity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamMetadataError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(RamError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(RamEvent):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(FailedUpdateSystemStockageIdentity):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(SystemStockageMetadataError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(FailedUpdateFolderIdentity):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(FolderMetadataError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(FolderError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(ClassError):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(Error):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(Event):
            raise self.failedUpdateRamIdentity
        with self.assertRaises(Exception):
            raise self.failedUpdateRamIdentity

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateRamIdentity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateRamIdentity.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateRamIdentity.__init_from_json__(received.to_json())

        assert received == self.failedUpdateRamIdentity
        assert received.checksum == self.failedUpdateRamIdentity.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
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

        target = FailedUpdateRamIdentity(readOnly=False)
        assert target.from_bytes(self.failedUpdateRamIdentity.to_bytes()) == True
        assert target == self.failedUpdateRamIdentity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateRamIdentity.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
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
            alteredFailedUpdateRamIdentity = FailedUpdateRamIdentity(readOnly=False)
            assert alteredFailedUpdateRamIdentity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateRamIdentity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateRamIdentity.clone(readOnly=False)
        assert clone != self.failedUpdateRamIdentity

        clone._uuid = self.failedUpdateRamIdentity.uuid
        clone._instantiationDatetime = self.failedUpdateRamIdentity.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateRamIdentity.lastModificationDatetime
        assert clone == self.failedUpdateRamIdentity
        assert self.failedUpdateRamIdentity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateRamIdentity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateRamIdentity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateRamIdentity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateRamIdentity.to_dict()) == True
        assert target.checksum == self.failedUpdateRamIdentity.checksum
