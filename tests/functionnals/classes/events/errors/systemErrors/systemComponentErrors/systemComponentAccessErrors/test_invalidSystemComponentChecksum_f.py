"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.invalidSystemComponentChecksum import *

class Test_invalidSystemComponentChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidSystemComponentChecksum

            attribute:
                invalidSystemComponentChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_invalidSystemComponentChecksum(self, readOnly: bool = False):
        return InvalidSystemComponentChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidSystemComponentChecksum",
            event="invalid system component checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidSystemComponentChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidSystemComponentChecksum",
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
            self.invalidSystemComponentChecksum = self.build_invalidSystemComponentChecksum()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.invalidSystemComponentChecksum.set_target_from_instance(source) == True
        assert self.invalidSystemComponentChecksum.targetId == 55
        assert self.invalidSystemComponentChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemComponentChecksum.targetComponentName == source.componentName
        assert self.invalidSystemComponentChecksum.targetComponentType == source.componentType
        assert self.invalidSystemComponentChecksum.targetSystemId == source.systemId

        assert self.invalidSystemComponentChecksum.treat() == True
        assert self.invalidSystemComponentChecksum.processed == True
        assert self.invalidSystemComponentChecksum.untreat() == True
        assert self.invalidSystemComponentChecksum.processed == False

        assert self.invalidSystemComponentChecksum.lock() == True
        assert self.invalidSystemComponentChecksum.set_target_from_instance(source) == False
        assert self.invalidSystemComponentChecksum.update({"targetId": 1}) == False
        assert self.invalidSystemComponentChecksum.unlock() == True
        assert self.invalidSystemComponentChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.invalidSystemComponentChecksum
        except InvalidSystemComponentChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentAccessError):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(SystemComponentError):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(ClassAccessError):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(ClassError):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(ClassEvent):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(Error):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(Event):
            raise self.invalidSystemComponentChecksum
        with self.assertRaises(Exception):
            raise self.invalidSystemComponentChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.invalidSystemComponentChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = InvalidSystemComponentChecksum.__init_from_bytes__(received.to_bytes())
                received = InvalidSystemComponentChecksum.__init_from_json__(received.to_json())

        assert received == self.invalidSystemComponentChecksum
        assert received.checksum == self.invalidSystemComponentChecksum.checksum
        assert received.expectedChecksum == "aaaaaaaa"
        assert received.actualChecksum == "bbbbbbbb"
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

        target = InvalidSystemComponentChecksum(readOnly=False)
        assert target.from_bytes(self.invalidSystemComponentChecksum.to_bytes()) == True
        assert target == self.invalidSystemComponentChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.invalidSystemComponentChecksum.to_dict()

        for key, alteredValue in [
            ("expectedChecksum", "cccccccc"),
            ("actualChecksum", "dddddddd"),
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
            alteredInvalidSystemComponentChecksum = InvalidSystemComponentChecksum(readOnly=False)
            assert alteredInvalidSystemComponentChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredInvalidSystemComponentChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.invalidSystemComponentChecksum.clone(readOnly=False)
        assert clone != self.invalidSystemComponentChecksum

        clone._uuid = self.invalidSystemComponentChecksum.uuid
        clone._instantiationDatetime = self.invalidSystemComponentChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.invalidSystemComponentChecksum.lastModificationDatetime
        assert clone == self.invalidSystemComponentChecksum
        assert self.invalidSystemComponentChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.invalidSystemComponentChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = InvalidSystemComponentChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.invalidSystemComponentChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.invalidSystemComponentChecksum.to_dict()) == True
        assert target.checksum == self.invalidSystemComponentChecksum.checksum
