"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramLocked import *

class Test_ramLocked_f(unittest.TestCase):
    """
        functional testing class of the RamLocked

            attribute:
                ramLocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramLocked(self, readOnly: bool = False):
        return RamLocked(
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
            eventType="ramLocked",
            event="ram locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamLocked",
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
            self.ramLocked = self.build_ramLocked()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramLocked.set_target_from_instance(source) == True
        assert self.ramLocked.targetId == 55
        assert self.ramLocked.targetClassUuid == source.uuid
        assert self.ramLocked.targetComponentName == source.componentName
        assert self.ramLocked.targetComponentType == source.componentType
        assert self.ramLocked.targetSystemId == source.systemId
        assert self.ramLocked.targetFolderPath == ""
        assert self.ramLocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramLocked.treat() == True
        assert self.ramLocked.processed == True
        assert self.ramLocked.untreat() == True
        assert self.ramLocked.processed == False

        assert self.ramLocked.lock() == True
        assert self.ramLocked.set_target_from_instance(source) == False
        assert self.ramLocked.update({"targetId": 1}) == False
        assert self.ramLocked.unlock() == True
        assert self.ramLocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramLocked
        except RamLocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateChanged):
            raise self.ramLocked
        with self.assertRaises(RamStateEvent):
            raise self.ramLocked
        with self.assertRaises(RamEvent):
            raise self.ramLocked
        with self.assertRaises(SystemStockageLocked):
            raise self.ramLocked
        with self.assertRaises(SystemStockageStateChanged):
            raise self.ramLocked
        with self.assertRaises(SystemStockageStateEvent):
            raise self.ramLocked
        with self.assertRaises(SystemStockageEvent):
            raise self.ramLocked
        with self.assertRaises(FolderLocked):
            raise self.ramLocked
        with self.assertRaises(FolderStateChanged):
            raise self.ramLocked
        with self.assertRaises(FolderStateEvent):
            raise self.ramLocked
        with self.assertRaises(FolderEvent):
            raise self.ramLocked
        with self.assertRaises(SystemComponentLocked):
            raise self.ramLocked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.ramLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.ramLocked
        with self.assertRaises(SystemComponentEvent):
            raise self.ramLocked
        with self.assertRaises(ClassStateEvent):
            raise self.ramLocked
        with self.assertRaises(ClassEvent):
            raise self.ramLocked
        with self.assertRaises(Event):
            raise self.ramLocked
        with self.assertRaises(Exception):
            raise self.ramLocked

    def test_scenario_serialization_pipeline(self):
        received = self.ramLocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamLocked.__init_from_bytes__(received.to_bytes())
                received = RamLocked.__init_from_json__(received.to_json())

        assert received == self.ramLocked
        assert received.checksum == self.ramLocked.checksum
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

        target = RamLocked(readOnly=False)
        assert target.from_bytes(self.ramLocked.to_bytes()) == True
        assert target == self.ramLocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramLocked.to_dict()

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
            alteredRamLocked = RamLocked(readOnly=False)
            assert alteredRamLocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamLocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramLocked.clone(readOnly=False)
        assert clone != self.ramLocked

        clone._uuid = self.ramLocked.uuid
        clone._instantiationDatetime = self.ramLocked.instantiationDatetime
        clone._lastModificationDatetime = self.ramLocked.lastModificationDatetime
        assert clone == self.ramLocked
        assert self.ramLocked.diff(clone) == {}

        clone.targetId = 88
        assert self.ramLocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamLocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramLocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramLocked.to_dict()) == True
        assert target.checksum == self.ramLocked.checksum
