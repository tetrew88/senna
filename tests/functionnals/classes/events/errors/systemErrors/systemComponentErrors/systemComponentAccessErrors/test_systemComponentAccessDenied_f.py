"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessDenied import *

class Test_systemComponentAccessDenied_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentAccessDenied

            attribute:
                systemComponentAccessDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentAccessDenied(self, readOnly: bool = False):
        return SystemComponentAccessDenied(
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
            eventType="systemComponentAccessDenied",
            event="system component access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAccessDenied",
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
            self.systemComponentAccessDenied = self.build_systemComponentAccessDenied()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentAccessDenied.set_target_from_instance(source) == True
        assert self.systemComponentAccessDenied.targetId == 55
        assert self.systemComponentAccessDenied.targetClassUuid == source.uuid
        assert self.systemComponentAccessDenied.targetComponentName == source.componentName
        assert self.systemComponentAccessDenied.targetComponentType == source.componentType
        assert self.systemComponentAccessDenied.targetSystemId == source.systemId

        assert self.systemComponentAccessDenied.treat() == True
        assert self.systemComponentAccessDenied.processed == True
        assert self.systemComponentAccessDenied.untreat() == True
        assert self.systemComponentAccessDenied.processed == False

        assert self.systemComponentAccessDenied.lock() == True
        assert self.systemComponentAccessDenied.set_target_from_instance(source) == False
        assert self.systemComponentAccessDenied.update({"targetId": 1}) == False
        assert self.systemComponentAccessDenied.unlock() == True
        assert self.systemComponentAccessDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentAccessDenied
        except SystemComponentAccessDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentAccessError):
            raise self.systemComponentAccessDenied
        with self.assertRaises(SystemComponentError):
            raise self.systemComponentAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentAccessDenied
        with self.assertRaises(ClassAccessError):
            raise self.systemComponentAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise self.systemComponentAccessDenied
        with self.assertRaises(ClassError):
            raise self.systemComponentAccessDenied
        with self.assertRaises(ClassEvent):
            raise self.systemComponentAccessDenied
        with self.assertRaises(Error):
            raise self.systemComponentAccessDenied
        with self.assertRaises(Event):
            raise self.systemComponentAccessDenied
        with self.assertRaises(Exception):
            raise self.systemComponentAccessDenied

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentAccessDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentAccessDenied.__init_from_bytes__(received.to_bytes())
                received = SystemComponentAccessDenied.__init_from_json__(received.to_json())

        assert received == self.systemComponentAccessDenied
        assert received.checksum == self.systemComponentAccessDenied.checksum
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

        target = SystemComponentAccessDenied(readOnly=False)
        assert target.from_bytes(self.systemComponentAccessDenied.to_bytes()) == True
        assert target == self.systemComponentAccessDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentAccessDenied.to_dict()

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
            alteredSystemComponentAccessDenied = SystemComponentAccessDenied(readOnly=False)
            assert alteredSystemComponentAccessDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentAccessDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentAccessDenied.clone(readOnly=False)
        assert clone != self.systemComponentAccessDenied

        clone._uuid = self.systemComponentAccessDenied.uuid
        clone._instantiationDatetime = self.systemComponentAccessDenied.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentAccessDenied.lastModificationDatetime
        assert clone == self.systemComponentAccessDenied
        assert self.systemComponentAccessDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentAccessDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentAccessDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentAccessDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentAccessDenied.to_dict()) == True
        assert target.checksum == self.systemComponentAccessDenied.checksum
