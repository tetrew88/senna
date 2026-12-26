"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedResetOperatingSystemTimeToLive import *

class Test_failedResetOperatingSystemTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetOperatingSystemTimeToLive

            attribute:
                failedResetOperatingSystemTimeToLive: class to test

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

    def build_failedResetOperatingSystemTimeToLive(self, readOnly: bool = False):
        return FailedResetOperatingSystemTimeToLive(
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
            eventType="failedResetOperatingSystemTimeToLive",
            event="failed reset operating system time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetOperatingSystemTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetOperatingSystemTimeToLive",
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
            self.failedResetOperatingSystemTimeToLive = self.build_failedResetOperatingSystemTimeToLive()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedResetOperatingSystemTimeToLive, FailedResetOperatingSystemTimeToLive)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, OperatingSystemLifeCycleError)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, OperatingSystemError)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, OperatingSystemEvent)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, FailedResetSystemComponentTimeToLive)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, SystemComponentError)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, ClassError)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, ClassEvent)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, Error)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, Event)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, MainClass)
        assert isinstance(self.failedResetOperatingSystemTimeToLive, Exception)

        assert self.failedResetOperatingSystemTimeToLive.id == 1
        assert self.failedResetOperatingSystemTimeToLive.targetOperatingSystemRelease == "11"
        assert self.failedResetOperatingSystemTimeToLive.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedResetOperatingSystemTimeToLive.targetComponentName == "test component"
        assert self.failedResetOperatingSystemTimeToLive.targetComponentType == "graphicCard"
        assert self.failedResetOperatingSystemTimeToLive.targetSystemId == 7
        assert self.failedResetOperatingSystemTimeToLive.targetId == 42
        assert self.failedResetOperatingSystemTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedResetOperatingSystemTimeToLive.targetClassName == "TestTarget"
        assert self.failedResetOperatingSystemTimeToLive.targetClassId == 10
        assert self.failedResetOperatingSystemTimeToLive.targetClassCode == 256
        assert self.failedResetOperatingSystemTimeToLive.eventType == "failedResetOperatingSystemTimeToLive"
        assert self.failedResetOperatingSystemTimeToLive.event == "failed reset operating system time to live"
        assert self.failedResetOperatingSystemTimeToLive.classType == "FailedResetOperatingSystemTimeToLive"
        assert self.failedResetOperatingSystemTimeToLive.className == "FailedResetOperatingSystemTimeToLive"
        assert self.failedResetOperatingSystemTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedResetOperatingSystemTimeToLive = FailedResetOperatingSystemTimeToLive()
        assert defaultFailedResetOperatingSystemTimeToLive.id == 0
        assert defaultFailedResetOperatingSystemTimeToLive.readOnly == True
        assert defaultFailedResetOperatingSystemTimeToLive.targetOperatingSystemRelease == ""
        assert defaultFailedResetOperatingSystemTimeToLive.targetOperatingSystemVersion == ""
        assert defaultFailedResetOperatingSystemTimeToLive.targetComponentName == ""
        assert defaultFailedResetOperatingSystemTimeToLive.targetComponentType == ""
        assert defaultFailedResetOperatingSystemTimeToLive.targetSystemId == 0
        assert defaultFailedResetOperatingSystemTimeToLive.targetId == 0
        assert defaultFailedResetOperatingSystemTimeToLive.targetClassUuid == ""
        assert defaultFailedResetOperatingSystemTimeToLive.targetClassName == ""
        assert defaultFailedResetOperatingSystemTimeToLive.targetClassId == 0
        assert defaultFailedResetOperatingSystemTimeToLive.targetClassCode == 0
        assert defaultFailedResetOperatingSystemTimeToLive.eventType == "operatingSystemLifeCycleError"
        assert defaultFailedResetOperatingSystemTimeToLive.event == "failed reset operating system time to live"
        assert defaultFailedResetOperatingSystemTimeToLive.eventCode == 500
        assert defaultFailedResetOperatingSystemTimeToLive.eventLevel == 2
        assert defaultFailedResetOperatingSystemTimeToLive.classType == "FailedResetOperatingSystemTimeToLive"
        assert defaultFailedResetOperatingSystemTimeToLive.className == "FailedResetOperatingSystemTimeToLive"
        assert defaultFailedResetOperatingSystemTimeToLive.isConform == True

        with self.assertRaises(FailedResetOperatingSystemTimeToLive):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(FailedResetSystemComponentTimeToLive):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedResetOperatingSystemTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedResetOperatingSystemTimeToLive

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
                FailedResetOperatingSystemTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedResetOperatingSystemTimeToLive.to_dict()
        createdFailedResetOperatingSystemTimeToLive = FailedResetOperatingSystemTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedResetOperatingSystemTimeToLive, FailedResetOperatingSystemTimeToLive)
        assert createdFailedResetOperatingSystemTimeToLive == self.failedResetOperatingSystemTimeToLive
        assert createdFailedResetOperatingSystemTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedResetOperatingSystemTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetOperatingSystemTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedResetOperatingSystemTimeToLive = FailedResetOperatingSystemTimeToLive.__init_from_json__(self.failedResetOperatingSystemTimeToLive.to_json())
        assert isinstance(createdFailedResetOperatingSystemTimeToLive, FailedResetOperatingSystemTimeToLive)
        assert createdFailedResetOperatingSystemTimeToLive == self.failedResetOperatingSystemTimeToLive

        with self.assertRaises(TypeError):
            FailedResetOperatingSystemTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetOperatingSystemTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedResetOperatingSystemTimeToLive = FailedResetOperatingSystemTimeToLive.__init_from_bytes__(self.failedResetOperatingSystemTimeToLive.to_bytes())
        assert isinstance(createdFailedResetOperatingSystemTimeToLive, FailedResetOperatingSystemTimeToLive)
        assert createdFailedResetOperatingSystemTimeToLive == self.failedResetOperatingSystemTimeToLive

        with self.assertRaises(TypeError):
            FailedResetOperatingSystemTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetOperatingSystemTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedResetOperatingSystemTimeToLive, attributeName, newValue)
            assert getattr(self.failedResetOperatingSystemTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetOperatingSystemTimeToLive, attributeName, badValue)
            assert getattr(self.failedResetOperatingSystemTimeToLive, attributeName) == newValue

            self.failedResetOperatingSystemTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedResetOperatingSystemTimeToLive, attributeName, newValue)
            self.failedResetOperatingSystemTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedResetOperatingSystemTimeToLive.check_attributes_conformity() == True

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
            value = getattr(self.failedResetOperatingSystemTimeToLive, attributeName)
            setattr(self.failedResetOperatingSystemTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedResetOperatingSystemTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedResetOperatingSystemTimeToLive.check_attributes_conformity() == False
            assert self.failedResetOperatingSystemTimeToLive.isConform == False
            assert str(self.failedResetOperatingSystemTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedResetOperatingSystemTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedResetOperatingSystemTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedResetOperatingSystemTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedResetOperatingSystemTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetOperatingSystemTimeToLive.targetId == 55
        assert self.failedResetOperatingSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetOperatingSystemTimeToLive.targetClassName == source.className
        assert self.failedResetOperatingSystemTimeToLive.targetClassId == 12
        assert self.failedResetOperatingSystemTimeToLive.targetClassCode == 0x120
        assert self.failedResetOperatingSystemTimeToLive.targetComponentName == source.componentName
        assert self.failedResetOperatingSystemTimeToLive.targetComponentType == source.componentType
        assert self.failedResetOperatingSystemTimeToLive.targetSystemId == source.systemId
        assert self.failedResetOperatingSystemTimeToLive.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedResetOperatingSystemTimeToLive.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedResetOperatingSystemTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedResetOperatingSystemTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetOperatingSystemTimeToLive.set_target_from_instance(source) == False

        self.failedResetOperatingSystemTimeToLive.lock()
        assert self.failedResetOperatingSystemTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedResetOperatingSystemTimeToLive.set_target_from_component(source) == True
        assert self.failedResetOperatingSystemTimeToLive.targetId == 55
        assert self.failedResetOperatingSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetOperatingSystemTimeToLive.targetClassName == source.className
        assert self.failedResetOperatingSystemTimeToLive.targetClassId == 12
        assert self.failedResetOperatingSystemTimeToLive.targetClassCode == 0x120
        assert self.failedResetOperatingSystemTimeToLive.targetComponentName == source.componentName
        assert self.failedResetOperatingSystemTimeToLive.targetComponentType == source.componentType
        assert self.failedResetOperatingSystemTimeToLive.targetSystemId == source.systemId
        assert self.failedResetOperatingSystemTimeToLive.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedResetOperatingSystemTimeToLive.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedResetOperatingSystemTimeToLive.set_target_from_component(badSource) == False
        assert self.failedResetOperatingSystemTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetOperatingSystemTimeToLive.set_target_from_component(source) == False

        self.failedResetOperatingSystemTimeToLive.lock()
        assert self.failedResetOperatingSystemTimeToLive.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedResetOperatingSystemTimeToLive.update({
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
        assert self.failedResetOperatingSystemTimeToLive.targetOperatingSystemRelease == "12"
        assert self.failedResetOperatingSystemTimeToLive.targetOperatingSystemVersion == "12.0.1"
        assert self.failedResetOperatingSystemTimeToLive.targetComponentName == "new component"
        assert self.failedResetOperatingSystemTimeToLive.targetComponentType == "soundCard"
        assert self.failedResetOperatingSystemTimeToLive.targetSystemId == 8
        assert self.failedResetOperatingSystemTimeToLive.targetId == 43
        assert self.failedResetOperatingSystemTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedResetOperatingSystemTimeToLive.targetClassName == "NewTarget"
        assert self.failedResetOperatingSystemTimeToLive.targetClassId == 11
        assert self.failedResetOperatingSystemTimeToLive.targetClassCode == 257
        assert self.failedResetOperatingSystemTimeToLive.description == "updated"

        assert self.failedResetOperatingSystemTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedResetOperatingSystemTimeToLive.update("not_a_dict") == False
        assert self.failedResetOperatingSystemTimeToLive.update({"readOnly": True}) == True
        assert self.failedResetOperatingSystemTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedResetOperatingSystemTimeToLive.to_dict()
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
        assert data["checksum"] == self.failedResetOperatingSystemTimeToLive.checksum
        assert "checksum" not in self.failedResetOperatingSystemTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedResetOperatingSystemTimeToLive(readOnly=False)
        assert target.from_dict(self.failedResetOperatingSystemTimeToLive.to_dict()) == True
        assert target == self.failedResetOperatingSystemTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedResetOperatingSystemTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedResetOperatingSystemTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedResetOperatingSystemTimeToLive)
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
        assert self.failedResetOperatingSystemTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedResetOperatingSystemTimeToLive.uuid == "restored-uuid"
        assert self.failedResetOperatingSystemTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedResetOperatingSystemTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedResetOperatingSystemTimeToLive.checksum
        assert self.failedResetOperatingSystemTimeToLive.restore_identity({}) == False
        assert self.failedResetOperatingSystemTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedResetOperatingSystemTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedResetOperatingSystemTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedResetOperatingSystemTimeToLive.clone()
            assert clone.uuid != self.failedResetOperatingSystemTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedResetOperatingSystemTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedResetOperatingSystemTimeToLive = self.build_failedResetOperatingSystemTimeToLive(readOnly=True)
        assert lockedFailedResetOperatingSystemTimeToLive.unlock() == True
        assert lockedFailedResetOperatingSystemTimeToLive.instanceVersion == 2
        assert lockedFailedResetOperatingSystemTimeToLive.unlock() == False
        assert lockedFailedResetOperatingSystemTimeToLive.instanceVersion == 2
