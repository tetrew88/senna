"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramDescriptionUpdated import *

class Test_ramDescriptionUpdated_f(unittest.TestCase):
    """
        functional testing class of the RamDescriptionUpdated

            attribute:
                ramDescriptionUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramDescriptionUpdated(self, readOnly: bool = False):
        return RamDescriptionUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="ramDescriptionUpdated",
            event="ram description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamDescriptionUpdated",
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
            self.ramDescriptionUpdated = self.build_ramDescriptionUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramDescriptionUpdated.set_target_from_instance(source) == True
        assert self.ramDescriptionUpdated.targetId == 55
        assert self.ramDescriptionUpdated.targetClassUuid == source.uuid
        assert self.ramDescriptionUpdated.targetComponentName == source.componentName
        assert self.ramDescriptionUpdated.targetComponentType == source.componentType
        assert self.ramDescriptionUpdated.targetSystemId == source.systemId
        assert self.ramDescriptionUpdated.targetFolderPath == ""
        assert self.ramDescriptionUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramDescriptionUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramDescriptionUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramDescriptionUpdated.treat() == True
        assert self.ramDescriptionUpdated.processed == True
        assert self.ramDescriptionUpdated.untreat() == True
        assert self.ramDescriptionUpdated.processed == False

        assert self.ramDescriptionUpdated.lock() == True
        assert self.ramDescriptionUpdated.set_target_from_instance(source) == False
        assert self.ramDescriptionUpdated.update({"targetId": 1}) == False
        assert self.ramDescriptionUpdated.unlock() == True
        assert self.ramDescriptionUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramDescriptionUpdated
        except RamDescriptionUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamMetadataEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(RamEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(SystemStockageDescriptionUpdated):
            raise self.ramDescriptionUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(SystemStockageEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(FolderDescriptionUpdated):
            raise self.ramDescriptionUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(FolderEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise self.ramDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise self.ramDescriptionUpdated
        with self.assertRaises(Event):
            raise self.ramDescriptionUpdated
        with self.assertRaises(Exception):
            raise self.ramDescriptionUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.ramDescriptionUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamDescriptionUpdated.__init_from_bytes__(received.to_bytes())
                received = RamDescriptionUpdated.__init_from_json__(received.to_json())

        assert received == self.ramDescriptionUpdated
        assert received.checksum == self.ramDescriptionUpdated.checksum
        assert received.modifiedKeys == ["description"]
        assert received.metadataField == "description"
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

        target = RamDescriptionUpdated(readOnly=False)
        assert target.from_bytes(self.ramDescriptionUpdated.to_bytes()) == True
        assert target == self.ramDescriptionUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramDescriptionUpdated.to_dict()

        for key, alteredValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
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
            alteredRamDescriptionUpdated = RamDescriptionUpdated(readOnly=False)
            assert alteredRamDescriptionUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamDescriptionUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramDescriptionUpdated.clone(readOnly=False)
        assert clone != self.ramDescriptionUpdated

        clone._uuid = self.ramDescriptionUpdated.uuid
        clone._instantiationDatetime = self.ramDescriptionUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.ramDescriptionUpdated.lastModificationDatetime
        assert clone == self.ramDescriptionUpdated
        assert self.ramDescriptionUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.ramDescriptionUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamDescriptionUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramDescriptionUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramDescriptionUpdated.to_dict()) == True
        assert target.checksum == self.ramDescriptionUpdated.checksum
