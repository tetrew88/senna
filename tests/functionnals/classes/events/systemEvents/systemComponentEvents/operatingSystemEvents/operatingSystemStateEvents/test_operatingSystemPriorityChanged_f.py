"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemPriorityChanged import *

class Test_operatingSystemPriorityChanged_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemPriorityChanged

            attribute:
                operatingSystemPriorityChanged: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemPriorityChanged(self, readOnly: bool = False):
        return OperatingSystemPriorityChanged(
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
            eventType="operatingSystemPriorityChanged",
            event="operating system priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemPriorityChanged",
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
            self.operatingSystemPriorityChanged = self.build_operatingSystemPriorityChanged()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemPriorityChanged.set_target_from_instance(source) == True
        assert self.operatingSystemPriorityChanged.targetId == 55
        assert self.operatingSystemPriorityChanged.targetClassUuid == source.uuid
        assert self.operatingSystemPriorityChanged.targetComponentName == source.componentName
        assert self.operatingSystemPriorityChanged.targetComponentType == source.componentType
        assert self.operatingSystemPriorityChanged.targetSystemId == source.systemId
        assert self.operatingSystemPriorityChanged.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemPriorityChanged.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemPriorityChanged.treat() == True
        assert self.operatingSystemPriorityChanged.processed == True
        assert self.operatingSystemPriorityChanged.untreat() == True
        assert self.operatingSystemPriorityChanged.processed == False

        assert self.operatingSystemPriorityChanged.lock() == True
        assert self.operatingSystemPriorityChanged.set_target_from_instance(source) == False
        assert self.operatingSystemPriorityChanged.update({"targetId": 1}) == False
        assert self.operatingSystemPriorityChanged.unlock() == True
        assert self.operatingSystemPriorityChanged.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemPriorityChanged
        except OperatingSystemPriorityChanged as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateChanged):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(OperatingSystemStateEvent):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(SystemComponentPriorityChanged):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(Event):
            raise self.operatingSystemPriorityChanged
        with self.assertRaises(Exception):
            raise self.operatingSystemPriorityChanged

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemPriorityChanged

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemPriorityChanged.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemPriorityChanged.__init_from_json__(received.to_json())

        assert received == self.operatingSystemPriorityChanged
        assert received.checksum == self.operatingSystemPriorityChanged.checksum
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

        target = OperatingSystemPriorityChanged(readOnly=False)
        assert target.from_bytes(self.operatingSystemPriorityChanged.to_bytes()) == True
        assert target == self.operatingSystemPriorityChanged

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemPriorityChanged.to_dict()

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
            alteredOperatingSystemPriorityChanged = OperatingSystemPriorityChanged(readOnly=False)
            assert alteredOperatingSystemPriorityChanged.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemPriorityChanged.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemPriorityChanged.clone(readOnly=False)
        assert clone != self.operatingSystemPriorityChanged

        clone._uuid = self.operatingSystemPriorityChanged.uuid
        clone._instantiationDatetime = self.operatingSystemPriorityChanged.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemPriorityChanged.lastModificationDatetime
        assert clone == self.operatingSystemPriorityChanged
        assert self.operatingSystemPriorityChanged.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemPriorityChanged.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemPriorityChanged(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemPriorityChanged.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemPriorityChanged.to_dict()) == True
        assert target.checksum == self.operatingSystemPriorityChanged.checksum
