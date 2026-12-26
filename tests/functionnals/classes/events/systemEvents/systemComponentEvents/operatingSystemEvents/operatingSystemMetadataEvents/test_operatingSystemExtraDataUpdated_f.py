"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemExtraDataUpdated import *

class Test_operatingSystemExtraDataUpdated_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemExtraDataUpdated

            attribute:
                operatingSystemExtraDataUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemExtraDataUpdated(self, readOnly: bool = False):
        return OperatingSystemExtraDataUpdated(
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
            eventType="operatingSystemExtraDataUpdated",
            event="operating system extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemExtraDataUpdated",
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
            self.operatingSystemExtraDataUpdated = self.build_operatingSystemExtraDataUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemExtraDataUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemExtraDataUpdated.targetId == 55
        assert self.operatingSystemExtraDataUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemExtraDataUpdated.targetComponentName == source.componentName
        assert self.operatingSystemExtraDataUpdated.targetComponentType == source.componentType
        assert self.operatingSystemExtraDataUpdated.targetSystemId == source.systemId
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemExtraDataUpdated.treat() == True
        assert self.operatingSystemExtraDataUpdated.processed == True
        assert self.operatingSystemExtraDataUpdated.untreat() == True
        assert self.operatingSystemExtraDataUpdated.processed == False

        assert self.operatingSystemExtraDataUpdated.lock() == True
        assert self.operatingSystemExtraDataUpdated.set_target_from_instance(source) == False
        assert self.operatingSystemExtraDataUpdated.update({"targetId": 1}) == False
        assert self.operatingSystemExtraDataUpdated.unlock() == True
        assert self.operatingSystemExtraDataUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemExtraDataUpdated
        except OperatingSystemExtraDataUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemMetadataEvent):
            raise self.operatingSystemExtraDataUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemExtraDataUpdated
        with self.assertRaises(SystemComponentExtraDataUpdated):
            raise self.operatingSystemExtraDataUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.operatingSystemExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.operatingSystemExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemExtraDataUpdated
        with self.assertRaises(Event):
            raise self.operatingSystemExtraDataUpdated
        with self.assertRaises(Exception):
            raise self.operatingSystemExtraDataUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemExtraDataUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemExtraDataUpdated.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemExtraDataUpdated.__init_from_json__(received.to_json())

        assert received == self.operatingSystemExtraDataUpdated
        assert received.checksum == self.operatingSystemExtraDataUpdated.checksum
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

        target = OperatingSystemExtraDataUpdated(readOnly=False)
        assert target.from_bytes(self.operatingSystemExtraDataUpdated.to_bytes()) == True
        assert target == self.operatingSystemExtraDataUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemExtraDataUpdated.to_dict()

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
            alteredOperatingSystemExtraDataUpdated = OperatingSystemExtraDataUpdated(readOnly=False)
            assert alteredOperatingSystemExtraDataUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemExtraDataUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemExtraDataUpdated.clone(readOnly=False)
        assert clone != self.operatingSystemExtraDataUpdated

        clone._uuid = self.operatingSystemExtraDataUpdated.uuid
        clone._instantiationDatetime = self.operatingSystemExtraDataUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemExtraDataUpdated.lastModificationDatetime
        assert clone == self.operatingSystemExtraDataUpdated
        assert self.operatingSystemExtraDataUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemExtraDataUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemExtraDataUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemExtraDataUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemExtraDataUpdated.to_dict()) == True
        assert target.checksum == self.operatingSystemExtraDataUpdated.checksum
