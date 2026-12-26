"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemEvent import *
from classes.systems.mainSystem import *

class Test_systemEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemEvent

            attribute:
                systemEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_systemEvent(self, readOnly: bool = False):
        return SystemEvent(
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
            eventType="systemEvent",
            event="system event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemEvent",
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
            self.systemEvent = self.build_systemEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemEvent.set_target_from_instance(source) == True
        assert self.systemEvent.targetId == 55
        assert self.systemEvent.targetClassUuid == source.uuid
        assert self.systemEvent.targetSystemName == source.systemName
        assert self.systemEvent.targetSystemMachine == source.systemMachine
        assert self.systemEvent.targetSystemComponentCount == 1

        assert self.systemEvent.treat() == True
        assert self.systemEvent.processed == True
        assert self.systemEvent.untreat() == True
        assert self.systemEvent.processed == False

        assert self.systemEvent.lock() == True
        assert self.systemEvent.set_target_from_instance(source) == False
        assert self.systemEvent.update({"targetId": 1}) == False
        assert self.systemEvent.unlock() == True
        assert self.systemEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemEvent
        except SystemEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ClassEvent):
            raise self.systemEvent
        with self.assertRaises(Event):
            raise self.systemEvent
        with self.assertRaises(Exception):
            raise self.systemEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemEvent.__init_from_bytes__(received.to_bytes())
                received = SystemEvent.__init_from_json__(received.to_json())

        assert received == self.systemEvent
        assert received.checksum == self.systemEvent.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemEvent(readOnly=False)
        assert target.from_bytes(self.systemEvent.to_bytes()) == True
        assert target == self.systemEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemEvent.to_dict()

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
            alteredSystemEvent = SystemEvent(readOnly=False)
            assert alteredSystemEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemEvent.clone(readOnly=False)
        assert clone != self.systemEvent

        clone._uuid = self.systemEvent.uuid
        clone._instantiationDatetime = self.systemEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemEvent.lastModificationDatetime
        assert clone == self.systemEvent
        assert self.systemEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemEvent.to_dict()) == True
        assert target.checksum == self.systemEvent.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainSystem(id=70)
        assert self.systemEvent.set_target_from_instance(mainInstance) == True
        assert self.systemEvent.targetId == 70
        assert self.systemEvent.targetClassName == "MainSystem"
        assert self.systemEvent.isConform == True
