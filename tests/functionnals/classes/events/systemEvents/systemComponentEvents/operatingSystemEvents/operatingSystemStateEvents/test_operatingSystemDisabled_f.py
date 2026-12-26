"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemDisabled import *

class Test_operatingSystemDisabled_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemDisabled

            attribute:
                operatingSystemDisabled: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemDisabled(self, readOnly: bool = False):
        return OperatingSystemDisabled(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="operatingSystemDisabled",
            event="operating system disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemDisabled",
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
            self.operatingSystemDisabled = self.build_operatingSystemDisabled()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemDisabled.set_target_from_instance(source) == True
        assert self.operatingSystemDisabled.targetId == 55
        assert self.operatingSystemDisabled.targetClassUuid == source.uuid
        assert self.operatingSystemDisabled.targetComponentName == source.componentName
        assert self.operatingSystemDisabled.targetComponentType == source.componentType
        assert self.operatingSystemDisabled.targetSystemId == source.systemId
        assert self.operatingSystemDisabled.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDisabled.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemDisabled.treat() == True
        assert self.operatingSystemDisabled.processed == True
        assert self.operatingSystemDisabled.untreat() == True
        assert self.operatingSystemDisabled.processed == False

        assert self.operatingSystemDisabled.lock() == True
        assert self.operatingSystemDisabled.set_target_from_instance(source) == False
        assert self.operatingSystemDisabled.update({"targetId": 1}) == False
        assert self.operatingSystemDisabled.unlock() == True
        assert self.operatingSystemDisabled.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemDisabled
        except OperatingSystemDisabled as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateChanged):
            raise self.operatingSystemDisabled
        with self.assertRaises(OperatingSystemStateEvent):
            raise self.operatingSystemDisabled
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemDisabled
        with self.assertRaises(SystemComponentDisabled):
            raise self.operatingSystemDisabled
        with self.assertRaises(SystemComponentStateChanged):
            raise self.operatingSystemDisabled
        with self.assertRaises(SystemComponentStateEvent):
            raise self.operatingSystemDisabled
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemDisabled
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemDisabled
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemDisabled
        with self.assertRaises(Event):
            raise self.operatingSystemDisabled
        with self.assertRaises(Exception):
            raise self.operatingSystemDisabled

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemDisabled

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemDisabled.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemDisabled.__init_from_json__(received.to_json())

        assert received == self.operatingSystemDisabled
        assert received.checksum == self.operatingSystemDisabled.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = OperatingSystemDisabled(readOnly=False)
        assert target.from_bytes(self.operatingSystemDisabled.to_bytes()) == True
        assert target == self.operatingSystemDisabled

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemDisabled.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredOperatingSystemDisabled = OperatingSystemDisabled(readOnly=False)
            assert alteredOperatingSystemDisabled.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemDisabled.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemDisabled.clone(readOnly=False)
        assert clone != self.operatingSystemDisabled

        clone._uuid = self.operatingSystemDisabled.uuid
        clone._instantiationDatetime = self.operatingSystemDisabled.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemDisabled.lastModificationDatetime
        assert clone == self.operatingSystemDisabled
        assert self.operatingSystemDisabled.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemDisabled.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemDisabled(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemDisabled.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemDisabled.to_dict()) == True
        assert target.checksum == self.operatingSystemDisabled.checksum
