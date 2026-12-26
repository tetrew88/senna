"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramDisabled import *

class Test_ramDisabled_f(unittest.TestCase):
    """
        functional testing class of the RamDisabled

            attribute:
                ramDisabled: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramDisabled(self, readOnly: bool = False):
        return RamDisabled(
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
            eventType="ramDisabled",
            event="ram disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamDisabled",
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
            self.ramDisabled = self.build_ramDisabled()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramDisabled.set_target_from_instance(source) == True
        assert self.ramDisabled.targetId == 55
        assert self.ramDisabled.targetClassUuid == source.uuid
        assert self.ramDisabled.targetComponentName == source.componentName
        assert self.ramDisabled.targetComponentType == source.componentType
        assert self.ramDisabled.targetSystemId == source.systemId
        assert self.ramDisabled.targetFolderPath == ""
        assert self.ramDisabled.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramDisabled.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramDisabled.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramDisabled.treat() == True
        assert self.ramDisabled.processed == True
        assert self.ramDisabled.untreat() == True
        assert self.ramDisabled.processed == False

        assert self.ramDisabled.lock() == True
        assert self.ramDisabled.set_target_from_instance(source) == False
        assert self.ramDisabled.update({"targetId": 1}) == False
        assert self.ramDisabled.unlock() == True
        assert self.ramDisabled.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramDisabled
        except RamDisabled as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateChanged):
            raise self.ramDisabled
        with self.assertRaises(RamStateEvent):
            raise self.ramDisabled
        with self.assertRaises(RamEvent):
            raise self.ramDisabled
        with self.assertRaises(SystemStockageDisabled):
            raise self.ramDisabled
        with self.assertRaises(SystemStockageStateChanged):
            raise self.ramDisabled
        with self.assertRaises(SystemStockageStateEvent):
            raise self.ramDisabled
        with self.assertRaises(SystemStockageEvent):
            raise self.ramDisabled
        with self.assertRaises(FolderDisabled):
            raise self.ramDisabled
        with self.assertRaises(FolderStateChanged):
            raise self.ramDisabled
        with self.assertRaises(FolderStateEvent):
            raise self.ramDisabled
        with self.assertRaises(FolderEvent):
            raise self.ramDisabled
        with self.assertRaises(SystemComponentDisabled):
            raise self.ramDisabled
        with self.assertRaises(SystemComponentStateChanged):
            raise self.ramDisabled
        with self.assertRaises(SystemComponentStateEvent):
            raise self.ramDisabled
        with self.assertRaises(SystemComponentEvent):
            raise self.ramDisabled
        with self.assertRaises(ClassStateEvent):
            raise self.ramDisabled
        with self.assertRaises(ClassEvent):
            raise self.ramDisabled
        with self.assertRaises(Event):
            raise self.ramDisabled
        with self.assertRaises(Exception):
            raise self.ramDisabled

    def test_scenario_serialization_pipeline(self):
        received = self.ramDisabled

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamDisabled.__init_from_bytes__(received.to_bytes())
                received = RamDisabled.__init_from_json__(received.to_json())

        assert received == self.ramDisabled
        assert received.checksum == self.ramDisabled.checksum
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

        target = RamDisabled(readOnly=False)
        assert target.from_bytes(self.ramDisabled.to_bytes()) == True
        assert target == self.ramDisabled

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramDisabled.to_dict()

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
            alteredRamDisabled = RamDisabled(readOnly=False)
            assert alteredRamDisabled.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamDisabled.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramDisabled.clone(readOnly=False)
        assert clone != self.ramDisabled

        clone._uuid = self.ramDisabled.uuid
        clone._instantiationDatetime = self.ramDisabled.instantiationDatetime
        clone._lastModificationDatetime = self.ramDisabled.lastModificationDatetime
        assert clone == self.ramDisabled
        assert self.ramDisabled.diff(clone) == {}

        clone.targetId = 88
        assert self.ramDisabled.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamDisabled(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramDisabled.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramDisabled.to_dict()) == True
        assert target.checksum == self.ramDisabled.checksum
