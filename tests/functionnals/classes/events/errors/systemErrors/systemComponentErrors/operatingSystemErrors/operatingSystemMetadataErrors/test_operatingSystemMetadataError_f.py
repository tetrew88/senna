"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.operatingSystemMetadataError import *

class Test_operatingSystemMetadataError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemMetadataError

            attribute:
                operatingSystemMetadataError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemMetadataError(self, readOnly: bool = False):
        return OperatingSystemMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="operatingSystemMetadataError",
            event="operating system metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemMetadataError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemMetadataError",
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
            self.operatingSystemMetadataError = self.build_operatingSystemMetadataError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemMetadataError.set_target_from_instance(source) == True
        assert self.operatingSystemMetadataError.targetId == 55
        assert self.operatingSystemMetadataError.targetClassUuid == source.uuid
        assert self.operatingSystemMetadataError.targetComponentName == source.componentName
        assert self.operatingSystemMetadataError.targetComponentType == source.componentType
        assert self.operatingSystemMetadataError.targetSystemId == source.systemId
        assert self.operatingSystemMetadataError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemMetadataError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemMetadataError.treat() == True
        assert self.operatingSystemMetadataError.processed == True
        assert self.operatingSystemMetadataError.untreat() == True
        assert self.operatingSystemMetadataError.processed == False

        assert self.operatingSystemMetadataError.lock() == True
        assert self.operatingSystemMetadataError.set_target_from_instance(source) == False
        assert self.operatingSystemMetadataError.update({"targetId": 1}) == False
        assert self.operatingSystemMetadataError.unlock() == True
        assert self.operatingSystemMetadataError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemMetadataError
        except OperatingSystemMetadataError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemMetadataError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemMetadataError
        with self.assertRaises(SystemComponentMetadataError):
            raise self.operatingSystemMetadataError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemMetadataError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemMetadataError
        with self.assertRaises(ClassMetadataError):
            raise self.operatingSystemMetadataError
        with self.assertRaises(ClassMetadataEvent):
            raise self.operatingSystemMetadataError
        with self.assertRaises(ClassError):
            raise self.operatingSystemMetadataError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemMetadataError
        with self.assertRaises(Error):
            raise self.operatingSystemMetadataError
        with self.assertRaises(Event):
            raise self.operatingSystemMetadataError
        with self.assertRaises(Exception):
            raise self.operatingSystemMetadataError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemMetadataError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemMetadataError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemMetadataError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemMetadataError
        assert received.checksum == self.operatingSystemMetadataError.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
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

        target = OperatingSystemMetadataError(readOnly=False)
        assert target.from_bytes(self.operatingSystemMetadataError.to_bytes()) == True
        assert target == self.operatingSystemMetadataError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemMetadataError.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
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
            alteredOperatingSystemMetadataError = OperatingSystemMetadataError(readOnly=False)
            assert alteredOperatingSystemMetadataError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemMetadataError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemMetadataError.clone(readOnly=False)
        assert clone != self.operatingSystemMetadataError

        clone._uuid = self.operatingSystemMetadataError.uuid
        clone._instantiationDatetime = self.operatingSystemMetadataError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemMetadataError.lastModificationDatetime
        assert clone == self.operatingSystemMetadataError
        assert self.operatingSystemMetadataError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemMetadataError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemMetadataError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemMetadataError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemMetadataError.to_dict()) == True
        assert target.checksum == self.operatingSystemMetadataError.checksum
