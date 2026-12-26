"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemRefreshed import *

class Test_systemRefreshed_f(unittest.TestCase):
    """
        functional testing class of the SystemRefreshed

            attribute:
                systemRefreshed: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemRefreshed(self, readOnly: bool = False):
        return SystemRefreshed(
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
            eventType="systemRefreshed",
            event="system refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemRefreshed",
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
            self.systemRefreshed = self.build_systemRefreshed()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemRefreshed.set_target_from_instance(source) == True
        assert self.systemRefreshed.targetId == 55
        assert self.systemRefreshed.targetClassUuid == source.uuid
        assert self.systemRefreshed.targetSystemName == source.systemName
        assert self.systemRefreshed.targetSystemMachine == source.systemMachine
        assert self.systemRefreshed.targetSystemComponentCount == 1

        assert self.systemRefreshed.treat() == True
        assert self.systemRefreshed.processed == True
        assert self.systemRefreshed.untreat() == True
        assert self.systemRefreshed.processed == False

        assert self.systemRefreshed.lock() == True
        assert self.systemRefreshed.set_target_from_instance(source) == False
        assert self.systemRefreshed.update({"targetId": 1}) == False
        assert self.systemRefreshed.unlock() == True
        assert self.systemRefreshed.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemRefreshed
        except SystemRefreshed as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleEvent):
            raise self.systemRefreshed
        with self.assertRaises(SystemEvent):
            raise self.systemRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemRefreshed
        with self.assertRaises(ClassEvent):
            raise self.systemRefreshed
        with self.assertRaises(Event):
            raise self.systemRefreshed
        with self.assertRaises(Exception):
            raise self.systemRefreshed

    def test_scenario_serialization_pipeline(self):
        received = self.systemRefreshed

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemRefreshed.__init_from_bytes__(received.to_bytes())
                received = SystemRefreshed.__init_from_json__(received.to_json())

        assert received == self.systemRefreshed
        assert received.checksum == self.systemRefreshed.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemRefreshed(readOnly=False)
        assert target.from_bytes(self.systemRefreshed.to_bytes()) == True
        assert target == self.systemRefreshed

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemRefreshed.to_dict()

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
            alteredSystemRefreshed = SystemRefreshed(readOnly=False)
            assert alteredSystemRefreshed.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemRefreshed.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemRefreshed.clone(readOnly=False)
        assert clone != self.systemRefreshed

        clone._uuid = self.systemRefreshed.uuid
        clone._instantiationDatetime = self.systemRefreshed.instantiationDatetime
        clone._lastModificationDatetime = self.systemRefreshed.lastModificationDatetime
        assert clone == self.systemRefreshed
        assert self.systemRefreshed.diff(clone) == {}

        clone.targetId = 88
        assert self.systemRefreshed.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemRefreshed(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemRefreshed.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemRefreshed.to_dict()) == True
        assert target.checksum == self.systemRefreshed.checksum
