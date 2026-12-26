"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemDeserialized import *

class Test_systemDeserialized_f(unittest.TestCase):
    """
        functional testing class of the SystemDeserialized

            attribute:
                systemDeserialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemDeserialized(self, readOnly: bool = False):
        return SystemDeserialized(
            id=1,
            serializationFormat="json",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemDeserialized",
            event="system deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDeserialized",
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
            self.systemDeserialized = self.build_systemDeserialized()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemDeserialized.set_target_from_instance(source) == True
        assert self.systemDeserialized.targetId == 55
        assert self.systemDeserialized.targetClassUuid == source.uuid
        assert self.systemDeserialized.targetSystemName == source.systemName
        assert self.systemDeserialized.targetSystemMachine == source.systemMachine
        assert self.systemDeserialized.targetSystemComponentCount == 1

        assert self.systemDeserialized.treat() == True
        assert self.systemDeserialized.processed == True
        assert self.systemDeserialized.untreat() == True
        assert self.systemDeserialized.processed == False

        assert self.systemDeserialized.lock() == True
        assert self.systemDeserialized.set_target_from_instance(source) == False
        assert self.systemDeserialized.update({"targetId": 1}) == False
        assert self.systemDeserialized.unlock() == True
        assert self.systemDeserialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemDeserialized
        except SystemDeserialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemSerializationEvent):
            raise self.systemDeserialized
        with self.assertRaises(SystemEvent):
            raise self.systemDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemDeserialized
        with self.assertRaises(ClassEvent):
            raise self.systemDeserialized
        with self.assertRaises(Event):
            raise self.systemDeserialized
        with self.assertRaises(Exception):
            raise self.systemDeserialized

    def test_scenario_serialization_pipeline(self):
        received = self.systemDeserialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemDeserialized.__init_from_bytes__(received.to_bytes())
                received = SystemDeserialized.__init_from_json__(received.to_json())

        assert received == self.systemDeserialized
        assert received.checksum == self.systemDeserialized.checksum
        assert received.serializationFormat == "json"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemDeserialized(readOnly=False)
        assert target.from_bytes(self.systemDeserialized.to_bytes()) == True
        assert target == self.systemDeserialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemDeserialized.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemDeserialized = SystemDeserialized(readOnly=False)
            assert alteredSystemDeserialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemDeserialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemDeserialized.clone(readOnly=False)
        assert clone != self.systemDeserialized

        clone._uuid = self.systemDeserialized.uuid
        clone._instantiationDatetime = self.systemDeserialized.instantiationDatetime
        clone._lastModificationDatetime = self.systemDeserialized.lastModificationDatetime
        assert clone == self.systemDeserialized
        assert self.systemDeserialized.diff(clone) == {}

        clone.targetId = 88
        assert self.systemDeserialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemDeserialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemDeserialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemDeserialized.to_dict()) == True
        assert target.checksum == self.systemDeserialized.checksum
