"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramModificationDenied import *

class Test_ramModificationDenied_f(unittest.TestCase):
    """
        functional testing class of the RamModificationDenied

            attribute:
                ramModificationDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramModificationDenied(self, readOnly: bool = False):
        return RamModificationDenied(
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
            eventType="ramModificationDenied",
            event="ram modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamModificationDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamModificationDenied",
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
            self.ramModificationDenied = self.build_ramModificationDenied()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramModificationDenied.set_target_from_instance(source) == True
        assert self.ramModificationDenied.targetId == 55
        assert self.ramModificationDenied.targetClassUuid == source.uuid
        assert self.ramModificationDenied.targetComponentName == source.componentName
        assert self.ramModificationDenied.targetComponentType == source.componentType
        assert self.ramModificationDenied.targetSystemId == source.systemId
        assert self.ramModificationDenied.targetFolderPath == ""
        assert self.ramModificationDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramModificationDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramModificationDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramModificationDenied.treat() == True
        assert self.ramModificationDenied.processed == True
        assert self.ramModificationDenied.untreat() == True
        assert self.ramModificationDenied.processed == False

        assert self.ramModificationDenied.lock() == True
        assert self.ramModificationDenied.set_target_from_instance(source) == False
        assert self.ramModificationDenied.update({"targetId": 1}) == False
        assert self.ramModificationDenied.unlock() == True
        assert self.ramModificationDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramModificationDenied
        except RamModificationDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateEvent):
            raise self.ramModificationDenied
        with self.assertRaises(RamEvent):
            raise self.ramModificationDenied
        with self.assertRaises(SystemStockageModificationDenied):
            raise self.ramModificationDenied
        with self.assertRaises(SystemStockageStateEvent):
            raise self.ramModificationDenied
        with self.assertRaises(SystemStockageEvent):
            raise self.ramModificationDenied
        with self.assertRaises(FolderModificationDenied):
            raise self.ramModificationDenied
        with self.assertRaises(FolderStateEvent):
            raise self.ramModificationDenied
        with self.assertRaises(FolderEvent):
            raise self.ramModificationDenied
        with self.assertRaises(SystemComponentModificationDenied):
            raise self.ramModificationDenied
        with self.assertRaises(SystemComponentStateEvent):
            raise self.ramModificationDenied
        with self.assertRaises(SystemComponentEvent):
            raise self.ramModificationDenied
        with self.assertRaises(ClassStateEvent):
            raise self.ramModificationDenied
        with self.assertRaises(ClassEvent):
            raise self.ramModificationDenied
        with self.assertRaises(Event):
            raise self.ramModificationDenied
        with self.assertRaises(Exception):
            raise self.ramModificationDenied

    def test_scenario_serialization_pipeline(self):
        received = self.ramModificationDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamModificationDenied.__init_from_bytes__(received.to_bytes())
                received = RamModificationDenied.__init_from_json__(received.to_json())

        assert received == self.ramModificationDenied
        assert received.checksum == self.ramModificationDenied.checksum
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

        target = RamModificationDenied(readOnly=False)
        assert target.from_bytes(self.ramModificationDenied.to_bytes()) == True
        assert target == self.ramModificationDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramModificationDenied.to_dict()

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
            alteredRamModificationDenied = RamModificationDenied(readOnly=False)
            assert alteredRamModificationDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamModificationDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramModificationDenied.clone(readOnly=False)
        assert clone != self.ramModificationDenied

        clone._uuid = self.ramModificationDenied.uuid
        clone._instantiationDatetime = self.ramModificationDenied.instantiationDatetime
        clone._lastModificationDatetime = self.ramModificationDenied.lastModificationDatetime
        assert clone == self.ramModificationDenied
        assert self.ramModificationDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.ramModificationDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamModificationDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramModificationDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramModificationDenied.to_dict()) == True
        assert target.checksum == self.ramModificationDenied.checksum
