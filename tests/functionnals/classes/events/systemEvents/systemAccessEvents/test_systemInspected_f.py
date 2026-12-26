"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemInspected import *

class Test_systemInspected_f(unittest.TestCase):
    """
        functional testing class of the SystemInspected

            attribute:
                systemInspected: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemInspected(self, readOnly: bool = False):
        return SystemInspected(
            id=1,
            accessorName="test user",
            accessType="read",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemInspected",
            event="system inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemInspected",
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
            self.systemInspected = self.build_systemInspected()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemInspected.set_target_from_instance(source) == True
        assert self.systemInspected.targetId == 55
        assert self.systemInspected.targetClassUuid == source.uuid
        assert self.systemInspected.targetSystemName == source.systemName
        assert self.systemInspected.targetSystemMachine == source.systemMachine
        assert self.systemInspected.targetSystemComponentCount == 1

        assert self.systemInspected.treat() == True
        assert self.systemInspected.processed == True
        assert self.systemInspected.untreat() == True
        assert self.systemInspected.processed == False

        assert self.systemInspected.lock() == True
        assert self.systemInspected.set_target_from_instance(source) == False
        assert self.systemInspected.update({"targetId": 1}) == False
        assert self.systemInspected.unlock() == True
        assert self.systemInspected.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemInspected
        except SystemInspected as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemAccessEvent):
            raise self.systemInspected
        with self.assertRaises(SystemEvent):
            raise self.systemInspected
        with self.assertRaises(ClassAccessEvent):
            raise self.systemInspected
        with self.assertRaises(ClassEvent):
            raise self.systemInspected
        with self.assertRaises(Event):
            raise self.systemInspected
        with self.assertRaises(Exception):
            raise self.systemInspected

    def test_scenario_serialization_pipeline(self):
        received = self.systemInspected

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemInspected.__init_from_bytes__(received.to_bytes())
                received = SystemInspected.__init_from_json__(received.to_json())

        assert received == self.systemInspected
        assert received.checksum == self.systemInspected.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemInspected(readOnly=False)
        assert target.from_bytes(self.systemInspected.to_bytes()) == True
        assert target == self.systemInspected

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemInspected.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemInspected = SystemInspected(readOnly=False)
            assert alteredSystemInspected.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemInspected.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemInspected.clone(readOnly=False)
        assert clone != self.systemInspected

        clone._uuid = self.systemInspected.uuid
        clone._instantiationDatetime = self.systemInspected.instantiationDatetime
        clone._lastModificationDatetime = self.systemInspected.lastModificationDatetime
        assert clone == self.systemInspected
        assert self.systemInspected.diff(clone) == {}

        clone.targetId = 88
        assert self.systemInspected.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemInspected(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemInspected.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemInspected.to_dict()) == True
        assert target.checksum == self.systemInspected.checksum
