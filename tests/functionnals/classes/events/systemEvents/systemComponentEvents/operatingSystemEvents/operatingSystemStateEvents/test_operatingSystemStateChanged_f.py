"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateChanged import *

class Test_operatingSystemStateChanged_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemStateChanged

            attribute:
                operatingSystemStateChanged: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemStateChanged(self, readOnly: bool = False):
        return OperatingSystemStateChanged(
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
            eventType="operatingSystemStateChanged",
            event="operating system state changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStateChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStateChanged",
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
            self.operatingSystemStateChanged = self.build_operatingSystemStateChanged()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemStateChanged.set_target_from_instance(source) == True
        assert self.operatingSystemStateChanged.targetId == 55
        assert self.operatingSystemStateChanged.targetClassUuid == source.uuid
        assert self.operatingSystemStateChanged.targetComponentName == source.componentName
        assert self.operatingSystemStateChanged.targetComponentType == source.componentType
        assert self.operatingSystemStateChanged.targetSystemId == source.systemId
        assert self.operatingSystemStateChanged.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStateChanged.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemStateChanged.treat() == True
        assert self.operatingSystemStateChanged.processed == True
        assert self.operatingSystemStateChanged.untreat() == True
        assert self.operatingSystemStateChanged.processed == False

        assert self.operatingSystemStateChanged.lock() == True
        assert self.operatingSystemStateChanged.set_target_from_instance(source) == False
        assert self.operatingSystemStateChanged.update({"targetId": 1}) == False
        assert self.operatingSystemStateChanged.unlock() == True
        assert self.operatingSystemStateChanged.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemStateChanged
        except OperatingSystemStateChanged as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateEvent):
            raise self.operatingSystemStateChanged
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemStateChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise self.operatingSystemStateChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise self.operatingSystemStateChanged
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemStateChanged
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemStateChanged
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemStateChanged
        with self.assertRaises(Event):
            raise self.operatingSystemStateChanged
        with self.assertRaises(Exception):
            raise self.operatingSystemStateChanged

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemStateChanged

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemStateChanged.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemStateChanged.__init_from_json__(received.to_json())

        assert received == self.operatingSystemStateChanged
        assert received.checksum == self.operatingSystemStateChanged.checksum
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

        target = OperatingSystemStateChanged(readOnly=False)
        assert target.from_bytes(self.operatingSystemStateChanged.to_bytes()) == True
        assert target == self.operatingSystemStateChanged

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemStateChanged.to_dict()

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
            alteredOperatingSystemStateChanged = OperatingSystemStateChanged(readOnly=False)
            assert alteredOperatingSystemStateChanged.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemStateChanged.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemStateChanged.clone(readOnly=False)
        assert clone != self.operatingSystemStateChanged

        clone._uuid = self.operatingSystemStateChanged.uuid
        clone._instantiationDatetime = self.operatingSystemStateChanged.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemStateChanged.lastModificationDatetime
        assert clone == self.operatingSystemStateChanged
        assert self.operatingSystemStateChanged.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemStateChanged.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemStateChanged(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemStateChanged.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemStateChanged.to_dict()) == True
        assert target.checksum == self.operatingSystemStateChanged.checksum
