"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemIdentityUpdated import *

class Test_operatingSystemIdentityUpdated_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemIdentityUpdated

            attribute:
                operatingSystemIdentityUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemIdentityUpdated(self, readOnly: bool = False):
        return OperatingSystemIdentityUpdated(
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
            eventType="operatingSystemIdentityUpdated",
            event="operating system identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemIdentityUpdated",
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
            self.operatingSystemIdentityUpdated = self.build_operatingSystemIdentityUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemIdentityUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemIdentityUpdated.targetId == 55
        assert self.operatingSystemIdentityUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemIdentityUpdated.targetComponentName == source.componentName
        assert self.operatingSystemIdentityUpdated.targetComponentType == source.componentType
        assert self.operatingSystemIdentityUpdated.targetSystemId == source.systemId
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemIdentityUpdated.treat() == True
        assert self.operatingSystemIdentityUpdated.processed == True
        assert self.operatingSystemIdentityUpdated.untreat() == True
        assert self.operatingSystemIdentityUpdated.processed == False

        assert self.operatingSystemIdentityUpdated.lock() == True
        assert self.operatingSystemIdentityUpdated.set_target_from_instance(source) == False
        assert self.operatingSystemIdentityUpdated.update({"targetId": 1}) == False
        assert self.operatingSystemIdentityUpdated.unlock() == True
        assert self.operatingSystemIdentityUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemIdentityUpdated
        except OperatingSystemIdentityUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemMetadataEvent):
            raise self.operatingSystemIdentityUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemIdentityUpdated
        with self.assertRaises(SystemComponentIdentityUpdated):
            raise self.operatingSystemIdentityUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.operatingSystemIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.operatingSystemIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemIdentityUpdated
        with self.assertRaises(Event):
            raise self.operatingSystemIdentityUpdated
        with self.assertRaises(Exception):
            raise self.operatingSystemIdentityUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemIdentityUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemIdentityUpdated.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemIdentityUpdated.__init_from_json__(received.to_json())

        assert received == self.operatingSystemIdentityUpdated
        assert received.checksum == self.operatingSystemIdentityUpdated.checksum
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

        target = OperatingSystemIdentityUpdated(readOnly=False)
        assert target.from_bytes(self.operatingSystemIdentityUpdated.to_bytes()) == True
        assert target == self.operatingSystemIdentityUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemIdentityUpdated.to_dict()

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
            alteredOperatingSystemIdentityUpdated = OperatingSystemIdentityUpdated(readOnly=False)
            assert alteredOperatingSystemIdentityUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemIdentityUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemIdentityUpdated.clone(readOnly=False)
        assert clone != self.operatingSystemIdentityUpdated

        clone._uuid = self.operatingSystemIdentityUpdated.uuid
        clone._instantiationDatetime = self.operatingSystemIdentityUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemIdentityUpdated.lastModificationDatetime
        assert clone == self.operatingSystemIdentityUpdated
        assert self.operatingSystemIdentityUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemIdentityUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemIdentityUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemIdentityUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemIdentityUpdated.to_dict()) == True
        assert target.checksum == self.operatingSystemIdentityUpdated.checksum
