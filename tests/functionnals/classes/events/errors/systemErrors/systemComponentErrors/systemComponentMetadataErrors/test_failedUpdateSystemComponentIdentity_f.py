"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentIdentity import *

class Test_failedUpdateSystemComponentIdentity_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentIdentity

            attribute:
                failedUpdateSystemComponentIdentity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemComponentIdentity(self, readOnly: bool = False):
        return FailedUpdateSystemComponentIdentity(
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
            eventType="failedUpdateSystemComponentIdentity",
            event="failed update system component identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentIdentity",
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
            self.failedUpdateSystemComponentIdentity = self.build_failedUpdateSystemComponentIdentity()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentIdentity.targetId == 55
        assert self.failedUpdateSystemComponentIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentIdentity.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentIdentity.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentIdentity.targetSystemId == source.systemId

        assert self.failedUpdateSystemComponentIdentity.treat() == True
        assert self.failedUpdateSystemComponentIdentity.processed == True
        assert self.failedUpdateSystemComponentIdentity.untreat() == True
        assert self.failedUpdateSystemComponentIdentity.processed == False

        assert self.failedUpdateSystemComponentIdentity.lock() == True
        assert self.failedUpdateSystemComponentIdentity.set_target_from_instance(source) == False
        assert self.failedUpdateSystemComponentIdentity.update({"targetId": 1}) == False
        assert self.failedUpdateSystemComponentIdentity.unlock() == True
        assert self.failedUpdateSystemComponentIdentity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemComponentIdentity
        except FailedUpdateSystemComponentIdentity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(Error):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(Event):
            raise self.failedUpdateSystemComponentIdentity
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemComponentIdentity

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemComponentIdentity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemComponentIdentity.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemComponentIdentity.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemComponentIdentity
        assert received.checksum == self.failedUpdateSystemComponentIdentity.checksum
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

        target = FailedUpdateSystemComponentIdentity(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemComponentIdentity.to_bytes()) == True
        assert target == self.failedUpdateSystemComponentIdentity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemComponentIdentity.to_dict()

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
            alteredFailedUpdateSystemComponentIdentity = FailedUpdateSystemComponentIdentity(readOnly=False)
            assert alteredFailedUpdateSystemComponentIdentity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemComponentIdentity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemComponentIdentity.clone(readOnly=False)
        assert clone != self.failedUpdateSystemComponentIdentity

        clone._uuid = self.failedUpdateSystemComponentIdentity.uuid
        clone._instantiationDatetime = self.failedUpdateSystemComponentIdentity.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemComponentIdentity.lastModificationDatetime
        assert clone == self.failedUpdateSystemComponentIdentity
        assert self.failedUpdateSystemComponentIdentity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemComponentIdentity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemComponentIdentity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemComponentIdentity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemComponentIdentity.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemComponentIdentity.checksum
