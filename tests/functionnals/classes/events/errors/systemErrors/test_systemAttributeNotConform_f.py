"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAttributeNotConform import *

class Test_systemAttributeNotConform_f(unittest.TestCase):
    """
        functional testing class of the SystemAttributeNotConform

            attribute:
                systemAttributeNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemAttributeNotConform(self, readOnly: bool = False):
        return SystemAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemAttributeNotConform",
            event="system attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemAttributeNotConform",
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
            self.systemAttributeNotConform = self.build_systemAttributeNotConform()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemAttributeNotConform.set_target_from_instance(source) == True
        assert self.systemAttributeNotConform.targetId == 55
        assert self.systemAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemAttributeNotConform.targetSystemName == source.systemName
        assert self.systemAttributeNotConform.targetSystemMachine == source.systemMachine
        assert self.systemAttributeNotConform.targetSystemComponentCount == 1

        assert self.systemAttributeNotConform.treat() == True
        assert self.systemAttributeNotConform.processed == True
        assert self.systemAttributeNotConform.untreat() == True
        assert self.systemAttributeNotConform.processed == False

        assert self.systemAttributeNotConform.lock() == True
        assert self.systemAttributeNotConform.set_target_from_instance(source) == False
        assert self.systemAttributeNotConform.update({"targetId": 1}) == False
        assert self.systemAttributeNotConform.unlock() == True
        assert self.systemAttributeNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemAttributeNotConform
        except SystemAttributeNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemError):
            raise self.systemAttributeNotConform
        with self.assertRaises(SystemEvent):
            raise self.systemAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise self.systemAttributeNotConform
        with self.assertRaises(ClassError):
            raise self.systemAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise self.systemAttributeNotConform
        with self.assertRaises(Error):
            raise self.systemAttributeNotConform
        with self.assertRaises(Event):
            raise self.systemAttributeNotConform
        with self.assertRaises(Exception):
            raise self.systemAttributeNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.systemAttributeNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemAttributeNotConform.__init_from_bytes__(received.to_bytes())
                received = SystemAttributeNotConform.__init_from_json__(received.to_json())

        assert received == self.systemAttributeNotConform
        assert received.checksum == self.systemAttributeNotConform.checksum
        assert received.attributeName == "description"
        assert received.expectedType == "str"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemAttributeNotConform(readOnly=False)
        assert target.from_bytes(self.systemAttributeNotConform.to_bytes()) == True
        assert target == self.systemAttributeNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemAttributeNotConform.to_dict()

        for key, alteredValue in [
            ("attributeName", "tags"),
            ("expectedType", "list"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemAttributeNotConform = SystemAttributeNotConform(readOnly=False)
            assert alteredSystemAttributeNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemAttributeNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemAttributeNotConform.clone(readOnly=False)
        assert clone != self.systemAttributeNotConform

        clone._uuid = self.systemAttributeNotConform.uuid
        clone._instantiationDatetime = self.systemAttributeNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.systemAttributeNotConform.lastModificationDatetime
        assert clone == self.systemAttributeNotConform
        assert self.systemAttributeNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.systemAttributeNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemAttributeNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemAttributeNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemAttributeNotConform.to_dict()) == True
        assert target.checksum == self.systemAttributeNotConform.checksum
