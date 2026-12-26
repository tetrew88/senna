"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsUpdated import *

class Test_operatingSystemTagsUpdated_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagsUpdated

            attribute:
                operatingSystemTagsUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemTagsUpdated(self, readOnly: bool = False):
        return OperatingSystemTagsUpdated(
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
            eventType="operatingSystemTagsUpdated",
            event="operating system tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagsUpdated",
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
            self.operatingSystemTagsUpdated = self.build_operatingSystemTagsUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemTagsUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemTagsUpdated.targetId == 55
        assert self.operatingSystemTagsUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemTagsUpdated.targetComponentName == source.componentName
        assert self.operatingSystemTagsUpdated.targetComponentType == source.componentType
        assert self.operatingSystemTagsUpdated.targetSystemId == source.systemId
        assert self.operatingSystemTagsUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemTagsUpdated.treat() == True
        assert self.operatingSystemTagsUpdated.processed == True
        assert self.operatingSystemTagsUpdated.untreat() == True
        assert self.operatingSystemTagsUpdated.processed == False

        assert self.operatingSystemTagsUpdated.lock() == True
        assert self.operatingSystemTagsUpdated.set_target_from_instance(source) == False
        assert self.operatingSystemTagsUpdated.update({"targetId": 1}) == False
        assert self.operatingSystemTagsUpdated.unlock() == True
        assert self.operatingSystemTagsUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemTagsUpdated
        except OperatingSystemTagsUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemTagsEvent):
            raise self.operatingSystemTagsUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemTagsUpdated
        with self.assertRaises(SystemComponentTagsUpdated):
            raise self.operatingSystemTagsUpdated
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.operatingSystemTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise self.operatingSystemTagsUpdated
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemTagsUpdated
        with self.assertRaises(Event):
            raise self.operatingSystemTagsUpdated
        with self.assertRaises(Exception):
            raise self.operatingSystemTagsUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemTagsUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemTagsUpdated.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemTagsUpdated.__init_from_json__(received.to_json())

        assert received == self.operatingSystemTagsUpdated
        assert received.checksum == self.operatingSystemTagsUpdated.checksum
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

        target = OperatingSystemTagsUpdated(readOnly=False)
        assert target.from_bytes(self.operatingSystemTagsUpdated.to_bytes()) == True
        assert target == self.operatingSystemTagsUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemTagsUpdated.to_dict()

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
            alteredOperatingSystemTagsUpdated = OperatingSystemTagsUpdated(readOnly=False)
            assert alteredOperatingSystemTagsUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemTagsUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemTagsUpdated.clone(readOnly=False)
        assert clone != self.operatingSystemTagsUpdated

        clone._uuid = self.operatingSystemTagsUpdated.uuid
        clone._instantiationDatetime = self.operatingSystemTagsUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemTagsUpdated.lastModificationDatetime
        assert clone == self.operatingSystemTagsUpdated
        assert self.operatingSystemTagsUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemTagsUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemTagsUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemTagsUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemTagsUpdated.to_dict()) == True
        assert target.checksum == self.operatingSystemTagsUpdated.checksum
