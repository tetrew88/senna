"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemNotConform import *

class Test_operatingSystemNotConform_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemNotConform

            attribute:
                operatingSystemNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemNotConform(self, readOnly: bool = False):
        return OperatingSystemNotConform(
            id=1,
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
            eventType="operatingSystemNotConform",
            event="operating system not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemNotConform",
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
            self.operatingSystemNotConform = self.build_operatingSystemNotConform()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemNotConform.set_target_from_instance(source) == True
        assert self.operatingSystemNotConform.targetId == 55
        assert self.operatingSystemNotConform.targetClassUuid == source.uuid
        assert self.operatingSystemNotConform.targetComponentName == source.componentName
        assert self.operatingSystemNotConform.targetComponentType == source.componentType
        assert self.operatingSystemNotConform.targetSystemId == source.systemId
        assert self.operatingSystemNotConform.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemNotConform.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemNotConform.treat() == True
        assert self.operatingSystemNotConform.processed == True
        assert self.operatingSystemNotConform.untreat() == True
        assert self.operatingSystemNotConform.processed == False

        assert self.operatingSystemNotConform.lock() == True
        assert self.operatingSystemNotConform.set_target_from_instance(source) == False
        assert self.operatingSystemNotConform.update({"targetId": 1}) == False
        assert self.operatingSystemNotConform.unlock() == True
        assert self.operatingSystemNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemNotConform
        except OperatingSystemNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemNotConform
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemNotConform
        with self.assertRaises(SystemComponentNotConform):
            raise self.operatingSystemNotConform
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemNotConform
        with self.assertRaises(ClassNotConform):
            raise self.operatingSystemNotConform
        with self.assertRaises(ClassError):
            raise self.operatingSystemNotConform
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemNotConform
        with self.assertRaises(Error):
            raise self.operatingSystemNotConform
        with self.assertRaises(Event):
            raise self.operatingSystemNotConform
        with self.assertRaises(Exception):
            raise self.operatingSystemNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemNotConform.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemNotConform.__init_from_json__(received.to_json())

        assert received == self.operatingSystemNotConform
        assert received.checksum == self.operatingSystemNotConform.checksum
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

        target = OperatingSystemNotConform(readOnly=False)
        assert target.from_bytes(self.operatingSystemNotConform.to_bytes()) == True
        assert target == self.operatingSystemNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemNotConform.to_dict()

        for key, alteredValue in [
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
            alteredOperatingSystemNotConform = OperatingSystemNotConform(readOnly=False)
            assert alteredOperatingSystemNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemNotConform.clone(readOnly=False)
        assert clone != self.operatingSystemNotConform

        clone._uuid = self.operatingSystemNotConform.uuid
        clone._instantiationDatetime = self.operatingSystemNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemNotConform.lastModificationDatetime
        assert clone == self.operatingSystemNotConform
        assert self.operatingSystemNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemNotConform.to_dict()) == True
        assert target.checksum == self.operatingSystemNotConform.checksum
