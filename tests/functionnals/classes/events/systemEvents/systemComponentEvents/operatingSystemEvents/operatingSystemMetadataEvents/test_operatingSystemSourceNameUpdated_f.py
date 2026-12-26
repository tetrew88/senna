"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemSourceNameUpdated import *

class Test_operatingSystemSourceNameUpdated_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemSourceNameUpdated

            attribute:
                operatingSystemSourceNameUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemSourceNameUpdated(self, readOnly: bool = False):
        return OperatingSystemSourceNameUpdated(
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
            eventType="operatingSystemSourceNameUpdated",
            event="operating system source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSourceNameUpdated",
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
            self.operatingSystemSourceNameUpdated = self.build_operatingSystemSourceNameUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemSourceNameUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemSourceNameUpdated.targetId == 55
        assert self.operatingSystemSourceNameUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemSourceNameUpdated.targetComponentName == source.componentName
        assert self.operatingSystemSourceNameUpdated.targetComponentType == source.componentType
        assert self.operatingSystemSourceNameUpdated.targetSystemId == source.systemId
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemSourceNameUpdated.treat() == True
        assert self.operatingSystemSourceNameUpdated.processed == True
        assert self.operatingSystemSourceNameUpdated.untreat() == True
        assert self.operatingSystemSourceNameUpdated.processed == False

        assert self.operatingSystemSourceNameUpdated.lock() == True
        assert self.operatingSystemSourceNameUpdated.set_target_from_instance(source) == False
        assert self.operatingSystemSourceNameUpdated.update({"targetId": 1}) == False
        assert self.operatingSystemSourceNameUpdated.unlock() == True
        assert self.operatingSystemSourceNameUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemSourceNameUpdated
        except OperatingSystemSourceNameUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemMetadataEvent):
            raise self.operatingSystemSourceNameUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemSourceNameUpdated
        with self.assertRaises(SystemComponentSourceNameUpdated):
            raise self.operatingSystemSourceNameUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.operatingSystemSourceNameUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.operatingSystemSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemSourceNameUpdated
        with self.assertRaises(Event):
            raise self.operatingSystemSourceNameUpdated
        with self.assertRaises(Exception):
            raise self.operatingSystemSourceNameUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemSourceNameUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemSourceNameUpdated.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemSourceNameUpdated.__init_from_json__(received.to_json())

        assert received == self.operatingSystemSourceNameUpdated
        assert received.checksum == self.operatingSystemSourceNameUpdated.checksum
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

        target = OperatingSystemSourceNameUpdated(readOnly=False)
        assert target.from_bytes(self.operatingSystemSourceNameUpdated.to_bytes()) == True
        assert target == self.operatingSystemSourceNameUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemSourceNameUpdated.to_dict()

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
            alteredOperatingSystemSourceNameUpdated = OperatingSystemSourceNameUpdated(readOnly=False)
            assert alteredOperatingSystemSourceNameUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemSourceNameUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemSourceNameUpdated.clone(readOnly=False)
        assert clone != self.operatingSystemSourceNameUpdated

        clone._uuid = self.operatingSystemSourceNameUpdated.uuid
        clone._instantiationDatetime = self.operatingSystemSourceNameUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemSourceNameUpdated.lastModificationDatetime
        assert clone == self.operatingSystemSourceNameUpdated
        assert self.operatingSystemSourceNameUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemSourceNameUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemSourceNameUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemSourceNameUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemSourceNameUpdated.to_dict()) == True
        assert target.checksum == self.operatingSystemSourceNameUpdated.checksum
