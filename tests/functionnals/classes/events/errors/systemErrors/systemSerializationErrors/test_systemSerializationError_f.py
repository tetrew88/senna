"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.systemSerializationError import *

class Test_systemSerializationError_f(unittest.TestCase):
    """
        functional testing class of the SystemSerializationError

            attribute:
                systemSerializationError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemSerializationError(self, readOnly: bool = False):
        return SystemSerializationError(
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
            eventType="systemSerializationError",
            event="system serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSerializationError",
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
            self.systemSerializationError = self.build_systemSerializationError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemSerializationError.set_target_from_instance(source) == True
        assert self.systemSerializationError.targetId == 55
        assert self.systemSerializationError.targetClassUuid == source.uuid
        assert self.systemSerializationError.targetSystemName == source.systemName
        assert self.systemSerializationError.targetSystemMachine == source.systemMachine
        assert self.systemSerializationError.targetSystemComponentCount == 1

        assert self.systemSerializationError.treat() == True
        assert self.systemSerializationError.processed == True
        assert self.systemSerializationError.untreat() == True
        assert self.systemSerializationError.processed == False

        assert self.systemSerializationError.lock() == True
        assert self.systemSerializationError.set_target_from_instance(source) == False
        assert self.systemSerializationError.update({"targetId": 1}) == False
        assert self.systemSerializationError.unlock() == True
        assert self.systemSerializationError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemSerializationError
        except SystemSerializationError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemError):
            raise self.systemSerializationError
        with self.assertRaises(SystemEvent):
            raise self.systemSerializationError
        with self.assertRaises(ClassSerializationError):
            raise self.systemSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemSerializationError
        with self.assertRaises(ClassError):
            raise self.systemSerializationError
        with self.assertRaises(ClassEvent):
            raise self.systemSerializationError
        with self.assertRaises(Error):
            raise self.systemSerializationError
        with self.assertRaises(Event):
            raise self.systemSerializationError
        with self.assertRaises(Exception):
            raise self.systemSerializationError

    def test_scenario_serialization_pipeline(self):
        received = self.systemSerializationError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemSerializationError.__init_from_bytes__(received.to_bytes())
                received = SystemSerializationError.__init_from_json__(received.to_json())

        assert received == self.systemSerializationError
        assert received.checksum == self.systemSerializationError.checksum
        assert received.serializationFormat == "json"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemSerializationError(readOnly=False)
        assert target.from_bytes(self.systemSerializationError.to_bytes()) == True
        assert target == self.systemSerializationError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemSerializationError.to_dict()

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
            alteredSystemSerializationError = SystemSerializationError(readOnly=False)
            assert alteredSystemSerializationError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemSerializationError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemSerializationError.clone(readOnly=False)
        assert clone != self.systemSerializationError

        clone._uuid = self.systemSerializationError.uuid
        clone._instantiationDatetime = self.systemSerializationError.instantiationDatetime
        clone._lastModificationDatetime = self.systemSerializationError.lastModificationDatetime
        assert clone == self.systemSerializationError
        assert self.systemSerializationError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemSerializationError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemSerializationError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemSerializationError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemSerializationError.to_dict()) == True
        assert target.checksum == self.systemSerializationError.checksum
