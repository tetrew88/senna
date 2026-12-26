"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemDeserialized import *

class Test_operatingSystemDeserialized_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemDeserialized

            attribute:
                operatingSystemDeserialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemDeserialized(self, readOnly: bool = False):
        return OperatingSystemDeserialized(
            id=1,
            serializationFormat="json",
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
            eventType="operatingSystemDeserialized",
            event="operating system deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemDeserialized",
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
            self.operatingSystemDeserialized = self.build_operatingSystemDeserialized()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemDeserialized.set_target_from_instance(source) == True
        assert self.operatingSystemDeserialized.targetId == 55
        assert self.operatingSystemDeserialized.targetClassUuid == source.uuid
        assert self.operatingSystemDeserialized.targetComponentName == source.componentName
        assert self.operatingSystemDeserialized.targetComponentType == source.componentType
        assert self.operatingSystemDeserialized.targetSystemId == source.systemId
        assert self.operatingSystemDeserialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDeserialized.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemDeserialized.treat() == True
        assert self.operatingSystemDeserialized.processed == True
        assert self.operatingSystemDeserialized.untreat() == True
        assert self.operatingSystemDeserialized.processed == False

        assert self.operatingSystemDeserialized.lock() == True
        assert self.operatingSystemDeserialized.set_target_from_instance(source) == False
        assert self.operatingSystemDeserialized.update({"targetId": 1}) == False
        assert self.operatingSystemDeserialized.unlock() == True
        assert self.operatingSystemDeserialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemDeserialized
        except OperatingSystemDeserialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemSerializationEvent):
            raise self.operatingSystemDeserialized
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemDeserialized
        with self.assertRaises(SystemComponentDeserialized):
            raise self.operatingSystemDeserialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.operatingSystemDeserialized
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.operatingSystemDeserialized
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemDeserialized
        with self.assertRaises(Event):
            raise self.operatingSystemDeserialized
        with self.assertRaises(Exception):
            raise self.operatingSystemDeserialized

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemDeserialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemDeserialized.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemDeserialized.__init_from_json__(received.to_json())

        assert received == self.operatingSystemDeserialized
        assert received.checksum == self.operatingSystemDeserialized.checksum
        assert received.serializationFormat == "json"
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

        target = OperatingSystemDeserialized(readOnly=False)
        assert target.from_bytes(self.operatingSystemDeserialized.to_bytes()) == True
        assert target == self.operatingSystemDeserialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemDeserialized.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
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
            alteredOperatingSystemDeserialized = OperatingSystemDeserialized(readOnly=False)
            assert alteredOperatingSystemDeserialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemDeserialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemDeserialized.clone(readOnly=False)
        assert clone != self.operatingSystemDeserialized

        clone._uuid = self.operatingSystemDeserialized.uuid
        clone._instantiationDatetime = self.operatingSystemDeserialized.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemDeserialized.lastModificationDatetime
        assert clone == self.operatingSystemDeserialized
        assert self.operatingSystemDeserialized.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemDeserialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemDeserialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemDeserialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemDeserialized.to_dict()) == True
        assert target.checksum == self.operatingSystemDeserialized.checksum
