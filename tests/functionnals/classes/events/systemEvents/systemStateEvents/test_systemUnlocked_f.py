"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemUnlocked import *

class Test_systemUnlocked_f(unittest.TestCase):
    """
        functional testing class of the SystemUnlocked

            attribute:
                systemUnlocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemUnlocked(self, readOnly: bool = False):
        return SystemUnlocked(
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
            eventType="systemUnlocked",
            event="system unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemUnlocked",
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
            self.systemUnlocked = self.build_systemUnlocked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemUnlocked.set_target_from_instance(source) == True
        assert self.systemUnlocked.targetId == 55
        assert self.systemUnlocked.targetClassUuid == source.uuid
        assert self.systemUnlocked.targetSystemName == source.systemName
        assert self.systemUnlocked.targetSystemMachine == source.systemMachine
        assert self.systemUnlocked.targetSystemComponentCount == 1

        assert self.systemUnlocked.treat() == True
        assert self.systemUnlocked.processed == True
        assert self.systemUnlocked.untreat() == True
        assert self.systemUnlocked.processed == False

        assert self.systemUnlocked.lock() == True
        assert self.systemUnlocked.set_target_from_instance(source) == False
        assert self.systemUnlocked.update({"targetId": 1}) == False
        assert self.systemUnlocked.unlock() == True
        assert self.systemUnlocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemUnlocked
        except SystemUnlocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateChanged):
            raise self.systemUnlocked
        with self.assertRaises(SystemStateEvent):
            raise self.systemUnlocked
        with self.assertRaises(SystemEvent):
            raise self.systemUnlocked
        with self.assertRaises(ClassStateEvent):
            raise self.systemUnlocked
        with self.assertRaises(ClassEvent):
            raise self.systemUnlocked
        with self.assertRaises(Event):
            raise self.systemUnlocked
        with self.assertRaises(Exception):
            raise self.systemUnlocked

    def test_scenario_serialization_pipeline(self):
        received = self.systemUnlocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemUnlocked.__init_from_bytes__(received.to_bytes())
                received = SystemUnlocked.__init_from_json__(received.to_json())

        assert received == self.systemUnlocked
        assert received.checksum == self.systemUnlocked.checksum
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

        target = SystemUnlocked(readOnly=False)
        assert target.from_bytes(self.systemUnlocked.to_bytes()) == True
        assert target == self.systemUnlocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemUnlocked.to_dict()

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
            alteredSystemUnlocked = SystemUnlocked(readOnly=False)
            assert alteredSystemUnlocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemUnlocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemUnlocked.clone(readOnly=False)
        assert clone != self.systemUnlocked

        clone._uuid = self.systemUnlocked.uuid
        clone._instantiationDatetime = self.systemUnlocked.instantiationDatetime
        clone._lastModificationDatetime = self.systemUnlocked.lastModificationDatetime
        assert clone == self.systemUnlocked
        assert self.systemUnlocked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemUnlocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemUnlocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemUnlocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemUnlocked.to_dict()) == True
        assert target.checksum == self.systemUnlocked.checksum
