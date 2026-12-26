"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerialized import *

class Test_systemSerialized_f(unittest.TestCase):
    """
        functional testing class of the SystemSerialized

            attribute:
                systemSerialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemSerialized(self, readOnly: bool = False):
        return SystemSerialized(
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
            eventType="systemSerialized",
            event="system serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSerialized",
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
            self.systemSerialized = self.build_systemSerialized()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemSerialized.set_target_from_instance(source) == True
        assert self.systemSerialized.targetId == 55
        assert self.systemSerialized.targetClassUuid == source.uuid
        assert self.systemSerialized.targetSystemName == source.systemName
        assert self.systemSerialized.targetSystemMachine == source.systemMachine
        assert self.systemSerialized.targetSystemComponentCount == 1

        assert self.systemSerialized.treat() == True
        assert self.systemSerialized.processed == True
        assert self.systemSerialized.untreat() == True
        assert self.systemSerialized.processed == False

        assert self.systemSerialized.lock() == True
        assert self.systemSerialized.set_target_from_instance(source) == False
        assert self.systemSerialized.update({"targetId": 1}) == False
        assert self.systemSerialized.unlock() == True
        assert self.systemSerialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemSerialized
        except SystemSerialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemSerializationEvent):
            raise self.systemSerialized
        with self.assertRaises(SystemEvent):
            raise self.systemSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemSerialized
        with self.assertRaises(ClassEvent):
            raise self.systemSerialized
        with self.assertRaises(Event):
            raise self.systemSerialized
        with self.assertRaises(Exception):
            raise self.systemSerialized

    def test_scenario_serialization_pipeline(self):
        received = self.systemSerialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemSerialized.__init_from_bytes__(received.to_bytes())
                received = SystemSerialized.__init_from_json__(received.to_json())

        assert received == self.systemSerialized
        assert received.checksum == self.systemSerialized.checksum
        assert received.serializationFormat == "json"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemSerialized(readOnly=False)
        assert target.from_bytes(self.systemSerialized.to_bytes()) == True
        assert target == self.systemSerialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemSerialized.to_dict()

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
            alteredSystemSerialized = SystemSerialized(readOnly=False)
            assert alteredSystemSerialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemSerialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemSerialized.clone(readOnly=False)
        assert clone != self.systemSerialized

        clone._uuid = self.systemSerialized.uuid
        clone._instantiationDatetime = self.systemSerialized.instantiationDatetime
        clone._lastModificationDatetime = self.systemSerialized.lastModificationDatetime
        assert clone == self.systemSerialized
        assert self.systemSerialized.diff(clone) == {}

        clone.targetId = 88
        assert self.systemSerialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemSerialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemSerialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemSerialized.to_dict()) == True
        assert target.checksum == self.systemSerialized.checksum
