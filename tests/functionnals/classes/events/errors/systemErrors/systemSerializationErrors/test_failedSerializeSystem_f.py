"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedSerializeSystem import *

class Test_failedSerializeSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedSerializeSystem

            attribute:
                failedSerializeSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSerializeSystem(self, readOnly: bool = False):
        return FailedSerializeSystem(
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
            eventType="failedSerializeSystem",
            event="failed serialize system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeSystem",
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
            self.failedSerializeSystem = self.build_failedSerializeSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSerializeSystem.set_target_from_instance(source) == True
        assert self.failedSerializeSystem.targetId == 55
        assert self.failedSerializeSystem.targetClassUuid == source.uuid
        assert self.failedSerializeSystem.targetSystemName == source.systemName
        assert self.failedSerializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedSerializeSystem.targetSystemComponentCount == 1

        assert self.failedSerializeSystem.treat() == True
        assert self.failedSerializeSystem.processed == True
        assert self.failedSerializeSystem.untreat() == True
        assert self.failedSerializeSystem.processed == False

        assert self.failedSerializeSystem.lock() == True
        assert self.failedSerializeSystem.set_target_from_instance(source) == False
        assert self.failedSerializeSystem.update({"targetId": 1}) == False
        assert self.failedSerializeSystem.unlock() == True
        assert self.failedSerializeSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSerializeSystem
        except FailedSerializeSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemSerializationError):
            raise self.failedSerializeSystem
        with self.assertRaises(SystemError):
            raise self.failedSerializeSystem
        with self.assertRaises(SystemEvent):
            raise self.failedSerializeSystem
        with self.assertRaises(ClassSerializationError):
            raise self.failedSerializeSystem
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedSerializeSystem
        with self.assertRaises(ClassError):
            raise self.failedSerializeSystem
        with self.assertRaises(ClassEvent):
            raise self.failedSerializeSystem
        with self.assertRaises(Error):
            raise self.failedSerializeSystem
        with self.assertRaises(Event):
            raise self.failedSerializeSystem
        with self.assertRaises(Exception):
            raise self.failedSerializeSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedSerializeSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSerializeSystem.__init_from_bytes__(received.to_bytes())
                received = FailedSerializeSystem.__init_from_json__(received.to_json())

        assert received == self.failedSerializeSystem
        assert received.checksum == self.failedSerializeSystem.checksum
        assert received.serializationFormat == "json"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedSerializeSystem(readOnly=False)
        assert target.from_bytes(self.failedSerializeSystem.to_bytes()) == True
        assert target == self.failedSerializeSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSerializeSystem.to_dict()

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
            alteredFailedSerializeSystem = FailedSerializeSystem(readOnly=False)
            assert alteredFailedSerializeSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSerializeSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSerializeSystem.clone(readOnly=False)
        assert clone != self.failedSerializeSystem

        clone._uuid = self.failedSerializeSystem.uuid
        clone._instantiationDatetime = self.failedSerializeSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedSerializeSystem.lastModificationDatetime
        assert clone == self.failedSerializeSystem
        assert self.failedSerializeSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSerializeSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSerializeSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSerializeSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSerializeSystem.to_dict()) == True
        assert target.checksum == self.failedSerializeSystem.checksum
