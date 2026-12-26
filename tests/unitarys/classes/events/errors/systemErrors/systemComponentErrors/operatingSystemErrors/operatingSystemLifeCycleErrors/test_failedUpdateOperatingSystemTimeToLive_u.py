"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystemTimeToLive import *

class Test_failedUpdateOperatingSystemTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemTimeToLive

            attribute:
                failedUpdateOperatingSystemTimeToLive: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedUpdateOperatingSystemTimeToLive(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemTimeToLive(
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
            eventType="failedUpdateOperatingSystemTimeToLive",
            event="failed update operating system time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemTimeToLive",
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
            self.failedUpdateOperatingSystemTimeToLive = self.build_failedUpdateOperatingSystemTimeToLive()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, FailedUpdateOperatingSystemTimeToLive)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, OperatingSystemLifeCycleError)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, OperatingSystemError)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, OperatingSystemEvent)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, FailedUpdateSystemComponentTimeToLive)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, SystemComponentError)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, ClassError)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, Error)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, Event)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, MainClass)
        assert isinstance(self.failedUpdateOperatingSystemTimeToLive, Exception)

        assert self.failedUpdateOperatingSystemTimeToLive.id == 1
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemRelease == "11"
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentName == "test component"
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentType == "graphicCard"
        assert self.failedUpdateOperatingSystemTimeToLive.targetSystemId == 7
        assert self.failedUpdateOperatingSystemTimeToLive.targetId == 42
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassName == "TestTarget"
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassId == 10
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassCode == 256
        assert self.failedUpdateOperatingSystemTimeToLive.eventType == "failedUpdateOperatingSystemTimeToLive"
        assert self.failedUpdateOperatingSystemTimeToLive.event == "failed update operating system time to live"
        assert self.failedUpdateOperatingSystemTimeToLive.classType == "FailedUpdateOperatingSystemTimeToLive"
        assert self.failedUpdateOperatingSystemTimeToLive.className == "FailedUpdateOperatingSystemTimeToLive"
        assert self.failedUpdateOperatingSystemTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedUpdateOperatingSystemTimeToLive = FailedUpdateOperatingSystemTimeToLive()
        assert defaultFailedUpdateOperatingSystemTimeToLive.id == 0
        assert defaultFailedUpdateOperatingSystemTimeToLive.readOnly == True
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetOperatingSystemRelease == ""
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetOperatingSystemVersion == ""
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetComponentName == ""
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetComponentType == ""
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetSystemId == 0
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetId == 0
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetClassUuid == ""
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetClassName == ""
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetClassId == 0
        assert defaultFailedUpdateOperatingSystemTimeToLive.targetClassCode == 0
        assert defaultFailedUpdateOperatingSystemTimeToLive.eventType == "operatingSystemLifeCycleError"
        assert defaultFailedUpdateOperatingSystemTimeToLive.event == "failed update operating system time to live"
        assert defaultFailedUpdateOperatingSystemTimeToLive.eventCode == 500
        assert defaultFailedUpdateOperatingSystemTimeToLive.eventLevel == 2
        assert defaultFailedUpdateOperatingSystemTimeToLive.classType == "FailedUpdateOperatingSystemTimeToLive"
        assert defaultFailedUpdateOperatingSystemTimeToLive.className == "FailedUpdateOperatingSystemTimeToLive"
        assert defaultFailedUpdateOperatingSystemTimeToLive.isConform == True

        with self.assertRaises(FailedUpdateOperatingSystemTimeToLive):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedUpdateOperatingSystemTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedUpdateOperatingSystemTimeToLive

        for attributeName, badValue in [
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                FailedUpdateOperatingSystemTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateOperatingSystemTimeToLive.to_dict()
        createdFailedUpdateOperatingSystemTimeToLive = FailedUpdateOperatingSystemTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateOperatingSystemTimeToLive, FailedUpdateOperatingSystemTimeToLive)
        assert createdFailedUpdateOperatingSystemTimeToLive == self.failedUpdateOperatingSystemTimeToLive
        assert createdFailedUpdateOperatingSystemTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateOperatingSystemTimeToLive = FailedUpdateOperatingSystemTimeToLive.__init_from_json__(self.failedUpdateOperatingSystemTimeToLive.to_json())
        assert isinstance(createdFailedUpdateOperatingSystemTimeToLive, FailedUpdateOperatingSystemTimeToLive)
        assert createdFailedUpdateOperatingSystemTimeToLive == self.failedUpdateOperatingSystemTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateOperatingSystemTimeToLive = FailedUpdateOperatingSystemTimeToLive.__init_from_bytes__(self.failedUpdateOperatingSystemTimeToLive.to_bytes())
        assert isinstance(createdFailedUpdateOperatingSystemTimeToLive, FailedUpdateOperatingSystemTimeToLive)
        assert createdFailedUpdateOperatingSystemTimeToLive == self.failedUpdateOperatingSystemTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedUpdateOperatingSystemTimeToLive, attributeName, newValue)
            assert getattr(self.failedUpdateOperatingSystemTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateOperatingSystemTimeToLive, attributeName, badValue)
            assert getattr(self.failedUpdateOperatingSystemTimeToLive, attributeName) == newValue

            self.failedUpdateOperatingSystemTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateOperatingSystemTimeToLive, attributeName, newValue)
            self.failedUpdateOperatingSystemTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateOperatingSystemTimeToLive.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedUpdateOperatingSystemTimeToLive, attributeName)
            setattr(self.failedUpdateOperatingSystemTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateOperatingSystemTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateOperatingSystemTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateOperatingSystemTimeToLive.isConform == False
            assert str(self.failedUpdateOperatingSystemTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateOperatingSystemTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedUpdateOperatingSystemTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateOperatingSystemTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemTimeToLive.targetId == 55
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassName == source.className
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassId == 12
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedUpdateOperatingSystemTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_instance(source) == False

        self.failedUpdateOperatingSystemTimeToLive.lock()
        assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_component(source) == True
        assert self.failedUpdateOperatingSystemTimeToLive.targetId == 55
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassName == source.className
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassId == 12
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_component(badSource) == False
        assert self.failedUpdateOperatingSystemTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_component(source) == False

        self.failedUpdateOperatingSystemTimeToLive.lock()
        assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateOperatingSystemTimeToLive.update({
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemRelease == "12"
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentName == "new component"
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentType == "soundCard"
        assert self.failedUpdateOperatingSystemTimeToLive.targetSystemId == 8
        assert self.failedUpdateOperatingSystemTimeToLive.targetId == 43
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassName == "NewTarget"
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassId == 11
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassCode == 257
        assert self.failedUpdateOperatingSystemTimeToLive.description == "updated"

        assert self.failedUpdateOperatingSystemTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedUpdateOperatingSystemTimeToLive.update("not_a_dict") == False
        assert self.failedUpdateOperatingSystemTimeToLive.update({"readOnly": True}) == True
        assert self.failedUpdateOperatingSystemTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateOperatingSystemTimeToLive.to_dict()
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateOperatingSystemTimeToLive.checksum
        assert "checksum" not in self.failedUpdateOperatingSystemTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateOperatingSystemTimeToLive(readOnly=False)
        assert target.from_dict(self.failedUpdateOperatingSystemTimeToLive.to_dict()) == True
        assert target == self.failedUpdateOperatingSystemTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateOperatingSystemTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateOperatingSystemTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateOperatingSystemTimeToLive)
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.failedUpdateOperatingSystemTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateOperatingSystemTimeToLive.uuid == "restored-uuid"
        assert self.failedUpdateOperatingSystemTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateOperatingSystemTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateOperatingSystemTimeToLive.checksum
        assert self.failedUpdateOperatingSystemTimeToLive.restore_identity({}) == False
        assert self.failedUpdateOperatingSystemTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateOperatingSystemTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateOperatingSystemTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateOperatingSystemTimeToLive.clone()
            assert clone.uuid != self.failedUpdateOperatingSystemTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateOperatingSystemTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateOperatingSystemTimeToLive = self.build_failedUpdateOperatingSystemTimeToLive(readOnly=True)
        assert lockedFailedUpdateOperatingSystemTimeToLive.unlock() == True
        assert lockedFailedUpdateOperatingSystemTimeToLive.instanceVersion == 2
        assert lockedFailedUpdateOperatingSystemTimeToLive.unlock() == False
        assert lockedFailedUpdateOperatingSystemTimeToLive.instanceVersion == 2
