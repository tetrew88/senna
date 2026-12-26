"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedLoadSystemComponent import *

class Test_failedLoadSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedLoadSystemComponent

            attribute:
                failedLoadSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedLoadSystemComponent(self, readOnly: bool = False):
        return FailedLoadSystemComponent(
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
            eventType="failedLoadSystemComponent",
            event="failed load system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadSystemComponent",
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
            self.failedLoadSystemComponent = self.build_failedLoadSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedLoadSystemComponent.set_target_from_instance(source) == True
        assert self.failedLoadSystemComponent.targetId == 55
        assert self.failedLoadSystemComponent.targetClassUuid == source.uuid
        assert self.failedLoadSystemComponent.targetComponentName == source.componentName
        assert self.failedLoadSystemComponent.targetComponentType == source.componentType
        assert self.failedLoadSystemComponent.targetSystemId == source.systemId

        assert self.failedLoadSystemComponent.treat() == True
        assert self.failedLoadSystemComponent.processed == True
        assert self.failedLoadSystemComponent.untreat() == True
        assert self.failedLoadSystemComponent.processed == False

        assert self.failedLoadSystemComponent.lock() == True
        assert self.failedLoadSystemComponent.set_target_from_instance(source) == False
        assert self.failedLoadSystemComponent.update({"targetId": 1}) == False
        assert self.failedLoadSystemComponent.unlock() == True
        assert self.failedLoadSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedLoadSystemComponent
        except FailedLoadSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStorageError):
            raise self.failedLoadSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedLoadSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedLoadSystemComponent
        with self.assertRaises(ClassStorageError):
            raise self.failedLoadSystemComponent
        with self.assertRaises(ClassStorageEvent):
            raise self.failedLoadSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedLoadSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedLoadSystemComponent
        with self.assertRaises(Error):
            raise self.failedLoadSystemComponent
        with self.assertRaises(Event):
            raise self.failedLoadSystemComponent
        with self.assertRaises(Exception):
            raise self.failedLoadSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedLoadSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedLoadSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedLoadSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedLoadSystemComponent
        assert received.checksum == self.failedLoadSystemComponent.checksum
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

        target = FailedLoadSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedLoadSystemComponent.to_bytes()) == True
        assert target == self.failedLoadSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedLoadSystemComponent.to_dict()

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
            alteredFailedLoadSystemComponent = FailedLoadSystemComponent(readOnly=False)
            assert alteredFailedLoadSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedLoadSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedLoadSystemComponent.clone(readOnly=False)
        assert clone != self.failedLoadSystemComponent

        clone._uuid = self.failedLoadSystemComponent.uuid
        clone._instantiationDatetime = self.failedLoadSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedLoadSystemComponent.lastModificationDatetime
        assert clone == self.failedLoadSystemComponent
        assert self.failedLoadSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedLoadSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedLoadSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedLoadSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedLoadSystemComponent.to_dict()) == True
        assert target.checksum == self.failedLoadSystemComponent.checksum
