"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentChecksumVerified import *

class Test_systemComponentChecksumVerified_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentChecksumVerified

            attribute:
                systemComponentChecksumVerified: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentChecksumVerified(self, readOnly: bool = False):
        return SystemComponentChecksumVerified(
            id=1,
            isValid=False,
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
            eventType="systemComponentChecksumVerified",
            event="system component checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentChecksumVerified",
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
            self.systemComponentChecksumVerified = self.build_systemComponentChecksumVerified()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentChecksumVerified.set_target_from_instance(source) == True
        assert self.systemComponentChecksumVerified.targetId == 55
        assert self.systemComponentChecksumVerified.targetClassUuid == source.uuid
        assert self.systemComponentChecksumVerified.targetComponentName == source.componentName
        assert self.systemComponentChecksumVerified.targetComponentType == source.componentType
        assert self.systemComponentChecksumVerified.targetSystemId == source.systemId

        assert self.systemComponentChecksumVerified.treat() == True
        assert self.systemComponentChecksumVerified.processed == True
        assert self.systemComponentChecksumVerified.untreat() == True
        assert self.systemComponentChecksumVerified.processed == False

        assert self.systemComponentChecksumVerified.lock() == True
        assert self.systemComponentChecksumVerified.set_target_from_instance(source) == False
        assert self.systemComponentChecksumVerified.update({"targetId": 1}) == False
        assert self.systemComponentChecksumVerified.unlock() == True
        assert self.systemComponentChecksumVerified.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentChecksumVerified
        except SystemComponentChecksumVerified as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentAccessEvent):
            raise self.systemComponentChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise self.systemComponentChecksumVerified
        with self.assertRaises(ClassEvent):
            raise self.systemComponentChecksumVerified
        with self.assertRaises(Event):
            raise self.systemComponentChecksumVerified
        with self.assertRaises(Exception):
            raise self.systemComponentChecksumVerified

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentChecksumVerified

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentChecksumVerified.__init_from_bytes__(received.to_bytes())
                received = SystemComponentChecksumVerified.__init_from_json__(received.to_json())

        assert received == self.systemComponentChecksumVerified
        assert received.checksum == self.systemComponentChecksumVerified.checksum
        assert received.isValid == False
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

        target = SystemComponentChecksumVerified(readOnly=False)
        assert target.from_bytes(self.systemComponentChecksumVerified.to_bytes()) == True
        assert target == self.systemComponentChecksumVerified

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentChecksumVerified.to_dict()

        for key, alteredValue in [
            ("isValid", True),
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
            alteredSystemComponentChecksumVerified = SystemComponentChecksumVerified(readOnly=False)
            assert alteredSystemComponentChecksumVerified.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentChecksumVerified.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentChecksumVerified.clone(readOnly=False)
        assert clone != self.systemComponentChecksumVerified

        clone._uuid = self.systemComponentChecksumVerified.uuid
        clone._instantiationDatetime = self.systemComponentChecksumVerified.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentChecksumVerified.lastModificationDatetime
        assert clone == self.systemComponentChecksumVerified
        assert self.systemComponentChecksumVerified.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentChecksumVerified.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentChecksumVerified(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentChecksumVerified.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentChecksumVerified.to_dict()) == True
        assert target.checksum == self.systemComponentChecksumVerified.checksum
