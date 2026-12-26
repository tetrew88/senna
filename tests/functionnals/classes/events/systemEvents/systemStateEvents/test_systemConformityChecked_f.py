"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemConformityChecked import *

class Test_systemConformityChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemConformityChecked

            attribute:
                systemConformityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemConformityChecked(self, readOnly: bool = False):
        return SystemConformityChecked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemConformityChecked",
            event="system conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemConformityChecked",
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
            self.systemConformityChecked = self.build_systemConformityChecked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemConformityChecked.set_target_from_instance(source) == True
        assert self.systemConformityChecked.targetId == 55
        assert self.systemConformityChecked.targetClassUuid == source.uuid
        assert self.systemConformityChecked.targetSystemName == source.systemName
        assert self.systemConformityChecked.targetSystemMachine == source.systemMachine
        assert self.systemConformityChecked.targetSystemComponentCount == 1

        assert self.systemConformityChecked.treat() == True
        assert self.systemConformityChecked.processed == True
        assert self.systemConformityChecked.untreat() == True
        assert self.systemConformityChecked.processed == False

        assert self.systemConformityChecked.lock() == True
        assert self.systemConformityChecked.set_target_from_instance(source) == False
        assert self.systemConformityChecked.update({"targetId": 1}) == False
        assert self.systemConformityChecked.unlock() == True
        assert self.systemConformityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemConformityChecked
        except SystemConformityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateChanged):
            raise self.systemConformityChecked
        with self.assertRaises(SystemStateEvent):
            raise self.systemConformityChecked
        with self.assertRaises(SystemEvent):
            raise self.systemConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise self.systemConformityChecked
        with self.assertRaises(ClassEvent):
            raise self.systemConformityChecked
        with self.assertRaises(Event):
            raise self.systemConformityChecked
        with self.assertRaises(Exception):
            raise self.systemConformityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemConformityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemConformityChecked.__init_from_bytes__(received.to_bytes())
                received = SystemConformityChecked.__init_from_json__(received.to_json())

        assert received == self.systemConformityChecked
        assert received.checksum == self.systemConformityChecked.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemConformityChecked(readOnly=False)
        assert target.from_bytes(self.systemConformityChecked.to_bytes()) == True
        assert target == self.systemConformityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemConformityChecked.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemConformityChecked = SystemConformityChecked(readOnly=False)
            assert alteredSystemConformityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemConformityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemConformityChecked.clone(readOnly=False)
        assert clone != self.systemConformityChecked

        clone._uuid = self.systemConformityChecked.uuid
        clone._instantiationDatetime = self.systemConformityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemConformityChecked.lastModificationDatetime
        assert clone == self.systemConformityChecked
        assert self.systemConformityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemConformityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemConformityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemConformityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemConformityChecked.to_dict()) == True
        assert target.checksum == self.systemConformityChecked.checksum
