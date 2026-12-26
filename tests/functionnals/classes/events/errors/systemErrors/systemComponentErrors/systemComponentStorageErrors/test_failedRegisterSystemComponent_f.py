"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedRegisterSystemComponent import *

class Test_failedRegisterSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedRegisterSystemComponent

            attribute:
                failedRegisterSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRegisterSystemComponent(self, readOnly: bool = False):
        return FailedRegisterSystemComponent(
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
            eventType="failedRegisterSystemComponent",
            event="failed register system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterSystemComponent",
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
            self.failedRegisterSystemComponent = self.build_failedRegisterSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRegisterSystemComponent.set_target_from_instance(source) == True
        assert self.failedRegisterSystemComponent.targetId == 55
        assert self.failedRegisterSystemComponent.targetClassUuid == source.uuid
        assert self.failedRegisterSystemComponent.targetComponentName == source.componentName
        assert self.failedRegisterSystemComponent.targetComponentType == source.componentType
        assert self.failedRegisterSystemComponent.targetSystemId == source.systemId

        assert self.failedRegisterSystemComponent.treat() == True
        assert self.failedRegisterSystemComponent.processed == True
        assert self.failedRegisterSystemComponent.untreat() == True
        assert self.failedRegisterSystemComponent.processed == False

        assert self.failedRegisterSystemComponent.lock() == True
        assert self.failedRegisterSystemComponent.set_target_from_instance(source) == False
        assert self.failedRegisterSystemComponent.update({"targetId": 1}) == False
        assert self.failedRegisterSystemComponent.unlock() == True
        assert self.failedRegisterSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRegisterSystemComponent
        except FailedRegisterSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStorageError):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(ClassStorageError):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(ClassStorageEvent):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(Error):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(Event):
            raise self.failedRegisterSystemComponent
        with self.assertRaises(Exception):
            raise self.failedRegisterSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedRegisterSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRegisterSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedRegisterSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedRegisterSystemComponent
        assert received.checksum == self.failedRegisterSystemComponent.checksum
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

        target = FailedRegisterSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedRegisterSystemComponent.to_bytes()) == True
        assert target == self.failedRegisterSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRegisterSystemComponent.to_dict()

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
            alteredFailedRegisterSystemComponent = FailedRegisterSystemComponent(readOnly=False)
            assert alteredFailedRegisterSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRegisterSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRegisterSystemComponent.clone(readOnly=False)
        assert clone != self.failedRegisterSystemComponent

        clone._uuid = self.failedRegisterSystemComponent.uuid
        clone._instantiationDatetime = self.failedRegisterSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedRegisterSystemComponent.lastModificationDatetime
        assert clone == self.failedRegisterSystemComponent
        assert self.failedRegisterSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRegisterSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRegisterSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRegisterSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRegisterSystemComponent.to_dict()) == True
        assert target.checksum == self.failedRegisterSystemComponent.checksum
