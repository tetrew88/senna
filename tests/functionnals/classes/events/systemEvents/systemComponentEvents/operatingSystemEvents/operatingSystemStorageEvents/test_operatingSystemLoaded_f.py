"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemLoaded import *

class Test_operatingSystemLoaded_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemLoaded

            attribute:
                operatingSystemLoaded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemLoaded(self, readOnly: bool = False):
        return OperatingSystemLoaded(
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
            eventType="operatingSystemLoaded",
            event="operating system loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLoaded",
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
            self.operatingSystemLoaded = self.build_operatingSystemLoaded()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemLoaded.set_target_from_instance(source) == True
        assert self.operatingSystemLoaded.targetId == 55
        assert self.operatingSystemLoaded.targetClassUuid == source.uuid
        assert self.operatingSystemLoaded.targetComponentName == source.componentName
        assert self.operatingSystemLoaded.targetComponentType == source.componentType
        assert self.operatingSystemLoaded.targetSystemId == source.systemId
        assert self.operatingSystemLoaded.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLoaded.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemLoaded.treat() == True
        assert self.operatingSystemLoaded.processed == True
        assert self.operatingSystemLoaded.untreat() == True
        assert self.operatingSystemLoaded.processed == False

        assert self.operatingSystemLoaded.lock() == True
        assert self.operatingSystemLoaded.set_target_from_instance(source) == False
        assert self.operatingSystemLoaded.update({"targetId": 1}) == False
        assert self.operatingSystemLoaded.unlock() == True
        assert self.operatingSystemLoaded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemLoaded
        except OperatingSystemLoaded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStorageEvent):
            raise self.operatingSystemLoaded
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemLoaded
        with self.assertRaises(SystemComponentLoaded):
            raise self.operatingSystemLoaded
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.operatingSystemLoaded
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemLoaded
        with self.assertRaises(ClassStorageEvent):
            raise self.operatingSystemLoaded
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemLoaded
        with self.assertRaises(Event):
            raise self.operatingSystemLoaded
        with self.assertRaises(Exception):
            raise self.operatingSystemLoaded

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemLoaded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemLoaded.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemLoaded.__init_from_json__(received.to_json())

        assert received == self.operatingSystemLoaded
        assert received.checksum == self.operatingSystemLoaded.checksum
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

        target = OperatingSystemLoaded(readOnly=False)
        assert target.from_bytes(self.operatingSystemLoaded.to_bytes()) == True
        assert target == self.operatingSystemLoaded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemLoaded.to_dict()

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
            alteredOperatingSystemLoaded = OperatingSystemLoaded(readOnly=False)
            assert alteredOperatingSystemLoaded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemLoaded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemLoaded.clone(readOnly=False)
        assert clone != self.operatingSystemLoaded

        clone._uuid = self.operatingSystemLoaded.uuid
        clone._instantiationDatetime = self.operatingSystemLoaded.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemLoaded.lastModificationDatetime
        assert clone == self.operatingSystemLoaded
        assert self.operatingSystemLoaded.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemLoaded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemLoaded(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemLoaded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemLoaded.to_dict()) == True
        assert target.checksum == self.operatingSystemLoaded.checksum
