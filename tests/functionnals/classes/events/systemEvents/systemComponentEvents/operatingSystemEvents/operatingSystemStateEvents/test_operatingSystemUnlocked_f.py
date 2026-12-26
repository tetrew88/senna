"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemUnlocked import *

class Test_operatingSystemUnlocked_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemUnlocked

            attribute:
                operatingSystemUnlocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemUnlocked(self, readOnly: bool = False):
        return OperatingSystemUnlocked(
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
            eventType="operatingSystemUnlocked",
            event="operating system unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemUnlocked",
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
            self.operatingSystemUnlocked = self.build_operatingSystemUnlocked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemUnlocked.set_target_from_instance(source) == True
        assert self.operatingSystemUnlocked.targetId == 55
        assert self.operatingSystemUnlocked.targetClassUuid == source.uuid
        assert self.operatingSystemUnlocked.targetComponentName == source.componentName
        assert self.operatingSystemUnlocked.targetComponentType == source.componentType
        assert self.operatingSystemUnlocked.targetSystemId == source.systemId
        assert self.operatingSystemUnlocked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnlocked.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemUnlocked.treat() == True
        assert self.operatingSystemUnlocked.processed == True
        assert self.operatingSystemUnlocked.untreat() == True
        assert self.operatingSystemUnlocked.processed == False

        assert self.operatingSystemUnlocked.lock() == True
        assert self.operatingSystemUnlocked.set_target_from_instance(source) == False
        assert self.operatingSystemUnlocked.update({"targetId": 1}) == False
        assert self.operatingSystemUnlocked.unlock() == True
        assert self.operatingSystemUnlocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemUnlocked
        except OperatingSystemUnlocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateChanged):
            raise self.operatingSystemUnlocked
        with self.assertRaises(OperatingSystemStateEvent):
            raise self.operatingSystemUnlocked
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemUnlocked
        with self.assertRaises(SystemComponentUnlocked):
            raise self.operatingSystemUnlocked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.operatingSystemUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.operatingSystemUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemUnlocked
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemUnlocked
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemUnlocked
        with self.assertRaises(Event):
            raise self.operatingSystemUnlocked
        with self.assertRaises(Exception):
            raise self.operatingSystemUnlocked

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemUnlocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemUnlocked.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemUnlocked.__init_from_json__(received.to_json())

        assert received == self.operatingSystemUnlocked
        assert received.checksum == self.operatingSystemUnlocked.checksum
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

        target = OperatingSystemUnlocked(readOnly=False)
        assert target.from_bytes(self.operatingSystemUnlocked.to_bytes()) == True
        assert target == self.operatingSystemUnlocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemUnlocked.to_dict()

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
            alteredOperatingSystemUnlocked = OperatingSystemUnlocked(readOnly=False)
            assert alteredOperatingSystemUnlocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemUnlocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemUnlocked.clone(readOnly=False)
        assert clone != self.operatingSystemUnlocked

        clone._uuid = self.operatingSystemUnlocked.uuid
        clone._instantiationDatetime = self.operatingSystemUnlocked.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemUnlocked.lastModificationDatetime
        assert clone == self.operatingSystemUnlocked
        assert self.operatingSystemUnlocked.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemUnlocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemUnlocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemUnlocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemUnlocked.to_dict()) == True
        assert target.checksum == self.operatingSystemUnlocked.checksum
