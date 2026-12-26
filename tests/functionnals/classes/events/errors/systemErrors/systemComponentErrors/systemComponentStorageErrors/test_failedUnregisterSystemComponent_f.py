"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedUnregisterSystemComponent import *

class Test_failedUnregisterSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSystemComponent

            attribute:
                failedUnregisterSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnregisterSystemComponent(self, readOnly: bool = False):
        return FailedUnregisterSystemComponent(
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
            eventType="failedUnregisterSystemComponent",
            event="failed unregister system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterSystemComponent",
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
            self.failedUnregisterSystemComponent = self.build_failedUnregisterSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnregisterSystemComponent.set_target_from_instance(source) == True
        assert self.failedUnregisterSystemComponent.targetId == 55
        assert self.failedUnregisterSystemComponent.targetClassUuid == source.uuid
        assert self.failedUnregisterSystemComponent.targetComponentName == source.componentName
        assert self.failedUnregisterSystemComponent.targetComponentType == source.componentType
        assert self.failedUnregisterSystemComponent.targetSystemId == source.systemId

        assert self.failedUnregisterSystemComponent.treat() == True
        assert self.failedUnregisterSystemComponent.processed == True
        assert self.failedUnregisterSystemComponent.untreat() == True
        assert self.failedUnregisterSystemComponent.processed == False

        assert self.failedUnregisterSystemComponent.lock() == True
        assert self.failedUnregisterSystemComponent.set_target_from_instance(source) == False
        assert self.failedUnregisterSystemComponent.update({"targetId": 1}) == False
        assert self.failedUnregisterSystemComponent.unlock() == True
        assert self.failedUnregisterSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnregisterSystemComponent
        except FailedUnregisterSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStorageError):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(ClassStorageError):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(ClassStorageEvent):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(Error):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(Event):
            raise self.failedUnregisterSystemComponent
        with self.assertRaises(Exception):
            raise self.failedUnregisterSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnregisterSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnregisterSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedUnregisterSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedUnregisterSystemComponent
        assert received.checksum == self.failedUnregisterSystemComponent.checksum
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

        target = FailedUnregisterSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedUnregisterSystemComponent.to_bytes()) == True
        assert target == self.failedUnregisterSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnregisterSystemComponent.to_dict()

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
            alteredFailedUnregisterSystemComponent = FailedUnregisterSystemComponent(readOnly=False)
            assert alteredFailedUnregisterSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnregisterSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnregisterSystemComponent.clone(readOnly=False)
        assert clone != self.failedUnregisterSystemComponent

        clone._uuid = self.failedUnregisterSystemComponent.uuid
        clone._instantiationDatetime = self.failedUnregisterSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnregisterSystemComponent.lastModificationDatetime
        assert clone == self.failedUnregisterSystemComponent
        assert self.failedUnregisterSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnregisterSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnregisterSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnregisterSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnregisterSystemComponent.to_dict()) == True
        assert target.checksum == self.failedUnregisterSystemComponent.checksum
