"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedRemoveSystemComponent import *

class Test_failedRemoveSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedRemoveSystemComponent

            attribute:
                failedRemoveSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRemoveSystemComponent(self, readOnly: bool = False):
        return FailedRemoveSystemComponent(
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
            eventType="failedRemoveSystemComponent",
            event="failed remove system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveSystemComponent",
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
            self.failedRemoveSystemComponent = self.build_failedRemoveSystemComponent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRemoveSystemComponent.set_target_from_instance(source) == True
        assert self.failedRemoveSystemComponent.targetId == 55
        assert self.failedRemoveSystemComponent.targetClassUuid == source.uuid
        assert self.failedRemoveSystemComponent.targetSystemName == source.systemName
        assert self.failedRemoveSystemComponent.targetSystemMachine == source.systemMachine
        assert self.failedRemoveSystemComponent.targetSystemComponentCount == 1

        assert self.failedRemoveSystemComponent.treat() == True
        assert self.failedRemoveSystemComponent.processed == True
        assert self.failedRemoveSystemComponent.untreat() == True
        assert self.failedRemoveSystemComponent.processed == False

        assert self.failedRemoveSystemComponent.lock() == True
        assert self.failedRemoveSystemComponent.set_target_from_instance(source) == False
        assert self.failedRemoveSystemComponent.update({"targetId": 1}) == False
        assert self.failedRemoveSystemComponent.unlock() == True
        assert self.failedRemoveSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRemoveSystemComponent
        except FailedRemoveSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemMetadataError):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(SystemError):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(SystemEvent):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(ClassMetadataError):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(Error):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(Event):
            raise self.failedRemoveSystemComponent
        with self.assertRaises(Exception):
            raise self.failedRemoveSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedRemoveSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRemoveSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedRemoveSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedRemoveSystemComponent
        assert received.checksum == self.failedRemoveSystemComponent.checksum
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

        target = FailedRemoveSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedRemoveSystemComponent.to_bytes()) == True
        assert target == self.failedRemoveSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRemoveSystemComponent.to_dict()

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
            alteredFailedRemoveSystemComponent = FailedRemoveSystemComponent(readOnly=False)
            assert alteredFailedRemoveSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRemoveSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRemoveSystemComponent.clone(readOnly=False)
        assert clone != self.failedRemoveSystemComponent

        clone._uuid = self.failedRemoveSystemComponent.uuid
        clone._instantiationDatetime = self.failedRemoveSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedRemoveSystemComponent.lastModificationDatetime
        assert clone == self.failedRemoveSystemComponent
        assert self.failedRemoveSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRemoveSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRemoveSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRemoveSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRemoveSystemComponent.to_dict()) == True
        assert target.checksum == self.failedRemoveSystemComponent.checksum
