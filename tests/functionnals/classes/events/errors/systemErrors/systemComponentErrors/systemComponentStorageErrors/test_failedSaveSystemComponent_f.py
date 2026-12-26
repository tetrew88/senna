"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedSaveSystemComponent import *

class Test_failedSaveSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedSaveSystemComponent

            attribute:
                failedSaveSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSaveSystemComponent(self, readOnly: bool = False):
        return FailedSaveSystemComponent(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedSaveSystemComponent",
            event="failed save system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveSystemComponent",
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
            self.failedSaveSystemComponent = self.build_failedSaveSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSaveSystemComponent.set_target_from_instance(source) == True
        assert self.failedSaveSystemComponent.targetId == 55
        assert self.failedSaveSystemComponent.targetClassUuid == source.uuid
        assert self.failedSaveSystemComponent.targetComponentName == source.componentName
        assert self.failedSaveSystemComponent.targetComponentType == source.componentType
        assert self.failedSaveSystemComponent.targetSystemId == source.systemId

        assert self.failedSaveSystemComponent.treat() == True
        assert self.failedSaveSystemComponent.processed == True
        assert self.failedSaveSystemComponent.untreat() == True
        assert self.failedSaveSystemComponent.processed == False

        assert self.failedSaveSystemComponent.lock() == True
        assert self.failedSaveSystemComponent.set_target_from_instance(source) == False
        assert self.failedSaveSystemComponent.update({"targetId": 1}) == False
        assert self.failedSaveSystemComponent.unlock() == True
        assert self.failedSaveSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSaveSystemComponent
        except FailedSaveSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStorageError):
            raise self.failedSaveSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedSaveSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedSaveSystemComponent
        with self.assertRaises(ClassStorageError):
            raise self.failedSaveSystemComponent
        with self.assertRaises(ClassStorageEvent):
            raise self.failedSaveSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedSaveSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedSaveSystemComponent
        with self.assertRaises(Error):
            raise self.failedSaveSystemComponent
        with self.assertRaises(Event):
            raise self.failedSaveSystemComponent
        with self.assertRaises(Exception):
            raise self.failedSaveSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedSaveSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSaveSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedSaveSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedSaveSystemComponent
        assert received.checksum == self.failedSaveSystemComponent.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedSaveSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedSaveSystemComponent.to_bytes()) == True
        assert target == self.failedSaveSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSaveSystemComponent.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedSaveSystemComponent = FailedSaveSystemComponent(readOnly=False)
            assert alteredFailedSaveSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSaveSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSaveSystemComponent.clone(readOnly=False)
        assert clone != self.failedSaveSystemComponent

        clone._uuid = self.failedSaveSystemComponent.uuid
        clone._instantiationDatetime = self.failedSaveSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedSaveSystemComponent.lastModificationDatetime
        assert clone == self.failedSaveSystemComponent
        assert self.failedSaveSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSaveSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSaveSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSaveSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSaveSystemComponent.to_dict()) == True
        assert target.checksum == self.failedSaveSystemComponent.checksum
