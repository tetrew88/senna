"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemLocked import *

class Test_systemLocked_f(unittest.TestCase):
    """
        functional testing class of the SystemLocked

            attribute:
                systemLocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemLocked(self, readOnly: bool = False):
        return SystemLocked(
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
            eventType="systemLocked",
            event="system locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLocked",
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
            self.systemLocked = self.build_systemLocked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemLocked.set_target_from_instance(source) == True
        assert self.systemLocked.targetId == 55
        assert self.systemLocked.targetClassUuid == source.uuid
        assert self.systemLocked.targetSystemName == source.systemName
        assert self.systemLocked.targetSystemMachine == source.systemMachine
        assert self.systemLocked.targetSystemComponentCount == 1

        assert self.systemLocked.treat() == True
        assert self.systemLocked.processed == True
        assert self.systemLocked.untreat() == True
        assert self.systemLocked.processed == False

        assert self.systemLocked.lock() == True
        assert self.systemLocked.set_target_from_instance(source) == False
        assert self.systemLocked.update({"targetId": 1}) == False
        assert self.systemLocked.unlock() == True
        assert self.systemLocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemLocked
        except SystemLocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateChanged):
            raise self.systemLocked
        with self.assertRaises(SystemStateEvent):
            raise self.systemLocked
        with self.assertRaises(SystemEvent):
            raise self.systemLocked
        with self.assertRaises(ClassStateEvent):
            raise self.systemLocked
        with self.assertRaises(ClassEvent):
            raise self.systemLocked
        with self.assertRaises(Event):
            raise self.systemLocked
        with self.assertRaises(Exception):
            raise self.systemLocked

    def test_scenario_serialization_pipeline(self):
        received = self.systemLocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemLocked.__init_from_bytes__(received.to_bytes())
                received = SystemLocked.__init_from_json__(received.to_json())

        assert received == self.systemLocked
        assert received.checksum == self.systemLocked.checksum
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

        target = SystemLocked(readOnly=False)
        assert target.from_bytes(self.systemLocked.to_bytes()) == True
        assert target == self.systemLocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemLocked.to_dict()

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
            alteredSystemLocked = SystemLocked(readOnly=False)
            assert alteredSystemLocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemLocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemLocked.clone(readOnly=False)
        assert clone != self.systemLocked

        clone._uuid = self.systemLocked.uuid
        clone._instantiationDatetime = self.systemLocked.instantiationDatetime
        clone._lastModificationDatetime = self.systemLocked.lastModificationDatetime
        assert clone == self.systemLocked
        assert self.systemLocked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemLocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemLocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemLocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemLocked.to_dict()) == True
        assert target.checksum == self.systemLocked.checksum
