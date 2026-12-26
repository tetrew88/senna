"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessError import *

class Test_systemComponentAccessError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentAccessError

            attribute:
                systemComponentAccessError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentAccessError(self, readOnly: bool = False):
        return SystemComponentAccessError(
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
            eventType="systemComponentAccessError",
            event="system component access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAccessError",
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
            self.systemComponentAccessError = self.build_systemComponentAccessError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentAccessError.set_target_from_instance(source) == True
        assert self.systemComponentAccessError.targetId == 55
        assert self.systemComponentAccessError.targetClassUuid == source.uuid
        assert self.systemComponentAccessError.targetComponentName == source.componentName
        assert self.systemComponentAccessError.targetComponentType == source.componentType
        assert self.systemComponentAccessError.targetSystemId == source.systemId

        assert self.systemComponentAccessError.treat() == True
        assert self.systemComponentAccessError.processed == True
        assert self.systemComponentAccessError.untreat() == True
        assert self.systemComponentAccessError.processed == False

        assert self.systemComponentAccessError.lock() == True
        assert self.systemComponentAccessError.set_target_from_instance(source) == False
        assert self.systemComponentAccessError.update({"targetId": 1}) == False
        assert self.systemComponentAccessError.unlock() == True
        assert self.systemComponentAccessError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentAccessError
        except SystemComponentAccessError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.systemComponentAccessError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentAccessError
        with self.assertRaises(ClassAccessError):
            raise self.systemComponentAccessError
        with self.assertRaises(ClassAccessEvent):
            raise self.systemComponentAccessError
        with self.assertRaises(ClassError):
            raise self.systemComponentAccessError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentAccessError
        with self.assertRaises(Error):
            raise self.systemComponentAccessError
        with self.assertRaises(Event):
            raise self.systemComponentAccessError
        with self.assertRaises(Exception):
            raise self.systemComponentAccessError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentAccessError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentAccessError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentAccessError.__init_from_json__(received.to_json())

        assert received == self.systemComponentAccessError
        assert received.checksum == self.systemComponentAccessError.checksum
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

        target = SystemComponentAccessError(readOnly=False)
        assert target.from_bytes(self.systemComponentAccessError.to_bytes()) == True
        assert target == self.systemComponentAccessError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentAccessError.to_dict()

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
            alteredSystemComponentAccessError = SystemComponentAccessError(readOnly=False)
            assert alteredSystemComponentAccessError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentAccessError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentAccessError.clone(readOnly=False)
        assert clone != self.systemComponentAccessError

        clone._uuid = self.systemComponentAccessError.uuid
        clone._instantiationDatetime = self.systemComponentAccessError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentAccessError.lastModificationDatetime
        assert clone == self.systemComponentAccessError
        assert self.systemComponentAccessError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentAccessError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentAccessError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentAccessError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentAccessError.to_dict()) == True
        assert target.checksum == self.systemComponentAccessError.checksum
