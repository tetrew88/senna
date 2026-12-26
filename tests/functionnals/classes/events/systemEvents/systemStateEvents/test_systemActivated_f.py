"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemActivated import *

class Test_systemActivated_f(unittest.TestCase):
    """
        functional testing class of the SystemActivated

            attribute:
                systemActivated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemActivated(self, readOnly: bool = False):
        return SystemActivated(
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
            eventType="systemActivated",
            event="system activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemActivated",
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
            self.systemActivated = self.build_systemActivated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemActivated.set_target_from_instance(source) == True
        assert self.systemActivated.targetId == 55
        assert self.systemActivated.targetClassUuid == source.uuid
        assert self.systemActivated.targetSystemName == source.systemName
        assert self.systemActivated.targetSystemMachine == source.systemMachine
        assert self.systemActivated.targetSystemComponentCount == 1

        assert self.systemActivated.treat() == True
        assert self.systemActivated.processed == True
        assert self.systemActivated.untreat() == True
        assert self.systemActivated.processed == False

        assert self.systemActivated.lock() == True
        assert self.systemActivated.set_target_from_instance(source) == False
        assert self.systemActivated.update({"targetId": 1}) == False
        assert self.systemActivated.unlock() == True
        assert self.systemActivated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemActivated
        except SystemActivated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateChanged):
            raise self.systemActivated
        with self.assertRaises(SystemStateEvent):
            raise self.systemActivated
        with self.assertRaises(SystemEvent):
            raise self.systemActivated
        with self.assertRaises(ClassStateEvent):
            raise self.systemActivated
        with self.assertRaises(ClassEvent):
            raise self.systemActivated
        with self.assertRaises(Event):
            raise self.systemActivated
        with self.assertRaises(Exception):
            raise self.systemActivated

    def test_scenario_serialization_pipeline(self):
        received = self.systemActivated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemActivated.__init_from_bytes__(received.to_bytes())
                received = SystemActivated.__init_from_json__(received.to_json())

        assert received == self.systemActivated
        assert received.checksum == self.systemActivated.checksum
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

        target = SystemActivated(readOnly=False)
        assert target.from_bytes(self.systemActivated.to_bytes()) == True
        assert target == self.systemActivated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemActivated.to_dict()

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
            alteredSystemActivated = SystemActivated(readOnly=False)
            assert alteredSystemActivated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemActivated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemActivated.clone(readOnly=False)
        assert clone != self.systemActivated

        clone._uuid = self.systemActivated.uuid
        clone._instantiationDatetime = self.systemActivated.instantiationDatetime
        clone._lastModificationDatetime = self.systemActivated.lastModificationDatetime
        assert clone == self.systemActivated
        assert self.systemActivated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemActivated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemActivated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemActivated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemActivated.to_dict()) == True
        assert target.checksum == self.systemActivated.checksum
