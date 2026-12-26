"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagAdded import *

class Test_operatingSystemTagAdded_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagAdded

            attribute:
                operatingSystemTagAdded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemTagAdded(self, readOnly: bool = False):
        return OperatingSystemTagAdded(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="operatingSystemTagAdded",
            event="operating system tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagAdded",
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
            self.operatingSystemTagAdded = self.build_operatingSystemTagAdded()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemTagAdded.set_target_from_instance(source) == True
        assert self.operatingSystemTagAdded.targetId == 55
        assert self.operatingSystemTagAdded.targetClassUuid == source.uuid
        assert self.operatingSystemTagAdded.targetComponentName == source.componentName
        assert self.operatingSystemTagAdded.targetComponentType == source.componentType
        assert self.operatingSystemTagAdded.targetSystemId == source.systemId
        assert self.operatingSystemTagAdded.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagAdded.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemTagAdded.treat() == True
        assert self.operatingSystemTagAdded.processed == True
        assert self.operatingSystemTagAdded.untreat() == True
        assert self.operatingSystemTagAdded.processed == False

        assert self.operatingSystemTagAdded.lock() == True
        assert self.operatingSystemTagAdded.set_target_from_instance(source) == False
        assert self.operatingSystemTagAdded.update({"targetId": 1}) == False
        assert self.operatingSystemTagAdded.unlock() == True
        assert self.operatingSystemTagAdded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemTagAdded
        except OperatingSystemTagAdded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemTagsEvent):
            raise self.operatingSystemTagAdded
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemTagAdded
        with self.assertRaises(SystemComponentTagAdded):
            raise self.operatingSystemTagAdded
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.operatingSystemTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise self.operatingSystemTagAdded
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemTagAdded
        with self.assertRaises(Event):
            raise self.operatingSystemTagAdded
        with self.assertRaises(Exception):
            raise self.operatingSystemTagAdded

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemTagAdded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemTagAdded.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemTagAdded.__init_from_json__(received.to_json())

        assert received == self.operatingSystemTagAdded
        assert received.checksum == self.operatingSystemTagAdded.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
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

        target = OperatingSystemTagAdded(readOnly=False)
        assert target.from_bytes(self.operatingSystemTagAdded.to_bytes()) == True
        assert target == self.operatingSystemTagAdded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemTagAdded.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
            alteredOperatingSystemTagAdded = OperatingSystemTagAdded(readOnly=False)
            assert alteredOperatingSystemTagAdded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemTagAdded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemTagAdded.clone(readOnly=False)
        assert clone != self.operatingSystemTagAdded

        clone._uuid = self.operatingSystemTagAdded.uuid
        clone._instantiationDatetime = self.operatingSystemTagAdded.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemTagAdded.lastModificationDatetime
        assert clone == self.operatingSystemTagAdded
        assert self.operatingSystemTagAdded.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemTagAdded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemTagAdded(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemTagAdded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemTagAdded.to_dict()) == True
        assert target.checksum == self.operatingSystemTagAdded.checksum
