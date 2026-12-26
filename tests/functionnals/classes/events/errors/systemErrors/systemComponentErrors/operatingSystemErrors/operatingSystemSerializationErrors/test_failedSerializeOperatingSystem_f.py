"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedSerializeOperatingSystem import *

class Test_failedSerializeOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedSerializeOperatingSystem

            attribute:
                failedSerializeOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSerializeOperatingSystem(self, readOnly: bool = False):
        return FailedSerializeOperatingSystem(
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
            eventType="failedSerializeOperatingSystem",
            event="failed serialize operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeOperatingSystem",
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
            self.failedSerializeOperatingSystem = self.build_failedSerializeOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSerializeOperatingSystem.set_target_from_instance(source) == True
        assert self.failedSerializeOperatingSystem.targetId == 55
        assert self.failedSerializeOperatingSystem.targetClassUuid == source.uuid
        assert self.failedSerializeOperatingSystem.targetComponentName == source.componentName
        assert self.failedSerializeOperatingSystem.targetComponentType == source.componentType
        assert self.failedSerializeOperatingSystem.targetSystemId == source.systemId
        assert self.failedSerializeOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedSerializeOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedSerializeOperatingSystem.treat() == True
        assert self.failedSerializeOperatingSystem.processed == True
        assert self.failedSerializeOperatingSystem.untreat() == True
        assert self.failedSerializeOperatingSystem.processed == False

        assert self.failedSerializeOperatingSystem.lock() == True
        assert self.failedSerializeOperatingSystem.set_target_from_instance(source) == False
        assert self.failedSerializeOperatingSystem.update({"targetId": 1}) == False
        assert self.failedSerializeOperatingSystem.unlock() == True
        assert self.failedSerializeOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSerializeOperatingSystem
        except FailedSerializeOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemSerializationError):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(FailedSerializeSystemComponent):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(SystemComponentSerializationError):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(ClassSerializationError):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(Error):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(Event):
            raise self.failedSerializeOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedSerializeOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedSerializeOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSerializeOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedSerializeOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedSerializeOperatingSystem
        assert received.checksum == self.failedSerializeOperatingSystem.checksum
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

        target = FailedSerializeOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedSerializeOperatingSystem.to_bytes()) == True
        assert target == self.failedSerializeOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSerializeOperatingSystem.to_dict()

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
            alteredFailedSerializeOperatingSystem = FailedSerializeOperatingSystem(readOnly=False)
            assert alteredFailedSerializeOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSerializeOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSerializeOperatingSystem.clone(readOnly=False)
        assert clone != self.failedSerializeOperatingSystem

        clone._uuid = self.failedSerializeOperatingSystem.uuid
        clone._instantiationDatetime = self.failedSerializeOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedSerializeOperatingSystem.lastModificationDatetime
        assert clone == self.failedSerializeOperatingSystem
        assert self.failedSerializeOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSerializeOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSerializeOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSerializeOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSerializeOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedSerializeOperatingSystem.checksum
