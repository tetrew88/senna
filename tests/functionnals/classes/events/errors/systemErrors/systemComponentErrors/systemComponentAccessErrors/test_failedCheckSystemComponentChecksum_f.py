"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedCheckSystemComponentChecksum import *

class Test_failedCheckSystemComponentChecksum_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemComponentChecksum

            attribute:
                failedCheckSystemComponentChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemComponentChecksum(self, readOnly: bool = False):
        return FailedCheckSystemComponentChecksum(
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
            eventType="failedCheckSystemComponentChecksum",
            event="failed check system component checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemComponentChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemComponentChecksum",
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
            self.failedCheckSystemComponentChecksum = self.build_failedCheckSystemComponentChecksum()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentChecksum.set_target_from_instance(source) == True
        assert self.failedCheckSystemComponentChecksum.targetId == 55
        assert self.failedCheckSystemComponentChecksum.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentChecksum.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentChecksum.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentChecksum.targetSystemId == source.systemId

        assert self.failedCheckSystemComponentChecksum.treat() == True
        assert self.failedCheckSystemComponentChecksum.processed == True
        assert self.failedCheckSystemComponentChecksum.untreat() == True
        assert self.failedCheckSystemComponentChecksum.processed == False

        assert self.failedCheckSystemComponentChecksum.lock() == True
        assert self.failedCheckSystemComponentChecksum.set_target_from_instance(source) == False
        assert self.failedCheckSystemComponentChecksum.update({"targetId": 1}) == False
        assert self.failedCheckSystemComponentChecksum.unlock() == True
        assert self.failedCheckSystemComponentChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemComponentChecksum
        except FailedCheckSystemComponentChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentAccessError):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(ClassAccessError):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(Error):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(Event):
            raise self.failedCheckSystemComponentChecksum
        with self.assertRaises(Exception):
            raise self.failedCheckSystemComponentChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemComponentChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemComponentChecksum.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemComponentChecksum.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemComponentChecksum
        assert received.checksum == self.failedCheckSystemComponentChecksum.checksum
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

        target = FailedCheckSystemComponentChecksum(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemComponentChecksum.to_bytes()) == True
        assert target == self.failedCheckSystemComponentChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemComponentChecksum.to_dict()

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
            alteredFailedCheckSystemComponentChecksum = FailedCheckSystemComponentChecksum(readOnly=False)
            assert alteredFailedCheckSystemComponentChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemComponentChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemComponentChecksum.clone(readOnly=False)
        assert clone != self.failedCheckSystemComponentChecksum

        clone._uuid = self.failedCheckSystemComponentChecksum.uuid
        clone._instantiationDatetime = self.failedCheckSystemComponentChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemComponentChecksum.lastModificationDatetime
        assert clone == self.failedCheckSystemComponentChecksum
        assert self.failedCheckSystemComponentChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemComponentChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemComponentChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemComponentChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemComponentChecksum.to_dict()) == True
        assert target.checksum == self.failedCheckSystemComponentChecksum.checksum
