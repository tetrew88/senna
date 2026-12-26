"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemSaved import *

class Test_operatingSystemSaved_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemSaved

            attribute:
                operatingSystemSaved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemSaved(self, readOnly: bool = False):
        return OperatingSystemSaved(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="operatingSystemSaved",
            event="operating system saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSaved",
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
            self.operatingSystemSaved = self.build_operatingSystemSaved()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemSaved.set_target_from_instance(source) == True
        assert self.operatingSystemSaved.targetId == 55
        assert self.operatingSystemSaved.targetClassUuid == source.uuid
        assert self.operatingSystemSaved.targetComponentName == source.componentName
        assert self.operatingSystemSaved.targetComponentType == source.componentType
        assert self.operatingSystemSaved.targetSystemId == source.systemId
        assert self.operatingSystemSaved.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSaved.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemSaved.treat() == True
        assert self.operatingSystemSaved.processed == True
        assert self.operatingSystemSaved.untreat() == True
        assert self.operatingSystemSaved.processed == False

        assert self.operatingSystemSaved.lock() == True
        assert self.operatingSystemSaved.set_target_from_instance(source) == False
        assert self.operatingSystemSaved.update({"targetId": 1}) == False
        assert self.operatingSystemSaved.unlock() == True
        assert self.operatingSystemSaved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemSaved
        except OperatingSystemSaved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStorageEvent):
            raise self.operatingSystemSaved
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemSaved
        with self.assertRaises(SystemComponentSaved):
            raise self.operatingSystemSaved
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.operatingSystemSaved
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemSaved
        with self.assertRaises(ClassStorageEvent):
            raise self.operatingSystemSaved
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemSaved
        with self.assertRaises(Event):
            raise self.operatingSystemSaved
        with self.assertRaises(Exception):
            raise self.operatingSystemSaved

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemSaved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemSaved.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemSaved.__init_from_json__(received.to_json())

        assert received == self.operatingSystemSaved
        assert received.checksum == self.operatingSystemSaved.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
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

        target = OperatingSystemSaved(readOnly=False)
        assert target.from_bytes(self.operatingSystemSaved.to_bytes()) == True
        assert target == self.operatingSystemSaved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemSaved.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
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
            alteredOperatingSystemSaved = OperatingSystemSaved(readOnly=False)
            assert alteredOperatingSystemSaved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemSaved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemSaved.clone(readOnly=False)
        assert clone != self.operatingSystemSaved

        clone._uuid = self.operatingSystemSaved.uuid
        clone._instantiationDatetime = self.operatingSystemSaved.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemSaved.lastModificationDatetime
        assert clone == self.operatingSystemSaved
        assert self.operatingSystemSaved.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemSaved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemSaved(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemSaved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemSaved.to_dict()) == True
        assert target.checksum == self.operatingSystemSaved.checksum
