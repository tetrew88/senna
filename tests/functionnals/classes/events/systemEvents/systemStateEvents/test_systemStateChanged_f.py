"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateChanged import *

class Test_systemStateChanged_f(unittest.TestCase):
    """
        functional testing class of the SystemStateChanged

            attribute:
                systemStateChanged: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStateChanged(self, readOnly: bool = False):
        return SystemStateChanged(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemStateChanged",
            event="system state changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStateChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStateChanged",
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
            self.systemStateChanged = self.build_systemStateChanged()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStateChanged.set_target_from_instance(source) == True
        assert self.systemStateChanged.targetId == 55
        assert self.systemStateChanged.targetClassUuid == source.uuid
        assert self.systemStateChanged.targetSystemName == source.systemName
        assert self.systemStateChanged.targetSystemMachine == source.systemMachine
        assert self.systemStateChanged.targetSystemComponentCount == 1

        assert self.systemStateChanged.treat() == True
        assert self.systemStateChanged.processed == True
        assert self.systemStateChanged.untreat() == True
        assert self.systemStateChanged.processed == False

        assert self.systemStateChanged.lock() == True
        assert self.systemStateChanged.set_target_from_instance(source) == False
        assert self.systemStateChanged.update({"targetId": 1}) == False
        assert self.systemStateChanged.unlock() == True
        assert self.systemStateChanged.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStateChanged
        except SystemStateChanged as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateEvent):
            raise self.systemStateChanged
        with self.assertRaises(SystemEvent):
            raise self.systemStateChanged
        with self.assertRaises(ClassStateEvent):
            raise self.systemStateChanged
        with self.assertRaises(ClassEvent):
            raise self.systemStateChanged
        with self.assertRaises(Event):
            raise self.systemStateChanged
        with self.assertRaises(Exception):
            raise self.systemStateChanged

    def test_scenario_serialization_pipeline(self):
        received = self.systemStateChanged

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStateChanged.__init_from_bytes__(received.to_bytes())
                received = SystemStateChanged.__init_from_json__(received.to_json())

        assert received == self.systemStateChanged
        assert received.checksum == self.systemStateChanged.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemStateChanged(readOnly=False)
        assert target.from_bytes(self.systemStateChanged.to_bytes()) == True
        assert target == self.systemStateChanged

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStateChanged.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemStateChanged = SystemStateChanged(readOnly=False)
            assert alteredSystemStateChanged.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStateChanged.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStateChanged.clone(readOnly=False)
        assert clone != self.systemStateChanged

        clone._uuid = self.systemStateChanged.uuid
        clone._instantiationDatetime = self.systemStateChanged.instantiationDatetime
        clone._lastModificationDatetime = self.systemStateChanged.lastModificationDatetime
        assert clone == self.systemStateChanged
        assert self.systemStateChanged.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStateChanged.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStateChanged(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStateChanged.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStateChanged.to_dict()) == True
        assert target.checksum == self.systemStateChanged.checksum
