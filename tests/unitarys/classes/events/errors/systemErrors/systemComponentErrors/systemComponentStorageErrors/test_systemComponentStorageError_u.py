"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.systemComponentStorageError import *

class Test_systemComponentStorageError_u(unittest.TestCase):
    """
        testing class of the SystemComponentStorageError

            attribute:
                systemComponentStorageError: class to test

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

    def build_systemComponentStorageError(self, readOnly: bool = False):
        return SystemComponentStorageError(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentStorageError",
            event="system component storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentStorageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentStorageError",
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
            self.systemComponentStorageError = self.build_systemComponentStorageError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentStorageError, SystemComponentStorageError)
        assert isinstance(self.systemComponentStorageError, SystemComponentError)
        assert isinstance(self.systemComponentStorageError, SystemComponentEvent)
        assert isinstance(self.systemComponentStorageError, ClassStorageError)
        assert isinstance(self.systemComponentStorageError, ClassStorageEvent)
        assert isinstance(self.systemComponentStorageError, ClassError)
        assert isinstance(self.systemComponentStorageError, ClassEvent)
        assert isinstance(self.systemComponentStorageError, Error)
        assert isinstance(self.systemComponentStorageError, Event)
        assert isinstance(self.systemComponentStorageError, MainClass)
        assert isinstance(self.systemComponentStorageError, Exception)

        assert self.systemComponentStorageError.id == 1
        assert self.systemComponentStorageError.storageName == "test storage"
        assert self.systemComponentStorageError.storageAction == "saved"
        assert self.systemComponentStorageError.targetComponentName == "test component"
        assert self.systemComponentStorageError.targetComponentType == "graphicCard"
        assert self.systemComponentStorageError.targetSystemId == 7
        assert self.systemComponentStorageError.targetId == 42
        assert self.systemComponentStorageError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentStorageError.targetClassName == "TestTarget"
        assert self.systemComponentStorageError.targetClassId == 10
        assert self.systemComponentStorageError.targetClassCode == 256
        assert self.systemComponentStorageError.eventType == "systemComponentStorageError"
        assert self.systemComponentStorageError.event == "system component storage error"
        assert self.systemComponentStorageError.classType == "SystemComponentStorageError"
        assert self.systemComponentStorageError.className == "SystemComponentStorageError"
        assert self.systemComponentStorageError.isConform == True

    def test_creation(self):
        defaultSystemComponentStorageError = SystemComponentStorageError()
        assert defaultSystemComponentStorageError.id == 0
        assert defaultSystemComponentStorageError.readOnly == True
        assert defaultSystemComponentStorageError.storageName == ""
        assert defaultSystemComponentStorageError.storageAction == ""
        assert defaultSystemComponentStorageError.targetComponentName == ""
        assert defaultSystemComponentStorageError.targetComponentType == ""
        assert defaultSystemComponentStorageError.targetSystemId == 0
        assert defaultSystemComponentStorageError.targetId == 0
        assert defaultSystemComponentStorageError.targetClassUuid == ""
        assert defaultSystemComponentStorageError.targetClassName == ""
        assert defaultSystemComponentStorageError.targetClassId == 0
        assert defaultSystemComponentStorageError.targetClassCode == 0
        assert defaultSystemComponentStorageError.eventType == "systemComponentStorageError"
        assert defaultSystemComponentStorageError.event == "system component storage error"
        assert defaultSystemComponentStorageError.eventCode == 500
        assert defaultSystemComponentStorageError.eventLevel == 2
        assert defaultSystemComponentStorageError.classType == "SystemComponentStorageError"
        assert defaultSystemComponentStorageError.className == "SystemComponentStorageError"
        assert defaultSystemComponentStorageError.isConform == True

        with self.assertRaises(SystemComponentStorageError):
            raise defaultSystemComponentStorageError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentStorageError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentStorageError
        with self.assertRaises(ClassStorageError):
            raise defaultSystemComponentStorageError
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemComponentStorageError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentStorageError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentStorageError
        with self.assertRaises(Error):
            raise defaultSystemComponentStorageError
        with self.assertRaises(Event):
            raise defaultSystemComponentStorageError

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                SystemComponentStorageError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentStorageError.to_dict()
        createdSystemComponentStorageError = SystemComponentStorageError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentStorageError, SystemComponentStorageError)
        assert createdSystemComponentStorageError == self.systemComponentStorageError
        assert createdSystemComponentStorageError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentStorageError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentStorageError = SystemComponentStorageError.__init_from_json__(self.systemComponentStorageError.to_json())
        assert isinstance(createdSystemComponentStorageError, SystemComponentStorageError)
        assert createdSystemComponentStorageError == self.systemComponentStorageError

        with self.assertRaises(TypeError):
            SystemComponentStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentStorageError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentStorageError = SystemComponentStorageError.__init_from_bytes__(self.systemComponentStorageError.to_bytes())
        assert isinstance(createdSystemComponentStorageError, SystemComponentStorageError)
        assert createdSystemComponentStorageError == self.systemComponentStorageError

        with self.assertRaises(TypeError):
            SystemComponentStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentStorageError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentStorageError, attributeName, newValue)
            assert getattr(self.systemComponentStorageError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentStorageError, attributeName, badValue)
            assert getattr(self.systemComponentStorageError, attributeName) == newValue

            self.systemComponentStorageError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentStorageError, attributeName, newValue)
            self.systemComponentStorageError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentStorageError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentStorageError, attributeName)
            setattr(self.systemComponentStorageError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentStorageError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentStorageError.check_attributes_conformity() == False
            assert self.systemComponentStorageError.isConform == False
            assert str(self.systemComponentStorageError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentStorageError, f"_{attributeName}", value)
            assert getattr(self.systemComponentStorageError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentStorageError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentStorageError.set_target_from_instance(source) == True
        assert self.systemComponentStorageError.targetId == 55
        assert self.systemComponentStorageError.targetClassUuid == source.uuid
        assert self.systemComponentStorageError.targetClassName == source.className
        assert self.systemComponentStorageError.targetClassId == 12
        assert self.systemComponentStorageError.targetClassCode == 0x120
        assert self.systemComponentStorageError.targetComponentName == source.componentName
        assert self.systemComponentStorageError.targetComponentType == source.componentType
        assert self.systemComponentStorageError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentStorageError.set_target_from_instance(badSource) == False
        assert self.systemComponentStorageError.targetId == 55

        source._componentName = 123
        assert self.systemComponentStorageError.set_target_from_instance(source) == False

        self.systemComponentStorageError.lock()
        assert self.systemComponentStorageError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentStorageError.set_target_from_component(source) == True
        assert self.systemComponentStorageError.targetId == 55
        assert self.systemComponentStorageError.targetClassUuid == source.uuid
        assert self.systemComponentStorageError.targetClassName == source.className
        assert self.systemComponentStorageError.targetClassId == 12
        assert self.systemComponentStorageError.targetClassCode == 0x120
        assert self.systemComponentStorageError.targetComponentName == source.componentName
        assert self.systemComponentStorageError.targetComponentType == source.componentType
        assert self.systemComponentStorageError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentStorageError.set_target_from_component(badSource) == False
        assert self.systemComponentStorageError.targetId == 55

        source._componentName = 123
        assert self.systemComponentStorageError.set_target_from_component(source) == False

        self.systemComponentStorageError.lock()
        assert self.systemComponentStorageError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentStorageError.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.systemComponentStorageError.storageName == "new storage"
        assert self.systemComponentStorageError.storageAction == "loaded"
        assert self.systemComponentStorageError.targetComponentName == "new component"
        assert self.systemComponentStorageError.targetComponentType == "soundCard"
        assert self.systemComponentStorageError.targetSystemId == 8
        assert self.systemComponentStorageError.targetId == 43
        assert self.systemComponentStorageError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentStorageError.targetClassName == "NewTarget"
        assert self.systemComponentStorageError.targetClassId == 11
        assert self.systemComponentStorageError.targetClassCode == 257
        assert self.systemComponentStorageError.description == "updated"

        assert self.systemComponentStorageError.update({"unknownKey": 1}) == False
        assert self.systemComponentStorageError.update("not_a_dict") == False
        assert self.systemComponentStorageError.update({"readOnly": True}) == True
        assert self.systemComponentStorageError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentStorageError.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentStorageError.checksum
        assert "checksum" not in self.systemComponentStorageError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentStorageError(readOnly=False)
        assert target.from_dict(self.systemComponentStorageError.to_dict()) == True
        assert target == self.systemComponentStorageError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentStorageError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentStorageError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentStorageError)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.systemComponentStorageError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentStorageError.uuid == "restored-uuid"
        assert self.systemComponentStorageError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentStorageError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentStorageError.checksum
        assert self.systemComponentStorageError.restore_identity({}) == False
        assert self.systemComponentStorageError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentStorageError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentStorageError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentStorageError.clone()
            assert clone.uuid != self.systemComponentStorageError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentStorageError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentStorageError = self.build_systemComponentStorageError(readOnly=True)
        assert lockedSystemComponentStorageError.unlock() == True
        assert lockedSystemComponentStorageError.instanceVersion == 2
        assert lockedSystemComponentStorageError.unlock() == False
        assert lockedSystemComponentStorageError.instanceVersion == 2
