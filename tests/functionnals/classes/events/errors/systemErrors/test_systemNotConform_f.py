"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemNotConform import *

class Test_systemNotConform_f(unittest.TestCase):
    """
        functional testing class of the SystemNotConform

            attribute:
                systemNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemNotConform(self, readOnly: bool = False):
        return SystemNotConform(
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
            eventType="systemNotConform",
            event="system not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemNotConform",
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
            self.systemNotConform = self.build_systemNotConform()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemNotConform.set_target_from_instance(source) == True
        assert self.systemNotConform.targetId == 55
        assert self.systemNotConform.targetClassUuid == source.uuid
        assert self.systemNotConform.targetSystemName == source.systemName
        assert self.systemNotConform.targetSystemMachine == source.systemMachine
        assert self.systemNotConform.targetSystemComponentCount == 1

        assert self.systemNotConform.treat() == True
        assert self.systemNotConform.processed == True
        assert self.systemNotConform.untreat() == True
        assert self.systemNotConform.processed == False

        assert self.systemNotConform.lock() == True
        assert self.systemNotConform.set_target_from_instance(source) == False
        assert self.systemNotConform.update({"targetId": 1}) == False
        assert self.systemNotConform.unlock() == True
        assert self.systemNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemNotConform
        except SystemNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemError):
            raise self.systemNotConform
        with self.assertRaises(SystemEvent):
            raise self.systemNotConform
        with self.assertRaises(ClassNotConform):
            raise self.systemNotConform
        with self.assertRaises(ClassError):
            raise self.systemNotConform
        with self.assertRaises(ClassEvent):
            raise self.systemNotConform
        with self.assertRaises(Error):
            raise self.systemNotConform
        with self.assertRaises(Event):
            raise self.systemNotConform
        with self.assertRaises(Exception):
            raise self.systemNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.systemNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemNotConform.__init_from_bytes__(received.to_bytes())
                received = SystemNotConform.__init_from_json__(received.to_json())

        assert received == self.systemNotConform
        assert received.checksum == self.systemNotConform.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemNotConform(readOnly=False)
        assert target.from_bytes(self.systemNotConform.to_bytes()) == True
        assert target == self.systemNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemNotConform.to_dict()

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
            alteredSystemNotConform = SystemNotConform(readOnly=False)
            assert alteredSystemNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemNotConform.clone(readOnly=False)
        assert clone != self.systemNotConform

        clone._uuid = self.systemNotConform.uuid
        clone._instantiationDatetime = self.systemNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.systemNotConform.lastModificationDatetime
        assert clone == self.systemNotConform
        assert self.systemNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.systemNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemNotConform.to_dict()) == True
        assert target.checksum == self.systemNotConform.checksum
