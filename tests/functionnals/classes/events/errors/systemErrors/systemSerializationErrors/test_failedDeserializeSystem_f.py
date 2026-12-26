"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedDeserializeSystem import *

class Test_failedDeserializeSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSystem

            attribute:
                failedDeserializeSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedDeserializeSystem(self, readOnly: bool = False):
        return FailedDeserializeSystem(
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
            eventType="failedDeserializeSystem",
            event="failed deserialize system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeSystem",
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
            self.failedDeserializeSystem = self.build_failedDeserializeSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedDeserializeSystem.set_target_from_instance(source) == True
        assert self.failedDeserializeSystem.targetId == 55
        assert self.failedDeserializeSystem.targetClassUuid == source.uuid
        assert self.failedDeserializeSystem.targetSystemName == source.systemName
        assert self.failedDeserializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedDeserializeSystem.targetSystemComponentCount == 1

        assert self.failedDeserializeSystem.treat() == True
        assert self.failedDeserializeSystem.processed == True
        assert self.failedDeserializeSystem.untreat() == True
        assert self.failedDeserializeSystem.processed == False

        assert self.failedDeserializeSystem.lock() == True
        assert self.failedDeserializeSystem.set_target_from_instance(source) == False
        assert self.failedDeserializeSystem.update({"targetId": 1}) == False
        assert self.failedDeserializeSystem.unlock() == True
        assert self.failedDeserializeSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedDeserializeSystem
        except FailedDeserializeSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemSerializationError):
            raise self.failedDeserializeSystem
        with self.assertRaises(SystemError):
            raise self.failedDeserializeSystem
        with self.assertRaises(SystemEvent):
            raise self.failedDeserializeSystem
        with self.assertRaises(ClassSerializationError):
            raise self.failedDeserializeSystem
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedDeserializeSystem
        with self.assertRaises(ClassError):
            raise self.failedDeserializeSystem
        with self.assertRaises(ClassEvent):
            raise self.failedDeserializeSystem
        with self.assertRaises(Error):
            raise self.failedDeserializeSystem
        with self.assertRaises(Event):
            raise self.failedDeserializeSystem
        with self.assertRaises(Exception):
            raise self.failedDeserializeSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedDeserializeSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedDeserializeSystem.__init_from_bytes__(received.to_bytes())
                received = FailedDeserializeSystem.__init_from_json__(received.to_json())

        assert received == self.failedDeserializeSystem
        assert received.checksum == self.failedDeserializeSystem.checksum
        assert received.serializationFormat == "json"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedDeserializeSystem(readOnly=False)
        assert target.from_bytes(self.failedDeserializeSystem.to_bytes()) == True
        assert target == self.failedDeserializeSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedDeserializeSystem.to_dict()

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
            alteredFailedDeserializeSystem = FailedDeserializeSystem(readOnly=False)
            assert alteredFailedDeserializeSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedDeserializeSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedDeserializeSystem.clone(readOnly=False)
        assert clone != self.failedDeserializeSystem

        clone._uuid = self.failedDeserializeSystem.uuid
        clone._instantiationDatetime = self.failedDeserializeSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedDeserializeSystem.lastModificationDatetime
        assert clone == self.failedDeserializeSystem
        assert self.failedDeserializeSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedDeserializeSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedDeserializeSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedDeserializeSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedDeserializeSystem.to_dict()) == True
        assert target.checksum == self.failedDeserializeSystem.checksum
