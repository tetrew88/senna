"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedInitializeOperatingSystem import *

class Test_failedInitializeOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedInitializeOperatingSystem

            attribute:
                failedInitializeOperatingSystem: class to test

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

    def build_failedInitializeOperatingSystem(self, readOnly: bool = False):
        return FailedInitializeOperatingSystem(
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
            eventType="failedInitializeOperatingSystem",
            event="failed initialize operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeOperatingSystem",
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
            self.failedInitializeOperatingSystem = self.build_failedInitializeOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInitializeOperatingSystem, FailedInitializeOperatingSystem)
        assert isinstance(self.failedInitializeOperatingSystem, OperatingSystemLifeCycleError)
        assert isinstance(self.failedInitializeOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedInitializeOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedInitializeOperatingSystem, FailedInitializeSystemComponent)
        assert isinstance(self.failedInitializeOperatingSystem, SystemComponentLifeCycleError)
        assert isinstance(self.failedInitializeOperatingSystem, SystemComponentError)
        assert isinstance(self.failedInitializeOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedInitializeOperatingSystem, ClassLifeCycleError)
        assert isinstance(self.failedInitializeOperatingSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedInitializeOperatingSystem, ClassError)
        assert isinstance(self.failedInitializeOperatingSystem, ClassEvent)
        assert isinstance(self.failedInitializeOperatingSystem, Error)
        assert isinstance(self.failedInitializeOperatingSystem, Event)
        assert isinstance(self.failedInitializeOperatingSystem, MainClass)
        assert isinstance(self.failedInitializeOperatingSystem, Exception)

        assert self.failedInitializeOperatingSystem.id == 1
        assert self.failedInitializeOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedInitializeOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedInitializeOperatingSystem.targetComponentName == "test component"
        assert self.failedInitializeOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedInitializeOperatingSystem.targetSystemId == 7
        assert self.failedInitializeOperatingSystem.targetId == 42
        assert self.failedInitializeOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInitializeOperatingSystem.targetClassName == "TestTarget"
        assert self.failedInitializeOperatingSystem.targetClassId == 10
        assert self.failedInitializeOperatingSystem.targetClassCode == 256
        assert self.failedInitializeOperatingSystem.eventType == "failedInitializeOperatingSystem"
        assert self.failedInitializeOperatingSystem.event == "failed initialize operating system"
        assert self.failedInitializeOperatingSystem.classType == "FailedInitializeOperatingSystem"
        assert self.failedInitializeOperatingSystem.className == "FailedInitializeOperatingSystem"
        assert self.failedInitializeOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedInitializeOperatingSystem = FailedInitializeOperatingSystem()
        assert defaultFailedInitializeOperatingSystem.id == 0
        assert defaultFailedInitializeOperatingSystem.readOnly == True
        assert defaultFailedInitializeOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedInitializeOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedInitializeOperatingSystem.targetComponentName == ""
        assert defaultFailedInitializeOperatingSystem.targetComponentType == ""
        assert defaultFailedInitializeOperatingSystem.targetSystemId == 0
        assert defaultFailedInitializeOperatingSystem.targetId == 0
        assert defaultFailedInitializeOperatingSystem.targetClassUuid == ""
        assert defaultFailedInitializeOperatingSystem.targetClassName == ""
        assert defaultFailedInitializeOperatingSystem.targetClassId == 0
        assert defaultFailedInitializeOperatingSystem.targetClassCode == 0
        assert defaultFailedInitializeOperatingSystem.eventType == "operatingSystemLifeCycleError"
        assert defaultFailedInitializeOperatingSystem.event == "failed initialize operating system"
        assert defaultFailedInitializeOperatingSystem.eventCode == 500
        assert defaultFailedInitializeOperatingSystem.eventLevel == 2
        assert defaultFailedInitializeOperatingSystem.classType == "FailedInitializeOperatingSystem"
        assert defaultFailedInitializeOperatingSystem.className == "FailedInitializeOperatingSystem"
        assert defaultFailedInitializeOperatingSystem.isConform == True

        with self.assertRaises(FailedInitializeOperatingSystem):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(FailedInitializeSystemComponent):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedInitializeOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedInitializeOperatingSystem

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
                FailedInitializeOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInitializeOperatingSystem.to_dict()
        createdFailedInitializeOperatingSystem = FailedInitializeOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedInitializeOperatingSystem, FailedInitializeOperatingSystem)
        assert createdFailedInitializeOperatingSystem == self.failedInitializeOperatingSystem
        assert createdFailedInitializeOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInitializeOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInitializeOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInitializeOperatingSystem = FailedInitializeOperatingSystem.__init_from_json__(self.failedInitializeOperatingSystem.to_json())
        assert isinstance(createdFailedInitializeOperatingSystem, FailedInitializeOperatingSystem)
        assert createdFailedInitializeOperatingSystem == self.failedInitializeOperatingSystem

        with self.assertRaises(TypeError):
            FailedInitializeOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInitializeOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInitializeOperatingSystem = FailedInitializeOperatingSystem.__init_from_bytes__(self.failedInitializeOperatingSystem.to_bytes())
        assert isinstance(createdFailedInitializeOperatingSystem, FailedInitializeOperatingSystem)
        assert createdFailedInitializeOperatingSystem == self.failedInitializeOperatingSystem

        with self.assertRaises(TypeError):
            FailedInitializeOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInitializeOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInitializeOperatingSystem, attributeName, newValue)
            assert getattr(self.failedInitializeOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInitializeOperatingSystem, attributeName, badValue)
            assert getattr(self.failedInitializeOperatingSystem, attributeName) == newValue

            self.failedInitializeOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInitializeOperatingSystem, attributeName, newValue)
            self.failedInitializeOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInitializeOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedInitializeOperatingSystem, attributeName)
            setattr(self.failedInitializeOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedInitializeOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedInitializeOperatingSystem.check_attributes_conformity() == False
            assert self.failedInitializeOperatingSystem.isConform == False
            assert str(self.failedInitializeOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedInitializeOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedInitializeOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedInitializeOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInitializeOperatingSystem.set_target_from_instance(source) == True
        assert self.failedInitializeOperatingSystem.targetId == 55
        assert self.failedInitializeOperatingSystem.targetClassUuid == source.uuid
        assert self.failedInitializeOperatingSystem.targetClassName == source.className
        assert self.failedInitializeOperatingSystem.targetClassId == 12
        assert self.failedInitializeOperatingSystem.targetClassCode == 0x120
        assert self.failedInitializeOperatingSystem.targetComponentName == source.componentName
        assert self.failedInitializeOperatingSystem.targetComponentType == source.componentType
        assert self.failedInitializeOperatingSystem.targetSystemId == source.systemId
        assert self.failedInitializeOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedInitializeOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedInitializeOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedInitializeOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedInitializeOperatingSystem.set_target_from_instance(source) == False

        self.failedInitializeOperatingSystem.lock()
        assert self.failedInitializeOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInitializeOperatingSystem.set_target_from_component(source) == True
        assert self.failedInitializeOperatingSystem.targetId == 55
        assert self.failedInitializeOperatingSystem.targetClassUuid == source.uuid
        assert self.failedInitializeOperatingSystem.targetClassName == source.className
        assert self.failedInitializeOperatingSystem.targetClassId == 12
        assert self.failedInitializeOperatingSystem.targetClassCode == 0x120
        assert self.failedInitializeOperatingSystem.targetComponentName == source.componentName
        assert self.failedInitializeOperatingSystem.targetComponentType == source.componentType
        assert self.failedInitializeOperatingSystem.targetSystemId == source.systemId
        assert self.failedInitializeOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedInitializeOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedInitializeOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedInitializeOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedInitializeOperatingSystem.set_target_from_component(source) == False

        self.failedInitializeOperatingSystem.lock()
        assert self.failedInitializeOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInitializeOperatingSystem.update({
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
        assert self.failedInitializeOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedInitializeOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedInitializeOperatingSystem.targetComponentName == "new component"
        assert self.failedInitializeOperatingSystem.targetComponentType == "soundCard"
        assert self.failedInitializeOperatingSystem.targetSystemId == 8
        assert self.failedInitializeOperatingSystem.targetId == 43
        assert self.failedInitializeOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedInitializeOperatingSystem.targetClassName == "NewTarget"
        assert self.failedInitializeOperatingSystem.targetClassId == 11
        assert self.failedInitializeOperatingSystem.targetClassCode == 257
        assert self.failedInitializeOperatingSystem.description == "updated"

        assert self.failedInitializeOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedInitializeOperatingSystem.update("not_a_dict") == False
        assert self.failedInitializeOperatingSystem.update({"readOnly": True}) == True
        assert self.failedInitializeOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInitializeOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedInitializeOperatingSystem.checksum
        assert "checksum" not in self.failedInitializeOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInitializeOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedInitializeOperatingSystem.to_dict()) == True
        assert target == self.failedInitializeOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInitializeOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInitializeOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInitializeOperatingSystem)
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
        assert self.failedInitializeOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInitializeOperatingSystem.uuid == "restored-uuid"
        assert self.failedInitializeOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInitializeOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInitializeOperatingSystem.checksum
        assert self.failedInitializeOperatingSystem.restore_identity({}) == False
        assert self.failedInitializeOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInitializeOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInitializeOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInitializeOperatingSystem.clone()
            assert clone.uuid != self.failedInitializeOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInitializeOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInitializeOperatingSystem = self.build_failedInitializeOperatingSystem(readOnly=True)
        assert lockedFailedInitializeOperatingSystem.unlock() == True
        assert lockedFailedInitializeOperatingSystem.instanceVersion == 2
        assert lockedFailedInitializeOperatingSystem.unlock() == False
        assert lockedFailedInitializeOperatingSystem.instanceVersion == 2
