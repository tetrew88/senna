"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemInitialized import *

class Test_systemInitialized_f(unittest.TestCase):
    """
        functional testing class of the SystemInitialized

            attribute:
                systemInitialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemInitialized(self, readOnly: bool = False):
        return SystemInitialized(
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
            eventType="systemInitialized",
            event="system initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemInitialized",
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
            self.systemInitialized = self.build_systemInitialized()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemInitialized.set_target_from_instance(source) == True
        assert self.systemInitialized.targetId == 55
        assert self.systemInitialized.targetClassUuid == source.uuid
        assert self.systemInitialized.targetSystemName == source.systemName
        assert self.systemInitialized.targetSystemMachine == source.systemMachine
        assert self.systemInitialized.targetSystemComponentCount == 1

        assert self.systemInitialized.treat() == True
        assert self.systemInitialized.processed == True
        assert self.systemInitialized.untreat() == True
        assert self.systemInitialized.processed == False

        assert self.systemInitialized.lock() == True
        assert self.systemInitialized.set_target_from_instance(source) == False
        assert self.systemInitialized.update({"targetId": 1}) == False
        assert self.systemInitialized.unlock() == True
        assert self.systemInitialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemInitialized
        except SystemInitialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleEvent):
            raise self.systemInitialized
        with self.assertRaises(SystemEvent):
            raise self.systemInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemInitialized
        with self.assertRaises(ClassEvent):
            raise self.systemInitialized
        with self.assertRaises(Event):
            raise self.systemInitialized
        with self.assertRaises(Exception):
            raise self.systemInitialized

    def test_scenario_serialization_pipeline(self):
        received = self.systemInitialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemInitialized.__init_from_bytes__(received.to_bytes())
                received = SystemInitialized.__init_from_json__(received.to_json())

        assert received == self.systemInitialized
        assert received.checksum == self.systemInitialized.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemInitialized(readOnly=False)
        assert target.from_bytes(self.systemInitialized.to_bytes()) == True
        assert target == self.systemInitialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemInitialized.to_dict()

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
            alteredSystemInitialized = SystemInitialized(readOnly=False)
            assert alteredSystemInitialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemInitialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemInitialized.clone(readOnly=False)
        assert clone != self.systemInitialized

        clone._uuid = self.systemInitialized.uuid
        clone._instantiationDatetime = self.systemInitialized.instantiationDatetime
        clone._lastModificationDatetime = self.systemInitialized.lastModificationDatetime
        assert clone == self.systemInitialized
        assert self.systemInitialized.diff(clone) == {}

        clone.targetId = 88
        assert self.systemInitialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemInitialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemInitialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemInitialized.to_dict()) == True
        assert target.checksum == self.systemInitialized.checksum
