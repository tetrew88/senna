"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedRegisterOperatingSystem import *

class Test_failedRegisterOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedRegisterOperatingSystem

            attribute:
                failedRegisterOperatingSystem: class to test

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

    def build_failedRegisterOperatingSystem(self, readOnly: bool = False):
        return FailedRegisterOperatingSystem(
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
            eventType="failedRegisterOperatingSystem",
            event="failed register operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterOperatingSystem",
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
            self.failedRegisterOperatingSystem = self.build_failedRegisterOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRegisterOperatingSystem, FailedRegisterOperatingSystem)
        assert isinstance(self.failedRegisterOperatingSystem, OperatingSystemStorageError)
        assert isinstance(self.failedRegisterOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedRegisterOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedRegisterOperatingSystem, FailedRegisterSystemComponent)
        assert isinstance(self.failedRegisterOperatingSystem, SystemComponentStorageError)
        assert isinstance(self.failedRegisterOperatingSystem, SystemComponentError)
        assert isinstance(self.failedRegisterOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedRegisterOperatingSystem, ClassStorageError)
        assert isinstance(self.failedRegisterOperatingSystem, ClassStorageEvent)
        assert isinstance(self.failedRegisterOperatingSystem, ClassError)
        assert isinstance(self.failedRegisterOperatingSystem, ClassEvent)
        assert isinstance(self.failedRegisterOperatingSystem, Error)
        assert isinstance(self.failedRegisterOperatingSystem, Event)
        assert isinstance(self.failedRegisterOperatingSystem, MainClass)
        assert isinstance(self.failedRegisterOperatingSystem, Exception)

        assert self.failedRegisterOperatingSystem.id == 1
        assert self.failedRegisterOperatingSystem.storageName == "test storage"
        assert self.failedRegisterOperatingSystem.storageAction == "saved"
        assert self.failedRegisterOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedRegisterOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedRegisterOperatingSystem.targetComponentName == "test component"
        assert self.failedRegisterOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedRegisterOperatingSystem.targetSystemId == 7
        assert self.failedRegisterOperatingSystem.targetId == 42
        assert self.failedRegisterOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRegisterOperatingSystem.targetClassName == "TestTarget"
        assert self.failedRegisterOperatingSystem.targetClassId == 10
        assert self.failedRegisterOperatingSystem.targetClassCode == 256
        assert self.failedRegisterOperatingSystem.eventType == "failedRegisterOperatingSystem"
        assert self.failedRegisterOperatingSystem.event == "failed register operating system"
        assert self.failedRegisterOperatingSystem.classType == "FailedRegisterOperatingSystem"
        assert self.failedRegisterOperatingSystem.className == "FailedRegisterOperatingSystem"
        assert self.failedRegisterOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedRegisterOperatingSystem = FailedRegisterOperatingSystem()
        assert defaultFailedRegisterOperatingSystem.id == 0
        assert defaultFailedRegisterOperatingSystem.readOnly == True
        assert defaultFailedRegisterOperatingSystem.storageName == ""
        assert defaultFailedRegisterOperatingSystem.storageAction == "register"
        assert defaultFailedRegisterOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedRegisterOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedRegisterOperatingSystem.targetComponentName == ""
        assert defaultFailedRegisterOperatingSystem.targetComponentType == ""
        assert defaultFailedRegisterOperatingSystem.targetSystemId == 0
        assert defaultFailedRegisterOperatingSystem.targetId == 0
        assert defaultFailedRegisterOperatingSystem.targetClassUuid == ""
        assert defaultFailedRegisterOperatingSystem.targetClassName == ""
        assert defaultFailedRegisterOperatingSystem.targetClassId == 0
        assert defaultFailedRegisterOperatingSystem.targetClassCode == 0
        assert defaultFailedRegisterOperatingSystem.eventType == "operatingSystemStorageError"
        assert defaultFailedRegisterOperatingSystem.event == "failed register operating system"
        assert defaultFailedRegisterOperatingSystem.eventCode == 500
        assert defaultFailedRegisterOperatingSystem.eventLevel == 2
        assert defaultFailedRegisterOperatingSystem.classType == "FailedRegisterOperatingSystem"
        assert defaultFailedRegisterOperatingSystem.className == "FailedRegisterOperatingSystem"
        assert defaultFailedRegisterOperatingSystem.isConform == True

        with self.assertRaises(FailedRegisterOperatingSystem):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(OperatingSystemStorageError):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(FailedRegisterSystemComponent):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(ClassStorageError):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedRegisterOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedRegisterOperatingSystem

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                FailedRegisterOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRegisterOperatingSystem.to_dict()
        createdFailedRegisterOperatingSystem = FailedRegisterOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedRegisterOperatingSystem, FailedRegisterOperatingSystem)
        assert createdFailedRegisterOperatingSystem == self.failedRegisterOperatingSystem
        assert createdFailedRegisterOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRegisterOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRegisterOperatingSystem = FailedRegisterOperatingSystem.__init_from_json__(self.failedRegisterOperatingSystem.to_json())
        assert isinstance(createdFailedRegisterOperatingSystem, FailedRegisterOperatingSystem)
        assert createdFailedRegisterOperatingSystem == self.failedRegisterOperatingSystem

        with self.assertRaises(TypeError):
            FailedRegisterOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRegisterOperatingSystem = FailedRegisterOperatingSystem.__init_from_bytes__(self.failedRegisterOperatingSystem.to_bytes())
        assert isinstance(createdFailedRegisterOperatingSystem, FailedRegisterOperatingSystem)
        assert createdFailedRegisterOperatingSystem == self.failedRegisterOperatingSystem

        with self.assertRaises(TypeError):
            FailedRegisterOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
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
            setattr(self.failedRegisterOperatingSystem, attributeName, newValue)
            assert getattr(self.failedRegisterOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterOperatingSystem, attributeName, badValue)
            assert getattr(self.failedRegisterOperatingSystem, attributeName) == newValue

            self.failedRegisterOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRegisterOperatingSystem, attributeName, newValue)
            self.failedRegisterOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRegisterOperatingSystem.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
            value = getattr(self.failedRegisterOperatingSystem, attributeName)
            setattr(self.failedRegisterOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedRegisterOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedRegisterOperatingSystem.check_attributes_conformity() == False
            assert self.failedRegisterOperatingSystem.isConform == False
            assert str(self.failedRegisterOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedRegisterOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedRegisterOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedRegisterOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRegisterOperatingSystem.set_target_from_instance(source) == True
        assert self.failedRegisterOperatingSystem.targetId == 55
        assert self.failedRegisterOperatingSystem.targetClassUuid == source.uuid
        assert self.failedRegisterOperatingSystem.targetClassName == source.className
        assert self.failedRegisterOperatingSystem.targetClassId == 12
        assert self.failedRegisterOperatingSystem.targetClassCode == 0x120
        assert self.failedRegisterOperatingSystem.targetComponentName == source.componentName
        assert self.failedRegisterOperatingSystem.targetComponentType == source.componentType
        assert self.failedRegisterOperatingSystem.targetSystemId == source.systemId
        assert self.failedRegisterOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRegisterOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedRegisterOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedRegisterOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedRegisterOperatingSystem.set_target_from_instance(source) == False

        self.failedRegisterOperatingSystem.lock()
        assert self.failedRegisterOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRegisterOperatingSystem.set_target_from_component(source) == True
        assert self.failedRegisterOperatingSystem.targetId == 55
        assert self.failedRegisterOperatingSystem.targetClassUuid == source.uuid
        assert self.failedRegisterOperatingSystem.targetClassName == source.className
        assert self.failedRegisterOperatingSystem.targetClassId == 12
        assert self.failedRegisterOperatingSystem.targetClassCode == 0x120
        assert self.failedRegisterOperatingSystem.targetComponentName == source.componentName
        assert self.failedRegisterOperatingSystem.targetComponentType == source.componentType
        assert self.failedRegisterOperatingSystem.targetSystemId == source.systemId
        assert self.failedRegisterOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRegisterOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedRegisterOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedRegisterOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedRegisterOperatingSystem.set_target_from_component(source) == False

        self.failedRegisterOperatingSystem.lock()
        assert self.failedRegisterOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRegisterOperatingSystem.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.failedRegisterOperatingSystem.storageName == "new storage"
        assert self.failedRegisterOperatingSystem.storageAction == "loaded"
        assert self.failedRegisterOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedRegisterOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedRegisterOperatingSystem.targetComponentName == "new component"
        assert self.failedRegisterOperatingSystem.targetComponentType == "soundCard"
        assert self.failedRegisterOperatingSystem.targetSystemId == 8
        assert self.failedRegisterOperatingSystem.targetId == 43
        assert self.failedRegisterOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedRegisterOperatingSystem.targetClassName == "NewTarget"
        assert self.failedRegisterOperatingSystem.targetClassId == 11
        assert self.failedRegisterOperatingSystem.targetClassCode == 257
        assert self.failedRegisterOperatingSystem.description == "updated"

        assert self.failedRegisterOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedRegisterOperatingSystem.update("not_a_dict") == False
        assert self.failedRegisterOperatingSystem.update({"readOnly": True}) == True
        assert self.failedRegisterOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRegisterOperatingSystem.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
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
        assert data["checksum"] == self.failedRegisterOperatingSystem.checksum
        assert "checksum" not in self.failedRegisterOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRegisterOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedRegisterOperatingSystem.to_dict()) == True
        assert target == self.failedRegisterOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRegisterOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRegisterOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRegisterOperatingSystem)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.failedRegisterOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRegisterOperatingSystem.uuid == "restored-uuid"
        assert self.failedRegisterOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRegisterOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRegisterOperatingSystem.checksum
        assert self.failedRegisterOperatingSystem.restore_identity({}) == False
        assert self.failedRegisterOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRegisterOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRegisterOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRegisterOperatingSystem.clone()
            assert clone.uuid != self.failedRegisterOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRegisterOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRegisterOperatingSystem = self.build_failedRegisterOperatingSystem(readOnly=True)
        assert lockedFailedRegisterOperatingSystem.unlock() == True
        assert lockedFailedRegisterOperatingSystem.instanceVersion == 2
        assert lockedFailedRegisterOperatingSystem.unlock() == False
        assert lockedFailedRegisterOperatingSystem.instanceVersion == 2
