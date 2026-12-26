"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedInspectSystemComponent import *

class Test_failedInspectSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedInspectSystemComponent

            attribute:
                failedInspectSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedInspectSystemComponent(self, readOnly: bool = False):
        return FailedInspectSystemComponent(
            id=1,
            accessorName="test user",
            accessType="read",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedInspectSystemComponent",
            event="failed inspect system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectSystemComponent",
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
            self.failedInspectSystemComponent = self.build_failedInspectSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedInspectSystemComponent.set_target_from_instance(source) == True
        assert self.failedInspectSystemComponent.targetId == 55
        assert self.failedInspectSystemComponent.targetClassUuid == source.uuid
        assert self.failedInspectSystemComponent.targetComponentName == source.componentName
        assert self.failedInspectSystemComponent.targetComponentType == source.componentType
        assert self.failedInspectSystemComponent.targetSystemId == source.systemId

        assert self.failedInspectSystemComponent.treat() == True
        assert self.failedInspectSystemComponent.processed == True
        assert self.failedInspectSystemComponent.untreat() == True
        assert self.failedInspectSystemComponent.processed == False

        assert self.failedInspectSystemComponent.lock() == True
        assert self.failedInspectSystemComponent.set_target_from_instance(source) == False
        assert self.failedInspectSystemComponent.update({"targetId": 1}) == False
        assert self.failedInspectSystemComponent.unlock() == True
        assert self.failedInspectSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedInspectSystemComponent
        except FailedInspectSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentAccessError):
            raise self.failedInspectSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedInspectSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedInspectSystemComponent
        with self.assertRaises(ClassAccessError):
            raise self.failedInspectSystemComponent
        with self.assertRaises(ClassAccessEvent):
            raise self.failedInspectSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedInspectSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedInspectSystemComponent
        with self.assertRaises(Error):
            raise self.failedInspectSystemComponent
        with self.assertRaises(Event):
            raise self.failedInspectSystemComponent
        with self.assertRaises(Exception):
            raise self.failedInspectSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedInspectSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedInspectSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedInspectSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedInspectSystemComponent
        assert received.checksum == self.failedInspectSystemComponent.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedInspectSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedInspectSystemComponent.to_bytes()) == True
        assert target == self.failedInspectSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedInspectSystemComponent.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedInspectSystemComponent = FailedInspectSystemComponent(readOnly=False)
            assert alteredFailedInspectSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedInspectSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedInspectSystemComponent.clone(readOnly=False)
        assert clone != self.failedInspectSystemComponent

        clone._uuid = self.failedInspectSystemComponent.uuid
        clone._instantiationDatetime = self.failedInspectSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedInspectSystemComponent.lastModificationDatetime
        assert clone == self.failedInspectSystemComponent
        assert self.failedInspectSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedInspectSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedInspectSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedInspectSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedInspectSystemComponent.to_dict()) == True
        assert target.checksum == self.failedInspectSystemComponent.checksum
