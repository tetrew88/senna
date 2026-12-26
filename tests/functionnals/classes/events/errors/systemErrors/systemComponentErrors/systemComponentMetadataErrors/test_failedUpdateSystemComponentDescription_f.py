"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentDescription import *

class Test_failedUpdateSystemComponentDescription_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentDescription

            attribute:
                failedUpdateSystemComponentDescription: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemComponentDescription(self, readOnly: bool = False):
        return FailedUpdateSystemComponentDescription(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateSystemComponentDescription",
            event="failed update system component description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentDescription",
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
            self.failedUpdateSystemComponentDescription = self.build_failedUpdateSystemComponentDescription()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentDescription.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentDescription.targetId == 55
        assert self.failedUpdateSystemComponentDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentDescription.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentDescription.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentDescription.targetSystemId == source.systemId

        assert self.failedUpdateSystemComponentDescription.treat() == True
        assert self.failedUpdateSystemComponentDescription.processed == True
        assert self.failedUpdateSystemComponentDescription.untreat() == True
        assert self.failedUpdateSystemComponentDescription.processed == False

        assert self.failedUpdateSystemComponentDescription.lock() == True
        assert self.failedUpdateSystemComponentDescription.set_target_from_instance(source) == False
        assert self.failedUpdateSystemComponentDescription.update({"targetId": 1}) == False
        assert self.failedUpdateSystemComponentDescription.unlock() == True
        assert self.failedUpdateSystemComponentDescription.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemComponentDescription
        except FailedUpdateSystemComponentDescription as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(Error):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(Event):
            raise self.failedUpdateSystemComponentDescription
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemComponentDescription

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemComponentDescription

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemComponentDescription.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemComponentDescription.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemComponentDescription
        assert received.checksum == self.failedUpdateSystemComponentDescription.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedUpdateSystemComponentDescription(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemComponentDescription.to_bytes()) == True
        assert target == self.failedUpdateSystemComponentDescription

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemComponentDescription.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedUpdateSystemComponentDescription = FailedUpdateSystemComponentDescription(readOnly=False)
            assert alteredFailedUpdateSystemComponentDescription.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemComponentDescription.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemComponentDescription.clone(readOnly=False)
        assert clone != self.failedUpdateSystemComponentDescription

        clone._uuid = self.failedUpdateSystemComponentDescription.uuid
        clone._instantiationDatetime = self.failedUpdateSystemComponentDescription.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemComponentDescription.lastModificationDatetime
        assert clone == self.failedUpdateSystemComponentDescription
        assert self.failedUpdateSystemComponentDescription.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemComponentDescription.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemComponentDescription(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemComponentDescription.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemComponentDescription.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemComponentDescription.checksum
