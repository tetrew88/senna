"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemLocked import *

class Test_operatingSystemLocked_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemLocked

            attribute:
                operatingSystemLocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemLocked(self, readOnly: bool = False):
        return OperatingSystemLocked(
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
            eventType="operatingSystemLocked",
            event="operating system locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLocked",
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
            self.operatingSystemLocked = self.build_operatingSystemLocked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemLocked.set_target_from_instance(source) == True
        assert self.operatingSystemLocked.targetId == 55
        assert self.operatingSystemLocked.targetClassUuid == source.uuid
        assert self.operatingSystemLocked.targetComponentName == source.componentName
        assert self.operatingSystemLocked.targetComponentType == source.componentType
        assert self.operatingSystemLocked.targetSystemId == source.systemId
        assert self.operatingSystemLocked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLocked.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemLocked.treat() == True
        assert self.operatingSystemLocked.processed == True
        assert self.operatingSystemLocked.untreat() == True
        assert self.operatingSystemLocked.processed == False

        assert self.operatingSystemLocked.lock() == True
        assert self.operatingSystemLocked.set_target_from_instance(source) == False
        assert self.operatingSystemLocked.update({"targetId": 1}) == False
        assert self.operatingSystemLocked.unlock() == True
        assert self.operatingSystemLocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemLocked
        except OperatingSystemLocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateChanged):
            raise self.operatingSystemLocked
        with self.assertRaises(OperatingSystemStateEvent):
            raise self.operatingSystemLocked
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemLocked
        with self.assertRaises(SystemComponentLocked):
            raise self.operatingSystemLocked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.operatingSystemLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.operatingSystemLocked
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemLocked
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemLocked
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemLocked
        with self.assertRaises(Event):
            raise self.operatingSystemLocked
        with self.assertRaises(Exception):
            raise self.operatingSystemLocked

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemLocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemLocked.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemLocked.__init_from_json__(received.to_json())

        assert received == self.operatingSystemLocked
        assert received.checksum == self.operatingSystemLocked.checksum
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

        target = OperatingSystemLocked(readOnly=False)
        assert target.from_bytes(self.operatingSystemLocked.to_bytes()) == True
        assert target == self.operatingSystemLocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemLocked.to_dict()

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
            alteredOperatingSystemLocked = OperatingSystemLocked(readOnly=False)
            assert alteredOperatingSystemLocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemLocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemLocked.clone(readOnly=False)
        assert clone != self.operatingSystemLocked

        clone._uuid = self.operatingSystemLocked.uuid
        clone._instantiationDatetime = self.operatingSystemLocked.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemLocked.lastModificationDatetime
        assert clone == self.operatingSystemLocked
        assert self.operatingSystemLocked.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemLocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemLocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemLocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemLocked.to_dict()) == True
        assert target.checksum == self.operatingSystemLocked.checksum
