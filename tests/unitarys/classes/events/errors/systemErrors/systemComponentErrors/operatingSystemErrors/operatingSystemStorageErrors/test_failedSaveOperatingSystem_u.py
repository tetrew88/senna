"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedSaveOperatingSystem import *

class Test_failedSaveOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedSaveOperatingSystem

            attribute:
                failedSaveOperatingSystem: class to test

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

    def build_failedSaveOperatingSystem(self, readOnly: bool = False):
        return FailedSaveOperatingSystem(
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
            eventType="failedSaveOperatingSystem",
            event="failed save operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveOperatingSystem",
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
            self.failedSaveOperatingSystem = self.build_failedSaveOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSaveOperatingSystem, FailedSaveOperatingSystem)
        assert isinstance(self.failedSaveOperatingSystem, OperatingSystemStorageError)
        assert isinstance(self.failedSaveOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedSaveOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedSaveOperatingSystem, FailedSaveSystemComponent)
        assert isinstance(self.failedSaveOperatingSystem, SystemComponentStorageError)
        assert isinstance(self.failedSaveOperatingSystem, SystemComponentError)
        assert isinstance(self.failedSaveOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedSaveOperatingSystem, ClassStorageError)
        assert isinstance(self.failedSaveOperatingSystem, ClassStorageEvent)
        assert isinstance(self.failedSaveOperatingSystem, ClassError)
        assert isinstance(self.failedSaveOperatingSystem, ClassEvent)
        assert isinstance(self.failedSaveOperatingSystem, Error)
        assert isinstance(self.failedSaveOperatingSystem, Event)
        assert isinstance(self.failedSaveOperatingSystem, MainClass)
        assert isinstance(self.failedSaveOperatingSystem, Exception)

        assert self.failedSaveOperatingSystem.id == 1
        assert self.failedSaveOperatingSystem.storageName == "test storage"
        assert self.failedSaveOperatingSystem.storageAction == "saved"
        assert self.failedSaveOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedSaveOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedSaveOperatingSystem.targetComponentName == "test component"
        assert self.failedSaveOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedSaveOperatingSystem.targetSystemId == 7
        assert self.failedSaveOperatingSystem.targetId == 42
        assert self.failedSaveOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSaveOperatingSystem.targetClassName == "TestTarget"
        assert self.failedSaveOperatingSystem.targetClassId == 10
        assert self.failedSaveOperatingSystem.targetClassCode == 256
        assert self.failedSaveOperatingSystem.eventType == "failedSaveOperatingSystem"
        assert self.failedSaveOperatingSystem.event == "failed save operating system"
        assert self.failedSaveOperatingSystem.classType == "FailedSaveOperatingSystem"
        assert self.failedSaveOperatingSystem.className == "FailedSaveOperatingSystem"
        assert self.failedSaveOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedSaveOperatingSystem = FailedSaveOperatingSystem()
        assert defaultFailedSaveOperatingSystem.id == 0
        assert defaultFailedSaveOperatingSystem.readOnly == True
        assert defaultFailedSaveOperatingSystem.storageName == ""
        assert defaultFailedSaveOperatingSystem.storageAction == "save"
        assert defaultFailedSaveOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedSaveOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedSaveOperatingSystem.targetComponentName == ""
        assert defaultFailedSaveOperatingSystem.targetComponentType == ""
        assert defaultFailedSaveOperatingSystem.targetSystemId == 0
        assert defaultFailedSaveOperatingSystem.targetId == 0
        assert defaultFailedSaveOperatingSystem.targetClassUuid == ""
        assert defaultFailedSaveOperatingSystem.targetClassName == ""
        assert defaultFailedSaveOperatingSystem.targetClassId == 0
        assert defaultFailedSaveOperatingSystem.targetClassCode == 0
        assert defaultFailedSaveOperatingSystem.eventType == "operatingSystemStorageError"
        assert defaultFailedSaveOperatingSystem.event == "failed save operating system"
        assert defaultFailedSaveOperatingSystem.eventCode == 500
        assert defaultFailedSaveOperatingSystem.eventLevel == 2
        assert defaultFailedSaveOperatingSystem.classType == "FailedSaveOperatingSystem"
        assert defaultFailedSaveOperatingSystem.className == "FailedSaveOperatingSystem"
        assert defaultFailedSaveOperatingSystem.isConform == True

        with self.assertRaises(FailedSaveOperatingSystem):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(OperatingSystemStorageError):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(FailedSaveSystemComponent):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(ClassStorageError):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedSaveOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedSaveOperatingSystem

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
                FailedSaveOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSaveOperatingSystem.to_dict()
        createdFailedSaveOperatingSystem = FailedSaveOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedSaveOperatingSystem, FailedSaveOperatingSystem)
        assert createdFailedSaveOperatingSystem == self.failedSaveOperatingSystem
        assert createdFailedSaveOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSaveOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSaveOperatingSystem = FailedSaveOperatingSystem.__init_from_json__(self.failedSaveOperatingSystem.to_json())
        assert isinstance(createdFailedSaveOperatingSystem, FailedSaveOperatingSystem)
        assert createdFailedSaveOperatingSystem == self.failedSaveOperatingSystem

        with self.assertRaises(TypeError):
            FailedSaveOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSaveOperatingSystem = FailedSaveOperatingSystem.__init_from_bytes__(self.failedSaveOperatingSystem.to_bytes())
        assert isinstance(createdFailedSaveOperatingSystem, FailedSaveOperatingSystem)
        assert createdFailedSaveOperatingSystem == self.failedSaveOperatingSystem

        with self.assertRaises(TypeError):
            FailedSaveOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSaveOperatingSystem, attributeName, newValue)
            assert getattr(self.failedSaveOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveOperatingSystem, attributeName, badValue)
            assert getattr(self.failedSaveOperatingSystem, attributeName) == newValue

            self.failedSaveOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSaveOperatingSystem, attributeName, newValue)
            self.failedSaveOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSaveOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedSaveOperatingSystem, attributeName)
            setattr(self.failedSaveOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedSaveOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedSaveOperatingSystem.check_attributes_conformity() == False
            assert self.failedSaveOperatingSystem.isConform == False
            assert str(self.failedSaveOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedSaveOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedSaveOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedSaveOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSaveOperatingSystem.set_target_from_instance(source) == True
        assert self.failedSaveOperatingSystem.targetId == 55
        assert self.failedSaveOperatingSystem.targetClassUuid == source.uuid
        assert self.failedSaveOperatingSystem.targetClassName == source.className
        assert self.failedSaveOperatingSystem.targetClassId == 12
        assert self.failedSaveOperatingSystem.targetClassCode == 0x120
        assert self.failedSaveOperatingSystem.targetComponentName == source.componentName
        assert self.failedSaveOperatingSystem.targetComponentType == source.componentType
        assert self.failedSaveOperatingSystem.targetSystemId == source.systemId
        assert self.failedSaveOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedSaveOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedSaveOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedSaveOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedSaveOperatingSystem.set_target_from_instance(source) == False

        self.failedSaveOperatingSystem.lock()
        assert self.failedSaveOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSaveOperatingSystem.set_target_from_component(source) == True
        assert self.failedSaveOperatingSystem.targetId == 55
        assert self.failedSaveOperatingSystem.targetClassUuid == source.uuid
        assert self.failedSaveOperatingSystem.targetClassName == source.className
        assert self.failedSaveOperatingSystem.targetClassId == 12
        assert self.failedSaveOperatingSystem.targetClassCode == 0x120
        assert self.failedSaveOperatingSystem.targetComponentName == source.componentName
        assert self.failedSaveOperatingSystem.targetComponentType == source.componentType
        assert self.failedSaveOperatingSystem.targetSystemId == source.systemId
        assert self.failedSaveOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedSaveOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedSaveOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedSaveOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedSaveOperatingSystem.set_target_from_component(source) == False

        self.failedSaveOperatingSystem.lock()
        assert self.failedSaveOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSaveOperatingSystem.update({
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
        assert self.failedSaveOperatingSystem.storageName == "new storage"
        assert self.failedSaveOperatingSystem.storageAction == "loaded"
        assert self.failedSaveOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedSaveOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedSaveOperatingSystem.targetComponentName == "new component"
        assert self.failedSaveOperatingSystem.targetComponentType == "soundCard"
        assert self.failedSaveOperatingSystem.targetSystemId == 8
        assert self.failedSaveOperatingSystem.targetId == 43
        assert self.failedSaveOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedSaveOperatingSystem.targetClassName == "NewTarget"
        assert self.failedSaveOperatingSystem.targetClassId == 11
        assert self.failedSaveOperatingSystem.targetClassCode == 257
        assert self.failedSaveOperatingSystem.description == "updated"

        assert self.failedSaveOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedSaveOperatingSystem.update("not_a_dict") == False
        assert self.failedSaveOperatingSystem.update({"readOnly": True}) == True
        assert self.failedSaveOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSaveOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedSaveOperatingSystem.checksum
        assert "checksum" not in self.failedSaveOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSaveOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedSaveOperatingSystem.to_dict()) == True
        assert target == self.failedSaveOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSaveOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSaveOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSaveOperatingSystem)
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
        assert self.failedSaveOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSaveOperatingSystem.uuid == "restored-uuid"
        assert self.failedSaveOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSaveOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSaveOperatingSystem.checksum
        assert self.failedSaveOperatingSystem.restore_identity({}) == False
        assert self.failedSaveOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSaveOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSaveOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSaveOperatingSystem.clone()
            assert clone.uuid != self.failedSaveOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSaveOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSaveOperatingSystem = self.build_failedSaveOperatingSystem(readOnly=True)
        assert lockedFailedSaveOperatingSystem.unlock() == True
        assert lockedFailedSaveOperatingSystem.instanceVersion == 2
        assert lockedFailedSaveOperatingSystem.unlock() == False
        assert lockedFailedSaveOperatingSystem.instanceVersion == 2
