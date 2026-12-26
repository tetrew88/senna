"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCreated import *

class Test_systemCreated_f(unittest.TestCase):
    """
        functional testing class of the SystemCreated

            attribute:
                systemCreated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemCreated(self, readOnly: bool = False):
        return SystemCreated(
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
            eventType="systemCreated",
            event="system created",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemCreated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemCreated",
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
            self.systemCreated = self.build_systemCreated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemCreated.set_target_from_instance(source) == True
        assert self.systemCreated.targetId == 55
        assert self.systemCreated.targetClassUuid == source.uuid
        assert self.systemCreated.targetSystemName == source.systemName
        assert self.systemCreated.targetSystemMachine == source.systemMachine
        assert self.systemCreated.targetSystemComponentCount == 1

        assert self.systemCreated.treat() == True
        assert self.systemCreated.processed == True
        assert self.systemCreated.untreat() == True
        assert self.systemCreated.processed == False

        assert self.systemCreated.lock() == True
        assert self.systemCreated.set_target_from_instance(source) == False
        assert self.systemCreated.update({"targetId": 1}) == False
        assert self.systemCreated.unlock() == True
        assert self.systemCreated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemCreated
        except SystemCreated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleEvent):
            raise self.systemCreated
        with self.assertRaises(SystemEvent):
            raise self.systemCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemCreated
        with self.assertRaises(ClassEvent):
            raise self.systemCreated
        with self.assertRaises(Event):
            raise self.systemCreated
        with self.assertRaises(Exception):
            raise self.systemCreated

    def test_scenario_serialization_pipeline(self):
        received = self.systemCreated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemCreated.__init_from_bytes__(received.to_bytes())
                received = SystemCreated.__init_from_json__(received.to_json())

        assert received == self.systemCreated
        assert received.checksum == self.systemCreated.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemCreated(readOnly=False)
        assert target.from_bytes(self.systemCreated.to_bytes()) == True
        assert target == self.systemCreated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemCreated.to_dict()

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
            alteredSystemCreated = SystemCreated(readOnly=False)
            assert alteredSystemCreated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemCreated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemCreated.clone(readOnly=False)
        assert clone != self.systemCreated

        clone._uuid = self.systemCreated.uuid
        clone._instantiationDatetime = self.systemCreated.instantiationDatetime
        clone._lastModificationDatetime = self.systemCreated.lastModificationDatetime
        assert clone == self.systemCreated
        assert self.systemCreated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemCreated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemCreated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemCreated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemCreated.to_dict()) == True
        assert target.checksum == self.systemCreated.checksum
