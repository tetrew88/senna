"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedAddSystemComponent import *

class Test_failedAddSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedAddSystemComponent

            attribute:
                failedAddSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedAddSystemComponent(self, readOnly: bool = False):
        return FailedAddSystemComponent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedAddSystemComponent",
            event="failed add system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemComponent",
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
            self.failedAddSystemComponent = self.build_failedAddSystemComponent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedAddSystemComponent.set_target_from_instance(source) == True
        assert self.failedAddSystemComponent.targetId == 55
        assert self.failedAddSystemComponent.targetClassUuid == source.uuid
        assert self.failedAddSystemComponent.targetSystemName == source.systemName
        assert self.failedAddSystemComponent.targetSystemMachine == source.systemMachine
        assert self.failedAddSystemComponent.targetSystemComponentCount == 1

        assert self.failedAddSystemComponent.treat() == True
        assert self.failedAddSystemComponent.processed == True
        assert self.failedAddSystemComponent.untreat() == True
        assert self.failedAddSystemComponent.processed == False

        assert self.failedAddSystemComponent.lock() == True
        assert self.failedAddSystemComponent.set_target_from_instance(source) == False
        assert self.failedAddSystemComponent.update({"targetId": 1}) == False
        assert self.failedAddSystemComponent.unlock() == True
        assert self.failedAddSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedAddSystemComponent
        except FailedAddSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataError):
            raise self.failedAddSystemComponent
        with self.assertRaises(SystemError):
            raise self.failedAddSystemComponent
        with self.assertRaises(SystemEvent):
            raise self.failedAddSystemComponent
        with self.assertRaises(ClassMetadataError):
            raise self.failedAddSystemComponent
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedAddSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedAddSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedAddSystemComponent
        with self.assertRaises(Error):
            raise self.failedAddSystemComponent
        with self.assertRaises(Event):
            raise self.failedAddSystemComponent
        with self.assertRaises(Exception):
            raise self.failedAddSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedAddSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedAddSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedAddSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedAddSystemComponent
        assert received.checksum == self.failedAddSystemComponent.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedAddSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedAddSystemComponent.to_bytes()) == True
        assert target == self.failedAddSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedAddSystemComponent.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedAddSystemComponent = FailedAddSystemComponent(readOnly=False)
            assert alteredFailedAddSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedAddSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedAddSystemComponent.clone(readOnly=False)
        assert clone != self.failedAddSystemComponent

        clone._uuid = self.failedAddSystemComponent.uuid
        clone._instantiationDatetime = self.failedAddSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedAddSystemComponent.lastModificationDatetime
        assert clone == self.failedAddSystemComponent
        assert self.failedAddSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedAddSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedAddSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedAddSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedAddSystemComponent.to_dict()) == True
        assert target.checksum == self.failedAddSystemComponent.checksum
