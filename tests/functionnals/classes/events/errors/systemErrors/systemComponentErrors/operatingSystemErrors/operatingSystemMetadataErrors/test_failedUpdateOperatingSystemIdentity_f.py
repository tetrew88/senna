"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemIdentity import *

class Test_failedUpdateOperatingSystemIdentity_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemIdentity

            attribute:
                failedUpdateOperatingSystemIdentity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateOperatingSystemIdentity(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemIdentity(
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
            eventType="failedUpdateOperatingSystemIdentity",
            event="failed update operating system identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemIdentity",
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
            self.failedUpdateOperatingSystemIdentity = self.build_failedUpdateOperatingSystemIdentity()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemIdentity.targetId == 55
        assert self.failedUpdateOperatingSystemIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemIdentity.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemIdentity.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemIdentity.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUpdateOperatingSystemIdentity.treat() == True
        assert self.failedUpdateOperatingSystemIdentity.processed == True
        assert self.failedUpdateOperatingSystemIdentity.untreat() == True
        assert self.failedUpdateOperatingSystemIdentity.processed == False

        assert self.failedUpdateOperatingSystemIdentity.lock() == True
        assert self.failedUpdateOperatingSystemIdentity.set_target_from_instance(source) == False
        assert self.failedUpdateOperatingSystemIdentity.update({"targetId": 1}) == False
        assert self.failedUpdateOperatingSystemIdentity.unlock() == True
        assert self.failedUpdateOperatingSystemIdentity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateOperatingSystemIdentity
        except FailedUpdateOperatingSystemIdentity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemMetadataError):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(OperatingSystemError):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(ClassError):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(Error):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(Event):
            raise self.failedUpdateOperatingSystemIdentity
        with self.assertRaises(Exception):
            raise self.failedUpdateOperatingSystemIdentity

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateOperatingSystemIdentity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateOperatingSystemIdentity.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateOperatingSystemIdentity.__init_from_json__(received.to_json())

        assert received == self.failedUpdateOperatingSystemIdentity
        assert received.checksum == self.failedUpdateOperatingSystemIdentity.checksum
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

        target = FailedUpdateOperatingSystemIdentity(readOnly=False)
        assert target.from_bytes(self.failedUpdateOperatingSystemIdentity.to_bytes()) == True
        assert target == self.failedUpdateOperatingSystemIdentity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateOperatingSystemIdentity.to_dict()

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
            alteredFailedUpdateOperatingSystemIdentity = FailedUpdateOperatingSystemIdentity(readOnly=False)
            assert alteredFailedUpdateOperatingSystemIdentity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateOperatingSystemIdentity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateOperatingSystemIdentity.clone(readOnly=False)
        assert clone != self.failedUpdateOperatingSystemIdentity

        clone._uuid = self.failedUpdateOperatingSystemIdentity.uuid
        clone._instantiationDatetime = self.failedUpdateOperatingSystemIdentity.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateOperatingSystemIdentity.lastModificationDatetime
        assert clone == self.failedUpdateOperatingSystemIdentity
        assert self.failedUpdateOperatingSystemIdentity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateOperatingSystemIdentity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateOperatingSystemIdentity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateOperatingSystemIdentity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateOperatingSystemIdentity.to_dict()) == True
        assert target.checksum == self.failedUpdateOperatingSystemIdentity.checksum
