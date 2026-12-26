"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemActivated import *

class Test_operatingSystemActivated_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemActivated

            attribute:
                operatingSystemActivated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemActivated(self, readOnly: bool = False):
        return OperatingSystemActivated(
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
            eventType="operatingSystemActivated",
            event="operating system activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemActivated",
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
            self.operatingSystemActivated = self.build_operatingSystemActivated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemActivated.set_target_from_instance(source) == True
        assert self.operatingSystemActivated.targetId == 55
        assert self.operatingSystemActivated.targetClassUuid == source.uuid
        assert self.operatingSystemActivated.targetComponentName == source.componentName
        assert self.operatingSystemActivated.targetComponentType == source.componentType
        assert self.operatingSystemActivated.targetSystemId == source.systemId
        assert self.operatingSystemActivated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemActivated.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemActivated.treat() == True
        assert self.operatingSystemActivated.processed == True
        assert self.operatingSystemActivated.untreat() == True
        assert self.operatingSystemActivated.processed == False

        assert self.operatingSystemActivated.lock() == True
        assert self.operatingSystemActivated.set_target_from_instance(source) == False
        assert self.operatingSystemActivated.update({"targetId": 1}) == False
        assert self.operatingSystemActivated.unlock() == True
        assert self.operatingSystemActivated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemActivated
        except OperatingSystemActivated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateChanged):
            raise self.operatingSystemActivated
        with self.assertRaises(OperatingSystemStateEvent):
            raise self.operatingSystemActivated
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemActivated
        with self.assertRaises(SystemComponentActivated):
            raise self.operatingSystemActivated
        with self.assertRaises(SystemComponentStateChanged):
            raise self.operatingSystemActivated
        with self.assertRaises(SystemComponentStateEvent):
            raise self.operatingSystemActivated
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemActivated
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemActivated
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemActivated
        with self.assertRaises(Event):
            raise self.operatingSystemActivated
        with self.assertRaises(Exception):
            raise self.operatingSystemActivated

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemActivated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemActivated.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemActivated.__init_from_json__(received.to_json())

        assert received == self.operatingSystemActivated
        assert received.checksum == self.operatingSystemActivated.checksum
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

        target = OperatingSystemActivated(readOnly=False)
        assert target.from_bytes(self.operatingSystemActivated.to_bytes()) == True
        assert target == self.operatingSystemActivated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemActivated.to_dict()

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
            alteredOperatingSystemActivated = OperatingSystemActivated(readOnly=False)
            assert alteredOperatingSystemActivated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemActivated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemActivated.clone(readOnly=False)
        assert clone != self.operatingSystemActivated

        clone._uuid = self.operatingSystemActivated.uuid
        clone._instantiationDatetime = self.operatingSystemActivated.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemActivated.lastModificationDatetime
        assert clone == self.operatingSystemActivated
        assert self.operatingSystemActivated.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemActivated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemActivated(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemActivated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemActivated.to_dict()) == True
        assert target.checksum == self.operatingSystemActivated.checksum
