"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedDeserializeOperatingSystem import *

class Test_failedDeserializeOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedDeserializeOperatingSystem

            attribute:
                failedDeserializeOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedDeserializeOperatingSystem(self, readOnly: bool = False):
        return FailedDeserializeOperatingSystem(
            id=1,
            serializationFormat="json",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedDeserializeOperatingSystem",
            event="failed deserialize operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeOperatingSystem",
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
            self.failedDeserializeOperatingSystem = self.build_failedDeserializeOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedDeserializeOperatingSystem.set_target_from_instance(source) == True
        assert self.failedDeserializeOperatingSystem.targetId == 55
        assert self.failedDeserializeOperatingSystem.targetClassUuid == source.uuid
        assert self.failedDeserializeOperatingSystem.targetComponentName == source.componentName
        assert self.failedDeserializeOperatingSystem.targetComponentType == source.componentType
        assert self.failedDeserializeOperatingSystem.targetSystemId == source.systemId
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedDeserializeOperatingSystem.treat() == True
        assert self.failedDeserializeOperatingSystem.processed == True
        assert self.failedDeserializeOperatingSystem.untreat() == True
        assert self.failedDeserializeOperatingSystem.processed == False

        assert self.failedDeserializeOperatingSystem.lock() == True
        assert self.failedDeserializeOperatingSystem.set_target_from_instance(source) == False
        assert self.failedDeserializeOperatingSystem.update({"targetId": 1}) == False
        assert self.failedDeserializeOperatingSystem.unlock() == True
        assert self.failedDeserializeOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedDeserializeOperatingSystem
        except FailedDeserializeOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemSerializationError):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(FailedDeserializeSystemComponent):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(SystemComponentSerializationError):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(ClassSerializationError):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(Error):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(Event):
            raise self.failedDeserializeOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedDeserializeOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedDeserializeOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedDeserializeOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedDeserializeOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedDeserializeOperatingSystem
        assert received.checksum == self.failedDeserializeOperatingSystem.checksum
        assert received.serializationFormat == "json"
        assert received.targetOperatingSystemRelease == "11"
        assert received.targetOperatingSystemVersion == "10.0.26100"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedDeserializeOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedDeserializeOperatingSystem.to_bytes()) == True
        assert target == self.failedDeserializeOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedDeserializeOperatingSystem.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
            ("targetOperatingSystemRelease", "12"),
            ("targetOperatingSystemVersion", "12.0.1"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedDeserializeOperatingSystem = FailedDeserializeOperatingSystem(readOnly=False)
            assert alteredFailedDeserializeOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedDeserializeOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedDeserializeOperatingSystem.clone(readOnly=False)
        assert clone != self.failedDeserializeOperatingSystem

        clone._uuid = self.failedDeserializeOperatingSystem.uuid
        clone._instantiationDatetime = self.failedDeserializeOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedDeserializeOperatingSystem.lastModificationDatetime
        assert clone == self.failedDeserializeOperatingSystem
        assert self.failedDeserializeOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedDeserializeOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedDeserializeOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedDeserializeOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedDeserializeOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedDeserializeOperatingSystem.checksum
