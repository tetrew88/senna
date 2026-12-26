"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemExpired import *

class Test_systemExpired_f(unittest.TestCase):
    """
        functional testing class of the SystemExpired

            attribute:
                systemExpired: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemExpired(self, readOnly: bool = False):
        return SystemExpired(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemExpired",
            event="system expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemExpired",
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
            self.systemExpired = self.build_systemExpired()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemExpired.set_target_from_instance(source) == True
        assert self.systemExpired.targetId == 55
        assert self.systemExpired.targetClassUuid == source.uuid
        assert self.systemExpired.targetSystemName == source.systemName
        assert self.systemExpired.targetSystemMachine == source.systemMachine
        assert self.systemExpired.targetSystemComponentCount == 1

        assert self.systemExpired.treat() == True
        assert self.systemExpired.processed == True
        assert self.systemExpired.untreat() == True
        assert self.systemExpired.processed == False

        assert self.systemExpired.lock() == True
        assert self.systemExpired.set_target_from_instance(source) == False
        assert self.systemExpired.update({"targetId": 1}) == False
        assert self.systemExpired.unlock() == True
        assert self.systemExpired.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemExpired
        except SystemExpired as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleEvent):
            raise self.systemExpired
        with self.assertRaises(SystemEvent):
            raise self.systemExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemExpired
        with self.assertRaises(ClassEvent):
            raise self.systemExpired
        with self.assertRaises(Event):
            raise self.systemExpired
        with self.assertRaises(Exception):
            raise self.systemExpired

    def test_scenario_serialization_pipeline(self):
        received = self.systemExpired

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemExpired.__init_from_bytes__(received.to_bytes())
                received = SystemExpired.__init_from_json__(received.to_json())

        assert received == self.systemExpired
        assert received.checksum == self.systemExpired.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemExpired(readOnly=False)
        assert target.from_bytes(self.systemExpired.to_bytes()) == True
        assert target == self.systemExpired

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemExpired.to_dict()

        for key, alteredValue in [
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemExpired = SystemExpired(readOnly=False)
            assert alteredSystemExpired.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemExpired.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemExpired.clone(readOnly=False)
        assert clone != self.systemExpired

        clone._uuid = self.systemExpired.uuid
        clone._instantiationDatetime = self.systemExpired.instantiationDatetime
        clone._lastModificationDatetime = self.systemExpired.lastModificationDatetime
        assert clone == self.systemExpired
        assert self.systemExpired.diff(clone) == {}

        clone.targetId = 88
        assert self.systemExpired.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemExpired(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemExpired.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemExpired.to_dict()) == True
        assert target.checksum == self.systemExpired.checksum
