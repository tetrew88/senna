"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentSourceName import *

class Test_failedUpdateSystemComponentSourceName_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentSourceName

            attribute:
                failedUpdateSystemComponentSourceName: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemComponentSourceName(self, readOnly: bool = False):
        return FailedUpdateSystemComponentSourceName(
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
            eventType="failedUpdateSystemComponentSourceName",
            event="failed update system component source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentSourceName",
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
            self.failedUpdateSystemComponentSourceName = self.build_failedUpdateSystemComponentSourceName()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentSourceName.targetId == 55
        assert self.failedUpdateSystemComponentSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentSourceName.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentSourceName.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentSourceName.targetSystemId == source.systemId

        assert self.failedUpdateSystemComponentSourceName.treat() == True
        assert self.failedUpdateSystemComponentSourceName.processed == True
        assert self.failedUpdateSystemComponentSourceName.untreat() == True
        assert self.failedUpdateSystemComponentSourceName.processed == False

        assert self.failedUpdateSystemComponentSourceName.lock() == True
        assert self.failedUpdateSystemComponentSourceName.set_target_from_instance(source) == False
        assert self.failedUpdateSystemComponentSourceName.update({"targetId": 1}) == False
        assert self.failedUpdateSystemComponentSourceName.unlock() == True
        assert self.failedUpdateSystemComponentSourceName.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemComponentSourceName
        except FailedUpdateSystemComponentSourceName as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(Error):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(Event):
            raise self.failedUpdateSystemComponentSourceName
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemComponentSourceName

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemComponentSourceName

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemComponentSourceName.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemComponentSourceName.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemComponentSourceName
        assert received.checksum == self.failedUpdateSystemComponentSourceName.checksum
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

        target = FailedUpdateSystemComponentSourceName(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemComponentSourceName.to_bytes()) == True
        assert target == self.failedUpdateSystemComponentSourceName

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemComponentSourceName.to_dict()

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
            alteredFailedUpdateSystemComponentSourceName = FailedUpdateSystemComponentSourceName(readOnly=False)
            assert alteredFailedUpdateSystemComponentSourceName.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemComponentSourceName.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemComponentSourceName.clone(readOnly=False)
        assert clone != self.failedUpdateSystemComponentSourceName

        clone._uuid = self.failedUpdateSystemComponentSourceName.uuid
        clone._instantiationDatetime = self.failedUpdateSystemComponentSourceName.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemComponentSourceName.lastModificationDatetime
        assert clone == self.failedUpdateSystemComponentSourceName
        assert self.failedUpdateSystemComponentSourceName.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemComponentSourceName.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemComponentSourceName(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemComponentSourceName.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemComponentSourceName.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemComponentSourceName.checksum
