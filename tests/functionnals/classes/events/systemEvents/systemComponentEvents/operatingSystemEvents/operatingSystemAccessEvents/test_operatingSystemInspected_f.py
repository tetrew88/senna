"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemInspected import *

class Test_operatingSystemInspected_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemInspected

            attribute:
                operatingSystemInspected: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemInspected(self, readOnly: bool = False):
        return OperatingSystemInspected(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="operatingSystemInspected",
            event="operating system inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemInspected",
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
            self.operatingSystemInspected = self.build_operatingSystemInspected()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemInspected.set_target_from_instance(source) == True
        assert self.operatingSystemInspected.targetId == 55
        assert self.operatingSystemInspected.targetClassUuid == source.uuid
        assert self.operatingSystemInspected.targetComponentName == source.componentName
        assert self.operatingSystemInspected.targetComponentType == source.componentType
        assert self.operatingSystemInspected.targetSystemId == source.systemId
        assert self.operatingSystemInspected.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInspected.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemInspected.treat() == True
        assert self.operatingSystemInspected.processed == True
        assert self.operatingSystemInspected.untreat() == True
        assert self.operatingSystemInspected.processed == False

        assert self.operatingSystemInspected.lock() == True
        assert self.operatingSystemInspected.set_target_from_instance(source) == False
        assert self.operatingSystemInspected.update({"targetId": 1}) == False
        assert self.operatingSystemInspected.unlock() == True
        assert self.operatingSystemInspected.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemInspected
        except OperatingSystemInspected as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemAccessEvent):
            raise self.operatingSystemInspected
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemInspected
        with self.assertRaises(SystemComponentInspected):
            raise self.operatingSystemInspected
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.operatingSystemInspected
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemInspected
        with self.assertRaises(ClassAccessEvent):
            raise self.operatingSystemInspected
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemInspected
        with self.assertRaises(Event):
            raise self.operatingSystemInspected
        with self.assertRaises(Exception):
            raise self.operatingSystemInspected

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemInspected

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemInspected.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemInspected.__init_from_json__(received.to_json())

        assert received == self.operatingSystemInspected
        assert received.checksum == self.operatingSystemInspected.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = OperatingSystemInspected(readOnly=False)
        assert target.from_bytes(self.operatingSystemInspected.to_bytes()) == True
        assert target == self.operatingSystemInspected

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemInspected.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredOperatingSystemInspected = OperatingSystemInspected(readOnly=False)
            assert alteredOperatingSystemInspected.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemInspected.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemInspected.clone(readOnly=False)
        assert clone != self.operatingSystemInspected

        clone._uuid = self.operatingSystemInspected.uuid
        clone._instantiationDatetime = self.operatingSystemInspected.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemInspected.lastModificationDatetime
        assert clone == self.operatingSystemInspected
        assert self.operatingSystemInspected.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemInspected.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemInspected(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemInspected.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemInspected.to_dict()) == True
        assert target.checksum == self.operatingSystemInspected.checksum
