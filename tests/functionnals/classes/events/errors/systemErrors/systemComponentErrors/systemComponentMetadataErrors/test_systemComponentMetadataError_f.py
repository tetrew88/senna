"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.systemComponentMetadataError import *

class Test_systemComponentMetadataError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentMetadataError

            attribute:
                systemComponentMetadataError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentMetadataError(self, readOnly: bool = False):
        return SystemComponentMetadataError(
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
            eventType="systemComponentMetadataError",
            event="system component metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentMetadataError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentMetadataError",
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
            self.systemComponentMetadataError = self.build_systemComponentMetadataError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentMetadataError.set_target_from_instance(source) == True
        assert self.systemComponentMetadataError.targetId == 55
        assert self.systemComponentMetadataError.targetClassUuid == source.uuid
        assert self.systemComponentMetadataError.targetComponentName == source.componentName
        assert self.systemComponentMetadataError.targetComponentType == source.componentType
        assert self.systemComponentMetadataError.targetSystemId == source.systemId

        assert self.systemComponentMetadataError.treat() == True
        assert self.systemComponentMetadataError.processed == True
        assert self.systemComponentMetadataError.untreat() == True
        assert self.systemComponentMetadataError.processed == False

        assert self.systemComponentMetadataError.lock() == True
        assert self.systemComponentMetadataError.set_target_from_instance(source) == False
        assert self.systemComponentMetadataError.update({"targetId": 1}) == False
        assert self.systemComponentMetadataError.unlock() == True
        assert self.systemComponentMetadataError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentMetadataError
        except SystemComponentMetadataError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.systemComponentMetadataError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentMetadataError
        with self.assertRaises(ClassMetadataError):
            raise self.systemComponentMetadataError
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemComponentMetadataError
        with self.assertRaises(ClassError):
            raise self.systemComponentMetadataError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentMetadataError
        with self.assertRaises(Error):
            raise self.systemComponentMetadataError
        with self.assertRaises(Event):
            raise self.systemComponentMetadataError
        with self.assertRaises(Exception):
            raise self.systemComponentMetadataError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentMetadataError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentMetadataError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentMetadataError.__init_from_json__(received.to_json())

        assert received == self.systemComponentMetadataError
        assert received.checksum == self.systemComponentMetadataError.checksum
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

        target = SystemComponentMetadataError(readOnly=False)
        assert target.from_bytes(self.systemComponentMetadataError.to_bytes()) == True
        assert target == self.systemComponentMetadataError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentMetadataError.to_dict()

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
            alteredSystemComponentMetadataError = SystemComponentMetadataError(readOnly=False)
            assert alteredSystemComponentMetadataError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentMetadataError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentMetadataError.clone(readOnly=False)
        assert clone != self.systemComponentMetadataError

        clone._uuid = self.systemComponentMetadataError.uuid
        clone._instantiationDatetime = self.systemComponentMetadataError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentMetadataError.lastModificationDatetime
        assert clone == self.systemComponentMetadataError
        assert self.systemComponentMetadataError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentMetadataError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentMetadataError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentMetadataError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentMetadataError.to_dict()) == True
        assert target.checksum == self.systemComponentMetadataError.checksum
