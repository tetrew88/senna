"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCloneOperatingSystem import *

class Test_failedCloneOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedCloneOperatingSystem

            attribute:
                failedCloneOperatingSystem: class to test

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

    def build_failedCloneOperatingSystem(self, readOnly: bool = False):
        return FailedCloneOperatingSystem(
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
            eventType="failedCloneOperatingSystem",
            event="failed clone operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneOperatingSystem",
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
            self.failedCloneOperatingSystem = self.build_failedCloneOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCloneOperatingSystem, FailedCloneOperatingSystem)
        assert isinstance(self.failedCloneOperatingSystem, OperatingSystemLifeCycleError)
        assert isinstance(self.failedCloneOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedCloneOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedCloneOperatingSystem, FailedCloneSystemComponent)
        assert isinstance(self.failedCloneOperatingSystem, SystemComponentLifeCycleError)
        assert isinstance(self.failedCloneOperatingSystem, SystemComponentError)
        assert isinstance(self.failedCloneOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedCloneOperatingSystem, ClassLifeCycleError)
        assert isinstance(self.failedCloneOperatingSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneOperatingSystem, ClassError)
        assert isinstance(self.failedCloneOperatingSystem, ClassEvent)
        assert isinstance(self.failedCloneOperatingSystem, Error)
        assert isinstance(self.failedCloneOperatingSystem, Event)
        assert isinstance(self.failedCloneOperatingSystem, MainClass)
        assert isinstance(self.failedCloneOperatingSystem, Exception)

        assert self.failedCloneOperatingSystem.id == 1
        assert self.failedCloneOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedCloneOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedCloneOperatingSystem.targetComponentName == "test component"
        assert self.failedCloneOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedCloneOperatingSystem.targetSystemId == 7
        assert self.failedCloneOperatingSystem.targetId == 42
        assert self.failedCloneOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCloneOperatingSystem.targetClassName == "TestTarget"
        assert self.failedCloneOperatingSystem.targetClassId == 10
        assert self.failedCloneOperatingSystem.targetClassCode == 256
        assert self.failedCloneOperatingSystem.eventType == "failedCloneOperatingSystem"
        assert self.failedCloneOperatingSystem.event == "failed clone operating system"
        assert self.failedCloneOperatingSystem.classType == "FailedCloneOperatingSystem"
        assert self.failedCloneOperatingSystem.className == "FailedCloneOperatingSystem"
        assert self.failedCloneOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedCloneOperatingSystem = FailedCloneOperatingSystem()
        assert defaultFailedCloneOperatingSystem.id == 0
        assert defaultFailedCloneOperatingSystem.readOnly == True
        assert defaultFailedCloneOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedCloneOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedCloneOperatingSystem.targetComponentName == ""
        assert defaultFailedCloneOperatingSystem.targetComponentType == ""
        assert defaultFailedCloneOperatingSystem.targetSystemId == 0
        assert defaultFailedCloneOperatingSystem.targetId == 0
        assert defaultFailedCloneOperatingSystem.targetClassUuid == ""
        assert defaultFailedCloneOperatingSystem.targetClassName == ""
        assert defaultFailedCloneOperatingSystem.targetClassId == 0
        assert defaultFailedCloneOperatingSystem.targetClassCode == 0
        assert defaultFailedCloneOperatingSystem.eventType == "operatingSystemLifeCycleError"
        assert defaultFailedCloneOperatingSystem.event == "failed clone operating system"
        assert defaultFailedCloneOperatingSystem.eventCode == 500
        assert defaultFailedCloneOperatingSystem.eventLevel == 2
        assert defaultFailedCloneOperatingSystem.classType == "FailedCloneOperatingSystem"
        assert defaultFailedCloneOperatingSystem.className == "FailedCloneOperatingSystem"
        assert defaultFailedCloneOperatingSystem.isConform == True

        with self.assertRaises(FailedCloneOperatingSystem):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(FailedCloneSystemComponent):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedCloneOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedCloneOperatingSystem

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
                FailedCloneOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCloneOperatingSystem.to_dict()
        createdFailedCloneOperatingSystem = FailedCloneOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedCloneOperatingSystem, FailedCloneOperatingSystem)
        assert createdFailedCloneOperatingSystem == self.failedCloneOperatingSystem
        assert createdFailedCloneOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCloneOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCloneOperatingSystem = FailedCloneOperatingSystem.__init_from_json__(self.failedCloneOperatingSystem.to_json())
        assert isinstance(createdFailedCloneOperatingSystem, FailedCloneOperatingSystem)
        assert createdFailedCloneOperatingSystem == self.failedCloneOperatingSystem

        with self.assertRaises(TypeError):
            FailedCloneOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCloneOperatingSystem = FailedCloneOperatingSystem.__init_from_bytes__(self.failedCloneOperatingSystem.to_bytes())
        assert isinstance(createdFailedCloneOperatingSystem, FailedCloneOperatingSystem)
        assert createdFailedCloneOperatingSystem == self.failedCloneOperatingSystem

        with self.assertRaises(TypeError):
            FailedCloneOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCloneOperatingSystem, attributeName, newValue)
            assert getattr(self.failedCloneOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneOperatingSystem, attributeName, badValue)
            assert getattr(self.failedCloneOperatingSystem, attributeName) == newValue

            self.failedCloneOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCloneOperatingSystem, attributeName, newValue)
            self.failedCloneOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCloneOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedCloneOperatingSystem, attributeName)
            setattr(self.failedCloneOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedCloneOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedCloneOperatingSystem.check_attributes_conformity() == False
            assert self.failedCloneOperatingSystem.isConform == False
            assert str(self.failedCloneOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedCloneOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedCloneOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedCloneOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCloneOperatingSystem.set_target_from_instance(source) == True
        assert self.failedCloneOperatingSystem.targetId == 55
        assert self.failedCloneOperatingSystem.targetClassUuid == source.uuid
        assert self.failedCloneOperatingSystem.targetClassName == source.className
        assert self.failedCloneOperatingSystem.targetClassId == 12
        assert self.failedCloneOperatingSystem.targetClassCode == 0x120
        assert self.failedCloneOperatingSystem.targetComponentName == source.componentName
        assert self.failedCloneOperatingSystem.targetComponentType == source.componentType
        assert self.failedCloneOperatingSystem.targetSystemId == source.systemId
        assert self.failedCloneOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCloneOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCloneOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedCloneOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedCloneOperatingSystem.set_target_from_instance(source) == False

        self.failedCloneOperatingSystem.lock()
        assert self.failedCloneOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCloneOperatingSystem.set_target_from_component(source) == True
        assert self.failedCloneOperatingSystem.targetId == 55
        assert self.failedCloneOperatingSystem.targetClassUuid == source.uuid
        assert self.failedCloneOperatingSystem.targetClassName == source.className
        assert self.failedCloneOperatingSystem.targetClassId == 12
        assert self.failedCloneOperatingSystem.targetClassCode == 0x120
        assert self.failedCloneOperatingSystem.targetComponentName == source.componentName
        assert self.failedCloneOperatingSystem.targetComponentType == source.componentType
        assert self.failedCloneOperatingSystem.targetSystemId == source.systemId
        assert self.failedCloneOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCloneOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCloneOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedCloneOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedCloneOperatingSystem.set_target_from_component(source) == False

        self.failedCloneOperatingSystem.lock()
        assert self.failedCloneOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCloneOperatingSystem.update({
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
        assert self.failedCloneOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedCloneOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedCloneOperatingSystem.targetComponentName == "new component"
        assert self.failedCloneOperatingSystem.targetComponentType == "soundCard"
        assert self.failedCloneOperatingSystem.targetSystemId == 8
        assert self.failedCloneOperatingSystem.targetId == 43
        assert self.failedCloneOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedCloneOperatingSystem.targetClassName == "NewTarget"
        assert self.failedCloneOperatingSystem.targetClassId == 11
        assert self.failedCloneOperatingSystem.targetClassCode == 257
        assert self.failedCloneOperatingSystem.description == "updated"

        assert self.failedCloneOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedCloneOperatingSystem.update("not_a_dict") == False
        assert self.failedCloneOperatingSystem.update({"readOnly": True}) == True
        assert self.failedCloneOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCloneOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedCloneOperatingSystem.checksum
        assert "checksum" not in self.failedCloneOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCloneOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedCloneOperatingSystem.to_dict()) == True
        assert target == self.failedCloneOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCloneOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCloneOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCloneOperatingSystem)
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
        assert self.failedCloneOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCloneOperatingSystem.uuid == "restored-uuid"
        assert self.failedCloneOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCloneOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCloneOperatingSystem.checksum
        assert self.failedCloneOperatingSystem.restore_identity({}) == False
        assert self.failedCloneOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCloneOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCloneOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCloneOperatingSystem.clone()
            assert clone.uuid != self.failedCloneOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCloneOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCloneOperatingSystem = self.build_failedCloneOperatingSystem(readOnly=True)
        assert lockedFailedCloneOperatingSystem.unlock() == True
        assert lockedFailedCloneOperatingSystem.instanceVersion == 2
        assert lockedFailedCloneOperatingSystem.unlock() == False
        assert lockedFailedCloneOperatingSystem.instanceVersion == 2
