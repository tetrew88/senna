"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedUnregisterOperatingSystem import *

class Test_failedUnregisterOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterOperatingSystem

            attribute:
                failedUnregisterOperatingSystem: class to test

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

    def build_failedUnregisterOperatingSystem(self, readOnly: bool = False):
        return FailedUnregisterOperatingSystem(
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
            eventType="failedUnregisterOperatingSystem",
            event="failed unregister operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterOperatingSystem",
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
            self.failedUnregisterOperatingSystem = self.build_failedUnregisterOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterOperatingSystem, FailedUnregisterOperatingSystem)
        assert isinstance(self.failedUnregisterOperatingSystem, OperatingSystemStorageError)
        assert isinstance(self.failedUnregisterOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedUnregisterOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedUnregisterOperatingSystem, FailedUnregisterSystemComponent)
        assert isinstance(self.failedUnregisterOperatingSystem, SystemComponentStorageError)
        assert isinstance(self.failedUnregisterOperatingSystem, SystemComponentError)
        assert isinstance(self.failedUnregisterOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedUnregisterOperatingSystem, ClassStorageError)
        assert isinstance(self.failedUnregisterOperatingSystem, ClassStorageEvent)
        assert isinstance(self.failedUnregisterOperatingSystem, ClassError)
        assert isinstance(self.failedUnregisterOperatingSystem, ClassEvent)
        assert isinstance(self.failedUnregisterOperatingSystem, Error)
        assert isinstance(self.failedUnregisterOperatingSystem, Event)
        assert isinstance(self.failedUnregisterOperatingSystem, MainClass)
        assert isinstance(self.failedUnregisterOperatingSystem, Exception)

        assert self.failedUnregisterOperatingSystem.id == 1
        assert self.failedUnregisterOperatingSystem.storageName == "test storage"
        assert self.failedUnregisterOperatingSystem.storageAction == "saved"
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUnregisterOperatingSystem.targetComponentName == "test component"
        assert self.failedUnregisterOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedUnregisterOperatingSystem.targetSystemId == 7
        assert self.failedUnregisterOperatingSystem.targetId == 42
        assert self.failedUnregisterOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnregisterOperatingSystem.targetClassName == "TestTarget"
        assert self.failedUnregisterOperatingSystem.targetClassId == 10
        assert self.failedUnregisterOperatingSystem.targetClassCode == 256
        assert self.failedUnregisterOperatingSystem.eventType == "failedUnregisterOperatingSystem"
        assert self.failedUnregisterOperatingSystem.event == "failed unregister operating system"
        assert self.failedUnregisterOperatingSystem.classType == "FailedUnregisterOperatingSystem"
        assert self.failedUnregisterOperatingSystem.className == "FailedUnregisterOperatingSystem"
        assert self.failedUnregisterOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedUnregisterOperatingSystem = FailedUnregisterOperatingSystem()
        assert defaultFailedUnregisterOperatingSystem.id == 0
        assert defaultFailedUnregisterOperatingSystem.readOnly == True
        assert defaultFailedUnregisterOperatingSystem.storageName == ""
        assert defaultFailedUnregisterOperatingSystem.storageAction == "unregister"
        assert defaultFailedUnregisterOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedUnregisterOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedUnregisterOperatingSystem.targetComponentName == ""
        assert defaultFailedUnregisterOperatingSystem.targetComponentType == ""
        assert defaultFailedUnregisterOperatingSystem.targetSystemId == 0
        assert defaultFailedUnregisterOperatingSystem.targetId == 0
        assert defaultFailedUnregisterOperatingSystem.targetClassUuid == ""
        assert defaultFailedUnregisterOperatingSystem.targetClassName == ""
        assert defaultFailedUnregisterOperatingSystem.targetClassId == 0
        assert defaultFailedUnregisterOperatingSystem.targetClassCode == 0
        assert defaultFailedUnregisterOperatingSystem.eventType == "operatingSystemStorageError"
        assert defaultFailedUnregisterOperatingSystem.event == "failed unregister operating system"
        assert defaultFailedUnregisterOperatingSystem.eventCode == 500
        assert defaultFailedUnregisterOperatingSystem.eventLevel == 2
        assert defaultFailedUnregisterOperatingSystem.classType == "FailedUnregisterOperatingSystem"
        assert defaultFailedUnregisterOperatingSystem.className == "FailedUnregisterOperatingSystem"
        assert defaultFailedUnregisterOperatingSystem.isConform == True

        with self.assertRaises(FailedUnregisterOperatingSystem):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(OperatingSystemStorageError):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(FailedUnregisterSystemComponent):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(ClassStorageError):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedUnregisterOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedUnregisterOperatingSystem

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
                FailedUnregisterOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterOperatingSystem.to_dict()
        createdFailedUnregisterOperatingSystem = FailedUnregisterOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnregisterOperatingSystem, FailedUnregisterOperatingSystem)
        assert createdFailedUnregisterOperatingSystem == self.failedUnregisterOperatingSystem
        assert createdFailedUnregisterOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnregisterOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnregisterOperatingSystem = FailedUnregisterOperatingSystem.__init_from_json__(self.failedUnregisterOperatingSystem.to_json())
        assert isinstance(createdFailedUnregisterOperatingSystem, FailedUnregisterOperatingSystem)
        assert createdFailedUnregisterOperatingSystem == self.failedUnregisterOperatingSystem

        with self.assertRaises(TypeError):
            FailedUnregisterOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnregisterOperatingSystem = FailedUnregisterOperatingSystem.__init_from_bytes__(self.failedUnregisterOperatingSystem.to_bytes())
        assert isinstance(createdFailedUnregisterOperatingSystem, FailedUnregisterOperatingSystem)
        assert createdFailedUnregisterOperatingSystem == self.failedUnregisterOperatingSystem

        with self.assertRaises(TypeError):
            FailedUnregisterOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnregisterOperatingSystem, attributeName, newValue)
            assert getattr(self.failedUnregisterOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterOperatingSystem, attributeName, badValue)
            assert getattr(self.failedUnregisterOperatingSystem, attributeName) == newValue

            self.failedUnregisterOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnregisterOperatingSystem, attributeName, newValue)
            self.failedUnregisterOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnregisterOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedUnregisterOperatingSystem, attributeName)
            setattr(self.failedUnregisterOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedUnregisterOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedUnregisterOperatingSystem.check_attributes_conformity() == False
            assert self.failedUnregisterOperatingSystem.isConform == False
            assert str(self.failedUnregisterOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedUnregisterOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedUnregisterOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedUnregisterOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnregisterOperatingSystem.set_target_from_instance(source) == True
        assert self.failedUnregisterOperatingSystem.targetId == 55
        assert self.failedUnregisterOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUnregisterOperatingSystem.targetClassName == source.className
        assert self.failedUnregisterOperatingSystem.targetClassId == 12
        assert self.failedUnregisterOperatingSystem.targetClassCode == 0x120
        assert self.failedUnregisterOperatingSystem.targetComponentName == source.componentName
        assert self.failedUnregisterOperatingSystem.targetComponentType == source.componentType
        assert self.failedUnregisterOperatingSystem.targetSystemId == source.systemId
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUnregisterOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedUnregisterOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterOperatingSystem.set_target_from_instance(source) == False

        self.failedUnregisterOperatingSystem.lock()
        assert self.failedUnregisterOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnregisterOperatingSystem.set_target_from_component(source) == True
        assert self.failedUnregisterOperatingSystem.targetId == 55
        assert self.failedUnregisterOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUnregisterOperatingSystem.targetClassName == source.className
        assert self.failedUnregisterOperatingSystem.targetClassId == 12
        assert self.failedUnregisterOperatingSystem.targetClassCode == 0x120
        assert self.failedUnregisterOperatingSystem.targetComponentName == source.componentName
        assert self.failedUnregisterOperatingSystem.targetComponentType == source.componentType
        assert self.failedUnregisterOperatingSystem.targetSystemId == source.systemId
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUnregisterOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedUnregisterOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterOperatingSystem.set_target_from_component(source) == False

        self.failedUnregisterOperatingSystem.lock()
        assert self.failedUnregisterOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnregisterOperatingSystem.update({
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
        assert self.failedUnregisterOperatingSystem.storageName == "new storage"
        assert self.failedUnregisterOperatingSystem.storageAction == "loaded"
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedUnregisterOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUnregisterOperatingSystem.targetComponentName == "new component"
        assert self.failedUnregisterOperatingSystem.targetComponentType == "soundCard"
        assert self.failedUnregisterOperatingSystem.targetSystemId == 8
        assert self.failedUnregisterOperatingSystem.targetId == 43
        assert self.failedUnregisterOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedUnregisterOperatingSystem.targetClassName == "NewTarget"
        assert self.failedUnregisterOperatingSystem.targetClassId == 11
        assert self.failedUnregisterOperatingSystem.targetClassCode == 257
        assert self.failedUnregisterOperatingSystem.description == "updated"

        assert self.failedUnregisterOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedUnregisterOperatingSystem.update("not_a_dict") == False
        assert self.failedUnregisterOperatingSystem.update({"readOnly": True}) == True
        assert self.failedUnregisterOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnregisterOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedUnregisterOperatingSystem.checksum
        assert "checksum" not in self.failedUnregisterOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnregisterOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedUnregisterOperatingSystem.to_dict()) == True
        assert target == self.failedUnregisterOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnregisterOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnregisterOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnregisterOperatingSystem)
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
        assert self.failedUnregisterOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnregisterOperatingSystem.uuid == "restored-uuid"
        assert self.failedUnregisterOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnregisterOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnregisterOperatingSystem.checksum
        assert self.failedUnregisterOperatingSystem.restore_identity({}) == False
        assert self.failedUnregisterOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnregisterOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnregisterOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnregisterOperatingSystem.clone()
            assert clone.uuid != self.failedUnregisterOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnregisterOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnregisterOperatingSystem = self.build_failedUnregisterOperatingSystem(readOnly=True)
        assert lockedFailedUnregisterOperatingSystem.unlock() == True
        assert lockedFailedUnregisterOperatingSystem.instanceVersion == 2
        assert lockedFailedUnregisterOperatingSystem.unlock() == False
        assert lockedFailedUnregisterOperatingSystem.instanceVersion == 2
