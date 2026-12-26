"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemModificationDenied import *

class Test_systemModificationDenied_f(unittest.TestCase):
    """
        functional testing class of the SystemModificationDenied

            attribute:
                systemModificationDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemModificationDenied(self, readOnly: bool = False):
        return SystemModificationDenied(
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
            eventType="systemModificationDenied",
            event="system modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemModificationDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemModificationDenied",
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
            self.systemModificationDenied = self.build_systemModificationDenied()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemModificationDenied.set_target_from_instance(source) == True
        assert self.systemModificationDenied.targetId == 55
        assert self.systemModificationDenied.targetClassUuid == source.uuid
        assert self.systemModificationDenied.targetSystemName == source.systemName
        assert self.systemModificationDenied.targetSystemMachine == source.systemMachine
        assert self.systemModificationDenied.targetSystemComponentCount == 1

        assert self.systemModificationDenied.treat() == True
        assert self.systemModificationDenied.processed == True
        assert self.systemModificationDenied.untreat() == True
        assert self.systemModificationDenied.processed == False

        assert self.systemModificationDenied.lock() == True
        assert self.systemModificationDenied.set_target_from_instance(source) == False
        assert self.systemModificationDenied.update({"targetId": 1}) == False
        assert self.systemModificationDenied.unlock() == True
        assert self.systemModificationDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemModificationDenied
        except SystemModificationDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateEvent):
            raise self.systemModificationDenied
        with self.assertRaises(SystemEvent):
            raise self.systemModificationDenied
        with self.assertRaises(ClassStateEvent):
            raise self.systemModificationDenied
        with self.assertRaises(ClassEvent):
            raise self.systemModificationDenied
        with self.assertRaises(Event):
            raise self.systemModificationDenied
        with self.assertRaises(Exception):
            raise self.systemModificationDenied

    def test_scenario_serialization_pipeline(self):
        received = self.systemModificationDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemModificationDenied.__init_from_bytes__(received.to_bytes())
                received = SystemModificationDenied.__init_from_json__(received.to_json())

        assert received == self.systemModificationDenied
        assert received.checksum == self.systemModificationDenied.checksum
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

        target = SystemModificationDenied(readOnly=False)
        assert target.from_bytes(self.systemModificationDenied.to_bytes()) == True
        assert target == self.systemModificationDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemModificationDenied.to_dict()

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
            alteredSystemModificationDenied = SystemModificationDenied(readOnly=False)
            assert alteredSystemModificationDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemModificationDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemModificationDenied.clone(readOnly=False)
        assert clone != self.systemModificationDenied

        clone._uuid = self.systemModificationDenied.uuid
        clone._instantiationDatetime = self.systemModificationDenied.instantiationDatetime
        clone._lastModificationDatetime = self.systemModificationDenied.lastModificationDatetime
        assert clone == self.systemModificationDenied
        assert self.systemModificationDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.systemModificationDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemModificationDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemModificationDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemModificationDenied.to_dict()) == True
        assert target.checksum == self.systemModificationDenied.checksum
