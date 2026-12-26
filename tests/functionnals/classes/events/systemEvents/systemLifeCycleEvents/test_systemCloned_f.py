"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCloned import *

class Test_systemCloned_f(unittest.TestCase):
    """
        functional testing class of the SystemCloned

            attribute:
                systemCloned: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemCloned(self, readOnly: bool = False):
        return SystemCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemCloned",
            event="system cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemCloned",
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
            self.systemCloned = self.build_systemCloned()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemCloned.set_target_from_instance(source) == True
        assert self.systemCloned.targetId == 55
        assert self.systemCloned.targetClassUuid == source.uuid
        assert self.systemCloned.targetSystemName == source.systemName
        assert self.systemCloned.targetSystemMachine == source.systemMachine
        assert self.systemCloned.targetSystemComponentCount == 1

        assert self.systemCloned.treat() == True
        assert self.systemCloned.processed == True
        assert self.systemCloned.untreat() == True
        assert self.systemCloned.processed == False

        assert self.systemCloned.lock() == True
        assert self.systemCloned.set_target_from_instance(source) == False
        assert self.systemCloned.update({"targetId": 1}) == False
        assert self.systemCloned.unlock() == True
        assert self.systemCloned.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemCloned
        except SystemCloned as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleEvent):
            raise self.systemCloned
        with self.assertRaises(SystemEvent):
            raise self.systemCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemCloned
        with self.assertRaises(ClassEvent):
            raise self.systemCloned
        with self.assertRaises(Event):
            raise self.systemCloned
        with self.assertRaises(Exception):
            raise self.systemCloned

    def test_scenario_serialization_pipeline(self):
        received = self.systemCloned

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemCloned.__init_from_bytes__(received.to_bytes())
                received = SystemCloned.__init_from_json__(received.to_json())

        assert received == self.systemCloned
        assert received.checksum == self.systemCloned.checksum
        assert received.cloneId == 60
        assert received.cloneUuid == "test-clone-uuid"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemCloned(readOnly=False)
        assert target.from_bytes(self.systemCloned.to_bytes()) == True
        assert target == self.systemCloned

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemCloned.to_dict()

        for key, alteredValue in [
            ("cloneId", 61),
            ("cloneUuid", "new-clone-uuid"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemCloned = SystemCloned(readOnly=False)
            assert alteredSystemCloned.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemCloned.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemCloned.clone(readOnly=False)
        assert clone != self.systemCloned

        clone._uuid = self.systemCloned.uuid
        clone._instantiationDatetime = self.systemCloned.instantiationDatetime
        clone._lastModificationDatetime = self.systemCloned.lastModificationDatetime
        assert clone == self.systemCloned
        assert self.systemCloned.diff(clone) == {}

        clone.targetId = 88
        assert self.systemCloned.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemCloned(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemCloned.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemCloned.to_dict()) == True
        assert target.checksum == self.systemCloned.checksum
