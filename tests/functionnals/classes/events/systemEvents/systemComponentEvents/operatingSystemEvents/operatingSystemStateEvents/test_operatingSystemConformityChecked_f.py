"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemConformityChecked import *

class Test_operatingSystemConformityChecked_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemConformityChecked

            attribute:
                operatingSystemConformityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemConformityChecked(self, readOnly: bool = False):
        return OperatingSystemConformityChecked(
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
            eventType="operatingSystemConformityChecked",
            event="operating system conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemConformityChecked",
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
            self.operatingSystemConformityChecked = self.build_operatingSystemConformityChecked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemConformityChecked.set_target_from_instance(source) == True
        assert self.operatingSystemConformityChecked.targetId == 55
        assert self.operatingSystemConformityChecked.targetClassUuid == source.uuid
        assert self.operatingSystemConformityChecked.targetComponentName == source.componentName
        assert self.operatingSystemConformityChecked.targetComponentType == source.componentType
        assert self.operatingSystemConformityChecked.targetSystemId == source.systemId
        assert self.operatingSystemConformityChecked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemConformityChecked.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemConformityChecked.treat() == True
        assert self.operatingSystemConformityChecked.processed == True
        assert self.operatingSystemConformityChecked.untreat() == True
        assert self.operatingSystemConformityChecked.processed == False

        assert self.operatingSystemConformityChecked.lock() == True
        assert self.operatingSystemConformityChecked.set_target_from_instance(source) == False
        assert self.operatingSystemConformityChecked.update({"targetId": 1}) == False
        assert self.operatingSystemConformityChecked.unlock() == True
        assert self.operatingSystemConformityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemConformityChecked
        except OperatingSystemConformityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateChanged):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(OperatingSystemStateEvent):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(SystemComponentConformityChecked):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(Event):
            raise self.operatingSystemConformityChecked
        with self.assertRaises(Exception):
            raise self.operatingSystemConformityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemConformityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemConformityChecked.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemConformityChecked.__init_from_json__(received.to_json())

        assert received == self.operatingSystemConformityChecked
        assert received.checksum == self.operatingSystemConformityChecked.checksum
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

        target = OperatingSystemConformityChecked(readOnly=False)
        assert target.from_bytes(self.operatingSystemConformityChecked.to_bytes()) == True
        assert target == self.operatingSystemConformityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemConformityChecked.to_dict()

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
            alteredOperatingSystemConformityChecked = OperatingSystemConformityChecked(readOnly=False)
            assert alteredOperatingSystemConformityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemConformityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemConformityChecked.clone(readOnly=False)
        assert clone != self.operatingSystemConformityChecked

        clone._uuid = self.operatingSystemConformityChecked.uuid
        clone._instantiationDatetime = self.operatingSystemConformityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemConformityChecked.lastModificationDatetime
        assert clone == self.operatingSystemConformityChecked
        assert self.operatingSystemConformityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemConformityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemConformityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemConformityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemConformityChecked.to_dict()) == True
        assert target.checksum == self.operatingSystemConformityChecked.checksum
