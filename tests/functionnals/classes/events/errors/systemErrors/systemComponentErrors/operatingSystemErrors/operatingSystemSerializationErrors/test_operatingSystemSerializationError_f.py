"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.operatingSystemSerializationError import *

class Test_operatingSystemSerializationError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemSerializationError

            attribute:
                operatingSystemSerializationError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemSerializationError(self, readOnly: bool = False):
        return OperatingSystemSerializationError(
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
            eventType="operatingSystemSerializationError",
            event="operating system serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSerializationError",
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
            self.operatingSystemSerializationError = self.build_operatingSystemSerializationError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemSerializationError.set_target_from_instance(source) == True
        assert self.operatingSystemSerializationError.targetId == 55
        assert self.operatingSystemSerializationError.targetClassUuid == source.uuid
        assert self.operatingSystemSerializationError.targetComponentName == source.componentName
        assert self.operatingSystemSerializationError.targetComponentType == source.componentType
        assert self.operatingSystemSerializationError.targetSystemId == source.systemId
        assert self.operatingSystemSerializationError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSerializationError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemSerializationError.treat() == True
        assert self.operatingSystemSerializationError.processed == True
        assert self.operatingSystemSerializationError.untreat() == True
        assert self.operatingSystemSerializationError.processed == False

        assert self.operatingSystemSerializationError.lock() == True
        assert self.operatingSystemSerializationError.set_target_from_instance(source) == False
        assert self.operatingSystemSerializationError.update({"targetId": 1}) == False
        assert self.operatingSystemSerializationError.unlock() == True
        assert self.operatingSystemSerializationError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemSerializationError
        except OperatingSystemSerializationError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemSerializationError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemSerializationError
        with self.assertRaises(SystemComponentSerializationError):
            raise self.operatingSystemSerializationError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemSerializationError
        with self.assertRaises(ClassSerializationError):
            raise self.operatingSystemSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise self.operatingSystemSerializationError
        with self.assertRaises(ClassError):
            raise self.operatingSystemSerializationError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemSerializationError
        with self.assertRaises(Error):
            raise self.operatingSystemSerializationError
        with self.assertRaises(Event):
            raise self.operatingSystemSerializationError
        with self.assertRaises(Exception):
            raise self.operatingSystemSerializationError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemSerializationError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemSerializationError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemSerializationError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemSerializationError
        assert received.checksum == self.operatingSystemSerializationError.checksum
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

        target = OperatingSystemSerializationError(readOnly=False)
        assert target.from_bytes(self.operatingSystemSerializationError.to_bytes()) == True
        assert target == self.operatingSystemSerializationError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemSerializationError.to_dict()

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
            alteredOperatingSystemSerializationError = OperatingSystemSerializationError(readOnly=False)
            assert alteredOperatingSystemSerializationError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemSerializationError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemSerializationError.clone(readOnly=False)
        assert clone != self.operatingSystemSerializationError

        clone._uuid = self.operatingSystemSerializationError.uuid
        clone._instantiationDatetime = self.operatingSystemSerializationError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemSerializationError.lastModificationDatetime
        assert clone == self.operatingSystemSerializationError
        assert self.operatingSystemSerializationError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemSerializationError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemSerializationError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemSerializationError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemSerializationError.to_dict()) == True
        assert target.checksum == self.operatingSystemSerializationError.checksum
