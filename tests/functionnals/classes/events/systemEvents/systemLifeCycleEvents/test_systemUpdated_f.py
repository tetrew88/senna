"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemUpdated import *

class Test_systemUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemUpdated

            attribute:
                systemUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemUpdated(self, readOnly: bool = False):
        return SystemUpdated(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemUpdated",
            event="system updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemUpdated",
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
            self.systemUpdated = self.build_systemUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemUpdated.set_target_from_instance(source) == True
        assert self.systemUpdated.targetId == 55
        assert self.systemUpdated.targetClassUuid == source.uuid
        assert self.systemUpdated.targetSystemName == source.systemName
        assert self.systemUpdated.targetSystemMachine == source.systemMachine
        assert self.systemUpdated.targetSystemComponentCount == 1

        assert self.systemUpdated.treat() == True
        assert self.systemUpdated.processed == True
        assert self.systemUpdated.untreat() == True
        assert self.systemUpdated.processed == False

        assert self.systemUpdated.lock() == True
        assert self.systemUpdated.set_target_from_instance(source) == False
        assert self.systemUpdated.update({"targetId": 1}) == False
        assert self.systemUpdated.unlock() == True
        assert self.systemUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemUpdated
        except SystemUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleEvent):
            raise self.systemUpdated
        with self.assertRaises(SystemEvent):
            raise self.systemUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemUpdated
        with self.assertRaises(Event):
            raise self.systemUpdated
        with self.assertRaises(Exception):
            raise self.systemUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemUpdated.__init_from_json__(received.to_json())

        assert received == self.systemUpdated
        assert received.checksum == self.systemUpdated.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemUpdated(readOnly=False)
        assert target.from_bytes(self.systemUpdated.to_bytes()) == True
        assert target == self.systemUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemUpdated.to_dict()

        for key, alteredValue in [
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemUpdated = SystemUpdated(readOnly=False)
            assert alteredSystemUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemUpdated.clone(readOnly=False)
        assert clone != self.systemUpdated

        clone._uuid = self.systemUpdated.uuid
        clone._instantiationDatetime = self.systemUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemUpdated.lastModificationDatetime
        assert clone == self.systemUpdated
        assert self.systemUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemUpdated.to_dict()) == True
        assert target.checksum == self.systemUpdated.checksum
