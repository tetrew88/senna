"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedGetSystemComponentInformations import *

class Test_failedGetSystemComponentInformations_f(unittest.TestCase):
    """
        functional testing class of the FailedGetSystemComponentInformations

            attribute:
                failedGetSystemComponentInformations: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedGetSystemComponentInformations(self, readOnly: bool = False):
        return FailedGetSystemComponentInformations(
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
            eventType="failedGetSystemComponentInformations",
            event="failed get system component informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetSystemComponentInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetSystemComponentInformations",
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
            self.failedGetSystemComponentInformations = self.build_failedGetSystemComponentInformations()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedGetSystemComponentInformations.set_target_from_instance(source) == True
        assert self.failedGetSystemComponentInformations.targetId == 55
        assert self.failedGetSystemComponentInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemComponentInformations.targetComponentName == source.componentName
        assert self.failedGetSystemComponentInformations.targetComponentType == source.componentType
        assert self.failedGetSystemComponentInformations.targetSystemId == source.systemId

        assert self.failedGetSystemComponentInformations.treat() == True
        assert self.failedGetSystemComponentInformations.processed == True
        assert self.failedGetSystemComponentInformations.untreat() == True
        assert self.failedGetSystemComponentInformations.processed == False

        assert self.failedGetSystemComponentInformations.lock() == True
        assert self.failedGetSystemComponentInformations.set_target_from_instance(source) == False
        assert self.failedGetSystemComponentInformations.update({"targetId": 1}) == False
        assert self.failedGetSystemComponentInformations.unlock() == True
        assert self.failedGetSystemComponentInformations.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedGetSystemComponentInformations
        except FailedGetSystemComponentInformations as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentAccessError):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(SystemComponentError):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(SystemComponentEvent):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(ClassAccessError):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(ClassAccessEvent):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(ClassError):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(ClassEvent):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(Error):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(Event):
            raise self.failedGetSystemComponentInformations
        with self.assertRaises(Exception):
            raise self.failedGetSystemComponentInformations

    def test_scenario_serialization_pipeline(self):
        received = self.failedGetSystemComponentInformations

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedGetSystemComponentInformations.__init_from_bytes__(received.to_bytes())
                received = FailedGetSystemComponentInformations.__init_from_json__(received.to_json())

        assert received == self.failedGetSystemComponentInformations
        assert received.checksum == self.failedGetSystemComponentInformations.checksum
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

        target = FailedGetSystemComponentInformations(readOnly=False)
        assert target.from_bytes(self.failedGetSystemComponentInformations.to_bytes()) == True
        assert target == self.failedGetSystemComponentInformations

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedGetSystemComponentInformations.to_dict()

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
            alteredFailedGetSystemComponentInformations = FailedGetSystemComponentInformations(readOnly=False)
            assert alteredFailedGetSystemComponentInformations.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedGetSystemComponentInformations.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedGetSystemComponentInformations.clone(readOnly=False)
        assert clone != self.failedGetSystemComponentInformations

        clone._uuid = self.failedGetSystemComponentInformations.uuid
        clone._instantiationDatetime = self.failedGetSystemComponentInformations.instantiationDatetime
        clone._lastModificationDatetime = self.failedGetSystemComponentInformations.lastModificationDatetime
        assert clone == self.failedGetSystemComponentInformations
        assert self.failedGetSystemComponentInformations.diff(clone) == {}

        clone.targetId = 88
        assert self.failedGetSystemComponentInformations.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedGetSystemComponentInformations(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedGetSystemComponentInformations.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedGetSystemComponentInformations.to_dict()) == True
        assert target.checksum == self.failedGetSystemComponentInformations.checksum
