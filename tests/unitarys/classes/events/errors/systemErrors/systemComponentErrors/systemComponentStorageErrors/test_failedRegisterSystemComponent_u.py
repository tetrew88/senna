"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedRegisterSystemComponent import *

class Test_failedRegisterSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedRegisterSystemComponent

            attribute:
                failedRegisterSystemComponent: class to test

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

    def build_failedRegisterSystemComponent(self, readOnly: bool = False):
        return FailedRegisterSystemComponent(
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
            eventType="failedRegisterSystemComponent",
            event="failed register system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterSystemComponent",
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
            self.failedRegisterSystemComponent = self.build_failedRegisterSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRegisterSystemComponent, FailedRegisterSystemComponent)
        assert isinstance(self.failedRegisterSystemComponent, SystemComponentStorageError)
        assert isinstance(self.failedRegisterSystemComponent, SystemComponentError)
        assert isinstance(self.failedRegisterSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedRegisterSystemComponent, ClassStorageError)
        assert isinstance(self.failedRegisterSystemComponent, ClassStorageEvent)
        assert isinstance(self.failedRegisterSystemComponent, ClassError)
        assert isinstance(self.failedRegisterSystemComponent, ClassEvent)
        assert isinstance(self.failedRegisterSystemComponent, Error)
        assert isinstance(self.failedRegisterSystemComponent, Event)
        assert isinstance(self.failedRegisterSystemComponent, MainClass)
        assert isinstance(self.failedRegisterSystemComponent, Exception)

        assert self.failedRegisterSystemComponent.id == 1
        assert self.failedRegisterSystemComponent.storageName == "test storage"
        assert self.failedRegisterSystemComponent.storageAction == "saved"
        assert self.failedRegisterSystemComponent.targetComponentName == "test component"
        assert self.failedRegisterSystemComponent.targetComponentType == "graphicCard"
        assert self.failedRegisterSystemComponent.targetSystemId == 7
        assert self.failedRegisterSystemComponent.targetId == 42
        assert self.failedRegisterSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRegisterSystemComponent.targetClassName == "TestTarget"
        assert self.failedRegisterSystemComponent.targetClassId == 10
        assert self.failedRegisterSystemComponent.targetClassCode == 256
        assert self.failedRegisterSystemComponent.eventType == "failedRegisterSystemComponent"
        assert self.failedRegisterSystemComponent.event == "failed register system component"
        assert self.failedRegisterSystemComponent.classType == "FailedRegisterSystemComponent"
        assert self.failedRegisterSystemComponent.className == "FailedRegisterSystemComponent"
        assert self.failedRegisterSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedRegisterSystemComponent = FailedRegisterSystemComponent()
        assert defaultFailedRegisterSystemComponent.id == 0
        assert defaultFailedRegisterSystemComponent.readOnly == True
        assert defaultFailedRegisterSystemComponent.storageName == ""
        assert defaultFailedRegisterSystemComponent.storageAction == "register"
        assert defaultFailedRegisterSystemComponent.targetComponentName == ""
        assert defaultFailedRegisterSystemComponent.targetComponentType == ""
        assert defaultFailedRegisterSystemComponent.targetSystemId == 0
        assert defaultFailedRegisterSystemComponent.targetId == 0
        assert defaultFailedRegisterSystemComponent.targetClassUuid == ""
        assert defaultFailedRegisterSystemComponent.targetClassName == ""
        assert defaultFailedRegisterSystemComponent.targetClassId == 0
        assert defaultFailedRegisterSystemComponent.targetClassCode == 0
        assert defaultFailedRegisterSystemComponent.eventType == "systemComponentStorageError"
        assert defaultFailedRegisterSystemComponent.event == "failed register system component"
        assert defaultFailedRegisterSystemComponent.eventCode == 500
        assert defaultFailedRegisterSystemComponent.eventLevel == 2
        assert defaultFailedRegisterSystemComponent.classType == "FailedRegisterSystemComponent"
        assert defaultFailedRegisterSystemComponent.className == "FailedRegisterSystemComponent"
        assert defaultFailedRegisterSystemComponent.isConform == True

        with self.assertRaises(FailedRegisterSystemComponent):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(ClassStorageError):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedRegisterSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedRegisterSystemComponent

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
                FailedRegisterSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRegisterSystemComponent.to_dict()
        createdFailedRegisterSystemComponent = FailedRegisterSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedRegisterSystemComponent, FailedRegisterSystemComponent)
        assert createdFailedRegisterSystemComponent == self.failedRegisterSystemComponent
        assert createdFailedRegisterSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRegisterSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRegisterSystemComponent = FailedRegisterSystemComponent.__init_from_json__(self.failedRegisterSystemComponent.to_json())
        assert isinstance(createdFailedRegisterSystemComponent, FailedRegisterSystemComponent)
        assert createdFailedRegisterSystemComponent == self.failedRegisterSystemComponent

        with self.assertRaises(TypeError):
            FailedRegisterSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRegisterSystemComponent = FailedRegisterSystemComponent.__init_from_bytes__(self.failedRegisterSystemComponent.to_bytes())
        assert isinstance(createdFailedRegisterSystemComponent, FailedRegisterSystemComponent)
        assert createdFailedRegisterSystemComponent == self.failedRegisterSystemComponent

        with self.assertRaises(TypeError):
            FailedRegisterSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRegisterSystemComponent, attributeName, newValue)
            assert getattr(self.failedRegisterSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterSystemComponent, attributeName, badValue)
            assert getattr(self.failedRegisterSystemComponent, attributeName) == newValue

            self.failedRegisterSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRegisterSystemComponent, attributeName, newValue)
            self.failedRegisterSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRegisterSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedRegisterSystemComponent, attributeName)
            setattr(self.failedRegisterSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedRegisterSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedRegisterSystemComponent.check_attributes_conformity() == False
            assert self.failedRegisterSystemComponent.isConform == False
            assert str(self.failedRegisterSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedRegisterSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedRegisterSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedRegisterSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRegisterSystemComponent.set_target_from_instance(source) == True
        assert self.failedRegisterSystemComponent.targetId == 55
        assert self.failedRegisterSystemComponent.targetClassUuid == source.uuid
        assert self.failedRegisterSystemComponent.targetClassName == source.className
        assert self.failedRegisterSystemComponent.targetClassId == 12
        assert self.failedRegisterSystemComponent.targetClassCode == 0x120
        assert self.failedRegisterSystemComponent.targetComponentName == source.componentName
        assert self.failedRegisterSystemComponent.targetComponentType == source.componentType
        assert self.failedRegisterSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedRegisterSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedRegisterSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedRegisterSystemComponent.set_target_from_instance(source) == False

        self.failedRegisterSystemComponent.lock()
        assert self.failedRegisterSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRegisterSystemComponent.set_target_from_component(source) == True
        assert self.failedRegisterSystemComponent.targetId == 55
        assert self.failedRegisterSystemComponent.targetClassUuid == source.uuid
        assert self.failedRegisterSystemComponent.targetClassName == source.className
        assert self.failedRegisterSystemComponent.targetClassId == 12
        assert self.failedRegisterSystemComponent.targetClassCode == 0x120
        assert self.failedRegisterSystemComponent.targetComponentName == source.componentName
        assert self.failedRegisterSystemComponent.targetComponentType == source.componentType
        assert self.failedRegisterSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedRegisterSystemComponent.set_target_from_component(badSource) == False
        assert self.failedRegisterSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedRegisterSystemComponent.set_target_from_component(source) == False

        self.failedRegisterSystemComponent.lock()
        assert self.failedRegisterSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRegisterSystemComponent.update({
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
        assert self.failedRegisterSystemComponent.storageName == "new storage"
        assert self.failedRegisterSystemComponent.storageAction == "loaded"
        assert self.failedRegisterSystemComponent.targetComponentName == "new component"
        assert self.failedRegisterSystemComponent.targetComponentType == "soundCard"
        assert self.failedRegisterSystemComponent.targetSystemId == 8
        assert self.failedRegisterSystemComponent.targetId == 43
        assert self.failedRegisterSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedRegisterSystemComponent.targetClassName == "NewTarget"
        assert self.failedRegisterSystemComponent.targetClassId == 11
        assert self.failedRegisterSystemComponent.targetClassCode == 257
        assert self.failedRegisterSystemComponent.description == "updated"

        assert self.failedRegisterSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedRegisterSystemComponent.update("not_a_dict") == False
        assert self.failedRegisterSystemComponent.update({"readOnly": True}) == True
        assert self.failedRegisterSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRegisterSystemComponent.to_dict()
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
        assert data["checksum"] == self.failedRegisterSystemComponent.checksum
        assert "checksum" not in self.failedRegisterSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRegisterSystemComponent(readOnly=False)
        assert target.from_dict(self.failedRegisterSystemComponent.to_dict()) == True
        assert target == self.failedRegisterSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRegisterSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRegisterSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRegisterSystemComponent)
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
        assert self.failedRegisterSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRegisterSystemComponent.uuid == "restored-uuid"
        assert self.failedRegisterSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRegisterSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRegisterSystemComponent.checksum
        assert self.failedRegisterSystemComponent.restore_identity({}) == False
        assert self.failedRegisterSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRegisterSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRegisterSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRegisterSystemComponent.clone()
            assert clone.uuid != self.failedRegisterSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRegisterSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRegisterSystemComponent = self.build_failedRegisterSystemComponent(readOnly=True)
        assert lockedFailedRegisterSystemComponent.unlock() == True
        assert lockedFailedRegisterSystemComponent.instanceVersion == 2
        assert lockedFailedRegisterSystemComponent.unlock() == False
        assert lockedFailedRegisterSystemComponent.instanceVersion == 2
