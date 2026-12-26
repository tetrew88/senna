"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedLoadOperatingSystem import *

class Test_failedLoadOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedLoadOperatingSystem

            attribute:
                failedLoadOperatingSystem: class to test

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

    def build_failedLoadOperatingSystem(self, readOnly: bool = False):
        return FailedLoadOperatingSystem(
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
            eventType="failedLoadOperatingSystem",
            event="failed load operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadOperatingSystem",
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
            self.failedLoadOperatingSystem = self.build_failedLoadOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLoadOperatingSystem, FailedLoadOperatingSystem)
        assert isinstance(self.failedLoadOperatingSystem, OperatingSystemStorageError)
        assert isinstance(self.failedLoadOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedLoadOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedLoadOperatingSystem, FailedLoadSystemComponent)
        assert isinstance(self.failedLoadOperatingSystem, SystemComponentStorageError)
        assert isinstance(self.failedLoadOperatingSystem, SystemComponentError)
        assert isinstance(self.failedLoadOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedLoadOperatingSystem, ClassStorageError)
        assert isinstance(self.failedLoadOperatingSystem, ClassStorageEvent)
        assert isinstance(self.failedLoadOperatingSystem, ClassError)
        assert isinstance(self.failedLoadOperatingSystem, ClassEvent)
        assert isinstance(self.failedLoadOperatingSystem, Error)
        assert isinstance(self.failedLoadOperatingSystem, Event)
        assert isinstance(self.failedLoadOperatingSystem, MainClass)
        assert isinstance(self.failedLoadOperatingSystem, Exception)

        assert self.failedLoadOperatingSystem.id == 1
        assert self.failedLoadOperatingSystem.storageName == "test storage"
        assert self.failedLoadOperatingSystem.storageAction == "saved"
        assert self.failedLoadOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedLoadOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedLoadOperatingSystem.targetComponentName == "test component"
        assert self.failedLoadOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedLoadOperatingSystem.targetSystemId == 7
        assert self.failedLoadOperatingSystem.targetId == 42
        assert self.failedLoadOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLoadOperatingSystem.targetClassName == "TestTarget"
        assert self.failedLoadOperatingSystem.targetClassId == 10
        assert self.failedLoadOperatingSystem.targetClassCode == 256
        assert self.failedLoadOperatingSystem.eventType == "failedLoadOperatingSystem"
        assert self.failedLoadOperatingSystem.event == "failed load operating system"
        assert self.failedLoadOperatingSystem.classType == "FailedLoadOperatingSystem"
        assert self.failedLoadOperatingSystem.className == "FailedLoadOperatingSystem"
        assert self.failedLoadOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedLoadOperatingSystem = FailedLoadOperatingSystem()
        assert defaultFailedLoadOperatingSystem.id == 0
        assert defaultFailedLoadOperatingSystem.readOnly == True
        assert defaultFailedLoadOperatingSystem.storageName == ""
        assert defaultFailedLoadOperatingSystem.storageAction == "load"
        assert defaultFailedLoadOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedLoadOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedLoadOperatingSystem.targetComponentName == ""
        assert defaultFailedLoadOperatingSystem.targetComponentType == ""
        assert defaultFailedLoadOperatingSystem.targetSystemId == 0
        assert defaultFailedLoadOperatingSystem.targetId == 0
        assert defaultFailedLoadOperatingSystem.targetClassUuid == ""
        assert defaultFailedLoadOperatingSystem.targetClassName == ""
        assert defaultFailedLoadOperatingSystem.targetClassId == 0
        assert defaultFailedLoadOperatingSystem.targetClassCode == 0
        assert defaultFailedLoadOperatingSystem.eventType == "operatingSystemStorageError"
        assert defaultFailedLoadOperatingSystem.event == "failed load operating system"
        assert defaultFailedLoadOperatingSystem.eventCode == 500
        assert defaultFailedLoadOperatingSystem.eventLevel == 2
        assert defaultFailedLoadOperatingSystem.classType == "FailedLoadOperatingSystem"
        assert defaultFailedLoadOperatingSystem.className == "FailedLoadOperatingSystem"
        assert defaultFailedLoadOperatingSystem.isConform == True

        with self.assertRaises(FailedLoadOperatingSystem):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(OperatingSystemStorageError):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(FailedLoadSystemComponent):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(ClassStorageError):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedLoadOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedLoadOperatingSystem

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
                FailedLoadOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLoadOperatingSystem.to_dict()
        createdFailedLoadOperatingSystem = FailedLoadOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedLoadOperatingSystem, FailedLoadOperatingSystem)
        assert createdFailedLoadOperatingSystem == self.failedLoadOperatingSystem
        assert createdFailedLoadOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLoadOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLoadOperatingSystem = FailedLoadOperatingSystem.__init_from_json__(self.failedLoadOperatingSystem.to_json())
        assert isinstance(createdFailedLoadOperatingSystem, FailedLoadOperatingSystem)
        assert createdFailedLoadOperatingSystem == self.failedLoadOperatingSystem

        with self.assertRaises(TypeError):
            FailedLoadOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLoadOperatingSystem = FailedLoadOperatingSystem.__init_from_bytes__(self.failedLoadOperatingSystem.to_bytes())
        assert isinstance(createdFailedLoadOperatingSystem, FailedLoadOperatingSystem)
        assert createdFailedLoadOperatingSystem == self.failedLoadOperatingSystem

        with self.assertRaises(TypeError):
            FailedLoadOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLoadOperatingSystem, attributeName, newValue)
            assert getattr(self.failedLoadOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadOperatingSystem, attributeName, badValue)
            assert getattr(self.failedLoadOperatingSystem, attributeName) == newValue

            self.failedLoadOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLoadOperatingSystem, attributeName, newValue)
            self.failedLoadOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLoadOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedLoadOperatingSystem, attributeName)
            setattr(self.failedLoadOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedLoadOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedLoadOperatingSystem.check_attributes_conformity() == False
            assert self.failedLoadOperatingSystem.isConform == False
            assert str(self.failedLoadOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedLoadOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedLoadOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedLoadOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLoadOperatingSystem.set_target_from_instance(source) == True
        assert self.failedLoadOperatingSystem.targetId == 55
        assert self.failedLoadOperatingSystem.targetClassUuid == source.uuid
        assert self.failedLoadOperatingSystem.targetClassName == source.className
        assert self.failedLoadOperatingSystem.targetClassId == 12
        assert self.failedLoadOperatingSystem.targetClassCode == 0x120
        assert self.failedLoadOperatingSystem.targetComponentName == source.componentName
        assert self.failedLoadOperatingSystem.targetComponentType == source.componentType
        assert self.failedLoadOperatingSystem.targetSystemId == source.systemId
        assert self.failedLoadOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedLoadOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedLoadOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedLoadOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedLoadOperatingSystem.set_target_from_instance(source) == False

        self.failedLoadOperatingSystem.lock()
        assert self.failedLoadOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLoadOperatingSystem.set_target_from_component(source) == True
        assert self.failedLoadOperatingSystem.targetId == 55
        assert self.failedLoadOperatingSystem.targetClassUuid == source.uuid
        assert self.failedLoadOperatingSystem.targetClassName == source.className
        assert self.failedLoadOperatingSystem.targetClassId == 12
        assert self.failedLoadOperatingSystem.targetClassCode == 0x120
        assert self.failedLoadOperatingSystem.targetComponentName == source.componentName
        assert self.failedLoadOperatingSystem.targetComponentType == source.componentType
        assert self.failedLoadOperatingSystem.targetSystemId == source.systemId
        assert self.failedLoadOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedLoadOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedLoadOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedLoadOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedLoadOperatingSystem.set_target_from_component(source) == False

        self.failedLoadOperatingSystem.lock()
        assert self.failedLoadOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLoadOperatingSystem.update({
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
        assert self.failedLoadOperatingSystem.storageName == "new storage"
        assert self.failedLoadOperatingSystem.storageAction == "loaded"
        assert self.failedLoadOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedLoadOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedLoadOperatingSystem.targetComponentName == "new component"
        assert self.failedLoadOperatingSystem.targetComponentType == "soundCard"
        assert self.failedLoadOperatingSystem.targetSystemId == 8
        assert self.failedLoadOperatingSystem.targetId == 43
        assert self.failedLoadOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedLoadOperatingSystem.targetClassName == "NewTarget"
        assert self.failedLoadOperatingSystem.targetClassId == 11
        assert self.failedLoadOperatingSystem.targetClassCode == 257
        assert self.failedLoadOperatingSystem.description == "updated"

        assert self.failedLoadOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedLoadOperatingSystem.update("not_a_dict") == False
        assert self.failedLoadOperatingSystem.update({"readOnly": True}) == True
        assert self.failedLoadOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLoadOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedLoadOperatingSystem.checksum
        assert "checksum" not in self.failedLoadOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLoadOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedLoadOperatingSystem.to_dict()) == True
        assert target == self.failedLoadOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLoadOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLoadOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLoadOperatingSystem)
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
        assert self.failedLoadOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLoadOperatingSystem.uuid == "restored-uuid"
        assert self.failedLoadOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLoadOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLoadOperatingSystem.checksum
        assert self.failedLoadOperatingSystem.restore_identity({}) == False
        assert self.failedLoadOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLoadOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLoadOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLoadOperatingSystem.clone()
            assert clone.uuid != self.failedLoadOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLoadOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLoadOperatingSystem = self.build_failedLoadOperatingSystem(readOnly=True)
        assert lockedFailedLoadOperatingSystem.unlock() == True
        assert lockedFailedLoadOperatingSystem.instanceVersion == 2
        assert lockedFailedLoadOperatingSystem.unlock() == False
        assert lockedFailedLoadOperatingSystem.instanceVersion == 2
