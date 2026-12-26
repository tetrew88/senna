"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedSaveSystemComponent import *

class Test_failedSaveSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedSaveSystemComponent

            attribute:
                failedSaveSystemComponent: class to test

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

    def build_failedSaveSystemComponent(self, readOnly: bool = False):
        return FailedSaveSystemComponent(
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
            eventType="failedSaveSystemComponent",
            event="failed save system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveSystemComponent",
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
            self.failedSaveSystemComponent = self.build_failedSaveSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSaveSystemComponent, FailedSaveSystemComponent)
        assert isinstance(self.failedSaveSystemComponent, SystemComponentStorageError)
        assert isinstance(self.failedSaveSystemComponent, SystemComponentError)
        assert isinstance(self.failedSaveSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedSaveSystemComponent, ClassStorageError)
        assert isinstance(self.failedSaveSystemComponent, ClassStorageEvent)
        assert isinstance(self.failedSaveSystemComponent, ClassError)
        assert isinstance(self.failedSaveSystemComponent, ClassEvent)
        assert isinstance(self.failedSaveSystemComponent, Error)
        assert isinstance(self.failedSaveSystemComponent, Event)
        assert isinstance(self.failedSaveSystemComponent, MainClass)
        assert isinstance(self.failedSaveSystemComponent, Exception)

        assert self.failedSaveSystemComponent.id == 1
        assert self.failedSaveSystemComponent.storageName == "test storage"
        assert self.failedSaveSystemComponent.storageAction == "saved"
        assert self.failedSaveSystemComponent.targetComponentName == "test component"
        assert self.failedSaveSystemComponent.targetComponentType == "graphicCard"
        assert self.failedSaveSystemComponent.targetSystemId == 7
        assert self.failedSaveSystemComponent.targetId == 42
        assert self.failedSaveSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSaveSystemComponent.targetClassName == "TestTarget"
        assert self.failedSaveSystemComponent.targetClassId == 10
        assert self.failedSaveSystemComponent.targetClassCode == 256
        assert self.failedSaveSystemComponent.eventType == "failedSaveSystemComponent"
        assert self.failedSaveSystemComponent.event == "failed save system component"
        assert self.failedSaveSystemComponent.classType == "FailedSaveSystemComponent"
        assert self.failedSaveSystemComponent.className == "FailedSaveSystemComponent"
        assert self.failedSaveSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedSaveSystemComponent = FailedSaveSystemComponent()
        assert defaultFailedSaveSystemComponent.id == 0
        assert defaultFailedSaveSystemComponent.readOnly == True
        assert defaultFailedSaveSystemComponent.storageName == ""
        assert defaultFailedSaveSystemComponent.storageAction == "save"
        assert defaultFailedSaveSystemComponent.targetComponentName == ""
        assert defaultFailedSaveSystemComponent.targetComponentType == ""
        assert defaultFailedSaveSystemComponent.targetSystemId == 0
        assert defaultFailedSaveSystemComponent.targetId == 0
        assert defaultFailedSaveSystemComponent.targetClassUuid == ""
        assert defaultFailedSaveSystemComponent.targetClassName == ""
        assert defaultFailedSaveSystemComponent.targetClassId == 0
        assert defaultFailedSaveSystemComponent.targetClassCode == 0
        assert defaultFailedSaveSystemComponent.eventType == "systemComponentStorageError"
        assert defaultFailedSaveSystemComponent.event == "failed save system component"
        assert defaultFailedSaveSystemComponent.eventCode == 500
        assert defaultFailedSaveSystemComponent.eventLevel == 2
        assert defaultFailedSaveSystemComponent.classType == "FailedSaveSystemComponent"
        assert defaultFailedSaveSystemComponent.className == "FailedSaveSystemComponent"
        assert defaultFailedSaveSystemComponent.isConform == True

        with self.assertRaises(FailedSaveSystemComponent):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(ClassStorageError):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedSaveSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedSaveSystemComponent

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
                FailedSaveSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSaveSystemComponent.to_dict()
        createdFailedSaveSystemComponent = FailedSaveSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedSaveSystemComponent, FailedSaveSystemComponent)
        assert createdFailedSaveSystemComponent == self.failedSaveSystemComponent
        assert createdFailedSaveSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSaveSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSaveSystemComponent = FailedSaveSystemComponent.__init_from_json__(self.failedSaveSystemComponent.to_json())
        assert isinstance(createdFailedSaveSystemComponent, FailedSaveSystemComponent)
        assert createdFailedSaveSystemComponent == self.failedSaveSystemComponent

        with self.assertRaises(TypeError):
            FailedSaveSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSaveSystemComponent = FailedSaveSystemComponent.__init_from_bytes__(self.failedSaveSystemComponent.to_bytes())
        assert isinstance(createdFailedSaveSystemComponent, FailedSaveSystemComponent)
        assert createdFailedSaveSystemComponent == self.failedSaveSystemComponent

        with self.assertRaises(TypeError):
            FailedSaveSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSaveSystemComponent, attributeName, newValue)
            assert getattr(self.failedSaveSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveSystemComponent, attributeName, badValue)
            assert getattr(self.failedSaveSystemComponent, attributeName) == newValue

            self.failedSaveSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSaveSystemComponent, attributeName, newValue)
            self.failedSaveSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSaveSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedSaveSystemComponent, attributeName)
            setattr(self.failedSaveSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedSaveSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedSaveSystemComponent.check_attributes_conformity() == False
            assert self.failedSaveSystemComponent.isConform == False
            assert str(self.failedSaveSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedSaveSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedSaveSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedSaveSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSaveSystemComponent.set_target_from_instance(source) == True
        assert self.failedSaveSystemComponent.targetId == 55
        assert self.failedSaveSystemComponent.targetClassUuid == source.uuid
        assert self.failedSaveSystemComponent.targetClassName == source.className
        assert self.failedSaveSystemComponent.targetClassId == 12
        assert self.failedSaveSystemComponent.targetClassCode == 0x120
        assert self.failedSaveSystemComponent.targetComponentName == source.componentName
        assert self.failedSaveSystemComponent.targetComponentType == source.componentType
        assert self.failedSaveSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedSaveSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedSaveSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedSaveSystemComponent.set_target_from_instance(source) == False

        self.failedSaveSystemComponent.lock()
        assert self.failedSaveSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSaveSystemComponent.set_target_from_component(source) == True
        assert self.failedSaveSystemComponent.targetId == 55
        assert self.failedSaveSystemComponent.targetClassUuid == source.uuid
        assert self.failedSaveSystemComponent.targetClassName == source.className
        assert self.failedSaveSystemComponent.targetClassId == 12
        assert self.failedSaveSystemComponent.targetClassCode == 0x120
        assert self.failedSaveSystemComponent.targetComponentName == source.componentName
        assert self.failedSaveSystemComponent.targetComponentType == source.componentType
        assert self.failedSaveSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedSaveSystemComponent.set_target_from_component(badSource) == False
        assert self.failedSaveSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedSaveSystemComponent.set_target_from_component(source) == False

        self.failedSaveSystemComponent.lock()
        assert self.failedSaveSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSaveSystemComponent.update({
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
        assert self.failedSaveSystemComponent.storageName == "new storage"
        assert self.failedSaveSystemComponent.storageAction == "loaded"
        assert self.failedSaveSystemComponent.targetComponentName == "new component"
        assert self.failedSaveSystemComponent.targetComponentType == "soundCard"
        assert self.failedSaveSystemComponent.targetSystemId == 8
        assert self.failedSaveSystemComponent.targetId == 43
        assert self.failedSaveSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedSaveSystemComponent.targetClassName == "NewTarget"
        assert self.failedSaveSystemComponent.targetClassId == 11
        assert self.failedSaveSystemComponent.targetClassCode == 257
        assert self.failedSaveSystemComponent.description == "updated"

        assert self.failedSaveSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedSaveSystemComponent.update("not_a_dict") == False
        assert self.failedSaveSystemComponent.update({"readOnly": True}) == True
        assert self.failedSaveSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSaveSystemComponent.to_dict()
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
        assert data["checksum"] == self.failedSaveSystemComponent.checksum
        assert "checksum" not in self.failedSaveSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSaveSystemComponent(readOnly=False)
        assert target.from_dict(self.failedSaveSystemComponent.to_dict()) == True
        assert target == self.failedSaveSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSaveSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSaveSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSaveSystemComponent)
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
        assert self.failedSaveSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSaveSystemComponent.uuid == "restored-uuid"
        assert self.failedSaveSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSaveSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSaveSystemComponent.checksum
        assert self.failedSaveSystemComponent.restore_identity({}) == False
        assert self.failedSaveSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSaveSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSaveSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSaveSystemComponent.clone()
            assert clone.uuid != self.failedSaveSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSaveSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSaveSystemComponent = self.build_failedSaveSystemComponent(readOnly=True)
        assert lockedFailedSaveSystemComponent.unlock() == True
        assert lockedFailedSaveSystemComponent.instanceVersion == 2
        assert lockedFailedSaveSystemComponent.unlock() == False
        assert lockedFailedSaveSystemComponent.instanceVersion == 2
