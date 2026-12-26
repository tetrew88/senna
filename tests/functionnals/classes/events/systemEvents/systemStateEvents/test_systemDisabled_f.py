"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemDisabled import *

class Test_systemDisabled_f(unittest.TestCase):
    """
        functional testing class of the SystemDisabled

            attribute:
                systemDisabled: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemDisabled(self, readOnly: bool = False):
        return SystemDisabled(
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
            eventType="systemDisabled",
            event="system disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDisabled",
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
            self.systemDisabled = self.build_systemDisabled()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemDisabled.set_target_from_instance(source) == True
        assert self.systemDisabled.targetId == 55
        assert self.systemDisabled.targetClassUuid == source.uuid
        assert self.systemDisabled.targetSystemName == source.systemName
        assert self.systemDisabled.targetSystemMachine == source.systemMachine
        assert self.systemDisabled.targetSystemComponentCount == 1

        assert self.systemDisabled.treat() == True
        assert self.systemDisabled.processed == True
        assert self.systemDisabled.untreat() == True
        assert self.systemDisabled.processed == False

        assert self.systemDisabled.lock() == True
        assert self.systemDisabled.set_target_from_instance(source) == False
        assert self.systemDisabled.update({"targetId": 1}) == False
        assert self.systemDisabled.unlock() == True
        assert self.systemDisabled.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemDisabled
        except SystemDisabled as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateChanged):
            raise self.systemDisabled
        with self.assertRaises(SystemStateEvent):
            raise self.systemDisabled
        with self.assertRaises(SystemEvent):
            raise self.systemDisabled
        with self.assertRaises(ClassStateEvent):
            raise self.systemDisabled
        with self.assertRaises(ClassEvent):
            raise self.systemDisabled
        with self.assertRaises(Event):
            raise self.systemDisabled
        with self.assertRaises(Exception):
            raise self.systemDisabled

    def test_scenario_serialization_pipeline(self):
        received = self.systemDisabled

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemDisabled.__init_from_bytes__(received.to_bytes())
                received = SystemDisabled.__init_from_json__(received.to_json())

        assert received == self.systemDisabled
        assert received.checksum == self.systemDisabled.checksum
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

        target = SystemDisabled(readOnly=False)
        assert target.from_bytes(self.systemDisabled.to_bytes()) == True
        assert target == self.systemDisabled

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemDisabled.to_dict()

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
            alteredSystemDisabled = SystemDisabled(readOnly=False)
            assert alteredSystemDisabled.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemDisabled.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemDisabled.clone(readOnly=False)
        assert clone != self.systemDisabled

        clone._uuid = self.systemDisabled.uuid
        clone._instantiationDatetime = self.systemDisabled.instantiationDatetime
        clone._lastModificationDatetime = self.systemDisabled.lastModificationDatetime
        assert clone == self.systemDisabled
        assert self.systemDisabled.diff(clone) == {}

        clone.targetId = 88
        assert self.systemDisabled.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemDisabled(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemDisabled.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemDisabled.to_dict()) == True
        assert target.checksum == self.systemDisabled.checksum
