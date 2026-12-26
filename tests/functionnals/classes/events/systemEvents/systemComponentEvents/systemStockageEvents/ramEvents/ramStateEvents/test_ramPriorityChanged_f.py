"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramPriorityChanged import *

class Test_ramPriorityChanged_f(unittest.TestCase):
    """
        functional testing class of the RamPriorityChanged

            attribute:
                ramPriorityChanged: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramPriorityChanged(self, readOnly: bool = False):
        return RamPriorityChanged(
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
            eventType="ramPriorityChanged",
            event="ram priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamPriorityChanged",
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
            self.ramPriorityChanged = self.build_ramPriorityChanged()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramPriorityChanged.set_target_from_instance(source) == True
        assert self.ramPriorityChanged.targetId == 55
        assert self.ramPriorityChanged.targetClassUuid == source.uuid
        assert self.ramPriorityChanged.targetComponentName == source.componentName
        assert self.ramPriorityChanged.targetComponentType == source.componentType
        assert self.ramPriorityChanged.targetSystemId == source.systemId
        assert self.ramPriorityChanged.targetFolderPath == ""
        assert self.ramPriorityChanged.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramPriorityChanged.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramPriorityChanged.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramPriorityChanged.treat() == True
        assert self.ramPriorityChanged.processed == True
        assert self.ramPriorityChanged.untreat() == True
        assert self.ramPriorityChanged.processed == False

        assert self.ramPriorityChanged.lock() == True
        assert self.ramPriorityChanged.set_target_from_instance(source) == False
        assert self.ramPriorityChanged.update({"targetId": 1}) == False
        assert self.ramPriorityChanged.unlock() == True
        assert self.ramPriorityChanged.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramPriorityChanged
        except RamPriorityChanged as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateChanged):
            raise self.ramPriorityChanged
        with self.assertRaises(RamStateEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(RamEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(SystemStockagePriorityChanged):
            raise self.ramPriorityChanged
        with self.assertRaises(SystemStockageStateChanged):
            raise self.ramPriorityChanged
        with self.assertRaises(SystemStockageStateEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(SystemStockageEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(FolderPriorityChanged):
            raise self.ramPriorityChanged
        with self.assertRaises(FolderStateChanged):
            raise self.ramPriorityChanged
        with self.assertRaises(FolderStateEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(FolderEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(SystemComponentPriorityChanged):
            raise self.ramPriorityChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise self.ramPriorityChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(SystemComponentEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(ClassEvent):
            raise self.ramPriorityChanged
        with self.assertRaises(Event):
            raise self.ramPriorityChanged
        with self.assertRaises(Exception):
            raise self.ramPriorityChanged

    def test_scenario_serialization_pipeline(self):
        received = self.ramPriorityChanged

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamPriorityChanged.__init_from_bytes__(received.to_bytes())
                received = RamPriorityChanged.__init_from_json__(received.to_json())

        assert received == self.ramPriorityChanged
        assert received.checksum == self.ramPriorityChanged.checksum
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

        target = RamPriorityChanged(readOnly=False)
        assert target.from_bytes(self.ramPriorityChanged.to_bytes()) == True
        assert target == self.ramPriorityChanged

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramPriorityChanged.to_dict()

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
            alteredRamPriorityChanged = RamPriorityChanged(readOnly=False)
            assert alteredRamPriorityChanged.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamPriorityChanged.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramPriorityChanged.clone(readOnly=False)
        assert clone != self.ramPriorityChanged

        clone._uuid = self.ramPriorityChanged.uuid
        clone._instantiationDatetime = self.ramPriorityChanged.instantiationDatetime
        clone._lastModificationDatetime = self.ramPriorityChanged.lastModificationDatetime
        assert clone == self.ramPriorityChanged
        assert self.ramPriorityChanged.diff(clone) == {}

        clone.targetId = 88
        assert self.ramPriorityChanged.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamPriorityChanged(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramPriorityChanged.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramPriorityChanged.to_dict()) == True
        assert target.checksum == self.ramPriorityChanged.checksum
