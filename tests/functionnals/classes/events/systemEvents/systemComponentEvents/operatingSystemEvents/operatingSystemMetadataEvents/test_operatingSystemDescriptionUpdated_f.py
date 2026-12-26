"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemDescriptionUpdated import *

class Test_operatingSystemDescriptionUpdated_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemDescriptionUpdated

            attribute:
                operatingSystemDescriptionUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemDescriptionUpdated(self, readOnly: bool = False):
        return OperatingSystemDescriptionUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="operatingSystemDescriptionUpdated",
            event="operating system description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemDescriptionUpdated",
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
            self.operatingSystemDescriptionUpdated = self.build_operatingSystemDescriptionUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemDescriptionUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemDescriptionUpdated.targetId == 55
        assert self.operatingSystemDescriptionUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemDescriptionUpdated.targetComponentName == source.componentName
        assert self.operatingSystemDescriptionUpdated.targetComponentType == source.componentType
        assert self.operatingSystemDescriptionUpdated.targetSystemId == source.systemId
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemDescriptionUpdated.treat() == True
        assert self.operatingSystemDescriptionUpdated.processed == True
        assert self.operatingSystemDescriptionUpdated.untreat() == True
        assert self.operatingSystemDescriptionUpdated.processed == False

        assert self.operatingSystemDescriptionUpdated.lock() == True
        assert self.operatingSystemDescriptionUpdated.set_target_from_instance(source) == False
        assert self.operatingSystemDescriptionUpdated.update({"targetId": 1}) == False
        assert self.operatingSystemDescriptionUpdated.unlock() == True
        assert self.operatingSystemDescriptionUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemDescriptionUpdated
        except OperatingSystemDescriptionUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemMetadataEvent):
            raise self.operatingSystemDescriptionUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemDescriptionUpdated
        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise self.operatingSystemDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.operatingSystemDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.operatingSystemDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemDescriptionUpdated
        with self.assertRaises(Event):
            raise self.operatingSystemDescriptionUpdated
        with self.assertRaises(Exception):
            raise self.operatingSystemDescriptionUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemDescriptionUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemDescriptionUpdated.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemDescriptionUpdated.__init_from_json__(received.to_json())

        assert received == self.operatingSystemDescriptionUpdated
        assert received.checksum == self.operatingSystemDescriptionUpdated.checksum
        assert received.modifiedKeys == ["description"]
        assert received.metadataField == "description"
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

        target = OperatingSystemDescriptionUpdated(readOnly=False)
        assert target.from_bytes(self.operatingSystemDescriptionUpdated.to_bytes()) == True
        assert target == self.operatingSystemDescriptionUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemDescriptionUpdated.to_dict()

        for key, alteredValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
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
            alteredOperatingSystemDescriptionUpdated = OperatingSystemDescriptionUpdated(readOnly=False)
            assert alteredOperatingSystemDescriptionUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemDescriptionUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemDescriptionUpdated.clone(readOnly=False)
        assert clone != self.operatingSystemDescriptionUpdated

        clone._uuid = self.operatingSystemDescriptionUpdated.uuid
        clone._instantiationDatetime = self.operatingSystemDescriptionUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemDescriptionUpdated.lastModificationDatetime
        assert clone == self.operatingSystemDescriptionUpdated
        assert self.operatingSystemDescriptionUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemDescriptionUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemDescriptionUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemDescriptionUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemDescriptionUpdated.to_dict()) == True
        assert target.checksum == self.operatingSystemDescriptionUpdated.checksum
