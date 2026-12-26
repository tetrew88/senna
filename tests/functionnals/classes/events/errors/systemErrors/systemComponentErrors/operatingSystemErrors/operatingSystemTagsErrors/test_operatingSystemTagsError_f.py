"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.operatingSystemTagsError import *

class Test_operatingSystemTagsError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagsError

            attribute:
                operatingSystemTagsError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemTagsError(self, readOnly: bool = False):
        return OperatingSystemTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemTagsError",
            event="operating system tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagsError",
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
            self.operatingSystemTagsError = self.build_operatingSystemTagsError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemTagsError.set_target_from_instance(source) == True
        assert self.operatingSystemTagsError.targetId == 55
        assert self.operatingSystemTagsError.targetClassUuid == source.uuid
        assert self.operatingSystemTagsError.targetComponentName == source.componentName
        assert self.operatingSystemTagsError.targetComponentType == source.componentType
        assert self.operatingSystemTagsError.targetSystemId == source.systemId
        assert self.operatingSystemTagsError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemTagsError.treat() == True
        assert self.operatingSystemTagsError.processed == True
        assert self.operatingSystemTagsError.untreat() == True
        assert self.operatingSystemTagsError.processed == False

        assert self.operatingSystemTagsError.lock() == True
        assert self.operatingSystemTagsError.set_target_from_instance(source) == False
        assert self.operatingSystemTagsError.update({"targetId": 1}) == False
        assert self.operatingSystemTagsError.unlock() == True
        assert self.operatingSystemTagsError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemTagsError
        except OperatingSystemTagsError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemTagsError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemTagsError
        with self.assertRaises(SystemComponentTagsError):
            raise self.operatingSystemTagsError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemTagsError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemTagsError
        with self.assertRaises(ClassTagsError):
            raise self.operatingSystemTagsError
        with self.assertRaises(ClassTagsEvent):
            raise self.operatingSystemTagsError
        with self.assertRaises(ClassError):
            raise self.operatingSystemTagsError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemTagsError
        with self.assertRaises(Error):
            raise self.operatingSystemTagsError
        with self.assertRaises(Event):
            raise self.operatingSystemTagsError
        with self.assertRaises(Exception):
            raise self.operatingSystemTagsError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemTagsError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemTagsError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemTagsError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemTagsError
        assert received.checksum == self.operatingSystemTagsError.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
        assert received.targetOperatingSystemRelease == "11"
        assert received.targetOperatingSystemVersion == "10.0.26100"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = OperatingSystemTagsError(readOnly=False)
        assert target.from_bytes(self.operatingSystemTagsError.to_bytes()) == True
        assert target == self.operatingSystemTagsError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemTagsError.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
            ("targetOperatingSystemRelease", "12"),
            ("targetOperatingSystemVersion", "12.0.1"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredOperatingSystemTagsError = OperatingSystemTagsError(readOnly=False)
            assert alteredOperatingSystemTagsError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemTagsError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemTagsError.clone(readOnly=False)
        assert clone != self.operatingSystemTagsError

        clone._uuid = self.operatingSystemTagsError.uuid
        clone._instantiationDatetime = self.operatingSystemTagsError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemTagsError.lastModificationDatetime
        assert clone == self.operatingSystemTagsError
        assert self.operatingSystemTagsError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemTagsError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemTagsError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemTagsError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemTagsError.to_dict()) == True
        assert target.checksum == self.operatingSystemTagsError.checksum
