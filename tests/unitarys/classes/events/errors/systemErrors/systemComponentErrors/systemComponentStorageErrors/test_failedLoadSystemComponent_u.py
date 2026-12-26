"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedLoadSystemComponent import *

class Test_failedLoadSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedLoadSystemComponent

            attribute:
                failedLoadSystemComponent: class to test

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

    def build_failedLoadSystemComponent(self, readOnly: bool = False):
        return FailedLoadSystemComponent(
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
            eventType="failedLoadSystemComponent",
            event="failed load system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadSystemComponent",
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
            self.failedLoadSystemComponent = self.build_failedLoadSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLoadSystemComponent, FailedLoadSystemComponent)
        assert isinstance(self.failedLoadSystemComponent, SystemComponentStorageError)
        assert isinstance(self.failedLoadSystemComponent, SystemComponentError)
        assert isinstance(self.failedLoadSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedLoadSystemComponent, ClassStorageError)
        assert isinstance(self.failedLoadSystemComponent, ClassStorageEvent)
        assert isinstance(self.failedLoadSystemComponent, ClassError)
        assert isinstance(self.failedLoadSystemComponent, ClassEvent)
        assert isinstance(self.failedLoadSystemComponent, Error)
        assert isinstance(self.failedLoadSystemComponent, Event)
        assert isinstance(self.failedLoadSystemComponent, MainClass)
        assert isinstance(self.failedLoadSystemComponent, Exception)

        assert self.failedLoadSystemComponent.id == 1
        assert self.failedLoadSystemComponent.storageName == "test storage"
        assert self.failedLoadSystemComponent.storageAction == "saved"
        assert self.failedLoadSystemComponent.targetComponentName == "test component"
        assert self.failedLoadSystemComponent.targetComponentType == "graphicCard"
        assert self.failedLoadSystemComponent.targetSystemId == 7
        assert self.failedLoadSystemComponent.targetId == 42
        assert self.failedLoadSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLoadSystemComponent.targetClassName == "TestTarget"
        assert self.failedLoadSystemComponent.targetClassId == 10
        assert self.failedLoadSystemComponent.targetClassCode == 256
        assert self.failedLoadSystemComponent.eventType == "failedLoadSystemComponent"
        assert self.failedLoadSystemComponent.event == "failed load system component"
        assert self.failedLoadSystemComponent.classType == "FailedLoadSystemComponent"
        assert self.failedLoadSystemComponent.className == "FailedLoadSystemComponent"
        assert self.failedLoadSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedLoadSystemComponent = FailedLoadSystemComponent()
        assert defaultFailedLoadSystemComponent.id == 0
        assert defaultFailedLoadSystemComponent.readOnly == True
        assert defaultFailedLoadSystemComponent.storageName == ""
        assert defaultFailedLoadSystemComponent.storageAction == "load"
        assert defaultFailedLoadSystemComponent.targetComponentName == ""
        assert defaultFailedLoadSystemComponent.targetComponentType == ""
        assert defaultFailedLoadSystemComponent.targetSystemId == 0
        assert defaultFailedLoadSystemComponent.targetId == 0
        assert defaultFailedLoadSystemComponent.targetClassUuid == ""
        assert defaultFailedLoadSystemComponent.targetClassName == ""
        assert defaultFailedLoadSystemComponent.targetClassId == 0
        assert defaultFailedLoadSystemComponent.targetClassCode == 0
        assert defaultFailedLoadSystemComponent.eventType == "systemComponentStorageError"
        assert defaultFailedLoadSystemComponent.event == "failed load system component"
        assert defaultFailedLoadSystemComponent.eventCode == 500
        assert defaultFailedLoadSystemComponent.eventLevel == 2
        assert defaultFailedLoadSystemComponent.classType == "FailedLoadSystemComponent"
        assert defaultFailedLoadSystemComponent.className == "FailedLoadSystemComponent"
        assert defaultFailedLoadSystemComponent.isConform == True

        with self.assertRaises(FailedLoadSystemComponent):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(ClassStorageError):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedLoadSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedLoadSystemComponent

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
                FailedLoadSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLoadSystemComponent.to_dict()
        createdFailedLoadSystemComponent = FailedLoadSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedLoadSystemComponent, FailedLoadSystemComponent)
        assert createdFailedLoadSystemComponent == self.failedLoadSystemComponent
        assert createdFailedLoadSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLoadSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLoadSystemComponent = FailedLoadSystemComponent.__init_from_json__(self.failedLoadSystemComponent.to_json())
        assert isinstance(createdFailedLoadSystemComponent, FailedLoadSystemComponent)
        assert createdFailedLoadSystemComponent == self.failedLoadSystemComponent

        with self.assertRaises(TypeError):
            FailedLoadSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLoadSystemComponent = FailedLoadSystemComponent.__init_from_bytes__(self.failedLoadSystemComponent.to_bytes())
        assert isinstance(createdFailedLoadSystemComponent, FailedLoadSystemComponent)
        assert createdFailedLoadSystemComponent == self.failedLoadSystemComponent

        with self.assertRaises(TypeError):
            FailedLoadSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLoadSystemComponent, attributeName, newValue)
            assert getattr(self.failedLoadSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadSystemComponent, attributeName, badValue)
            assert getattr(self.failedLoadSystemComponent, attributeName) == newValue

            self.failedLoadSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLoadSystemComponent, attributeName, newValue)
            self.failedLoadSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLoadSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedLoadSystemComponent, attributeName)
            setattr(self.failedLoadSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedLoadSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedLoadSystemComponent.check_attributes_conformity() == False
            assert self.failedLoadSystemComponent.isConform == False
            assert str(self.failedLoadSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedLoadSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedLoadSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedLoadSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLoadSystemComponent.set_target_from_instance(source) == True
        assert self.failedLoadSystemComponent.targetId == 55
        assert self.failedLoadSystemComponent.targetClassUuid == source.uuid
        assert self.failedLoadSystemComponent.targetClassName == source.className
        assert self.failedLoadSystemComponent.targetClassId == 12
        assert self.failedLoadSystemComponent.targetClassCode == 0x120
        assert self.failedLoadSystemComponent.targetComponentName == source.componentName
        assert self.failedLoadSystemComponent.targetComponentType == source.componentType
        assert self.failedLoadSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedLoadSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedLoadSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedLoadSystemComponent.set_target_from_instance(source) == False

        self.failedLoadSystemComponent.lock()
        assert self.failedLoadSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLoadSystemComponent.set_target_from_component(source) == True
        assert self.failedLoadSystemComponent.targetId == 55
        assert self.failedLoadSystemComponent.targetClassUuid == source.uuid
        assert self.failedLoadSystemComponent.targetClassName == source.className
        assert self.failedLoadSystemComponent.targetClassId == 12
        assert self.failedLoadSystemComponent.targetClassCode == 0x120
        assert self.failedLoadSystemComponent.targetComponentName == source.componentName
        assert self.failedLoadSystemComponent.targetComponentType == source.componentType
        assert self.failedLoadSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedLoadSystemComponent.set_target_from_component(badSource) == False
        assert self.failedLoadSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedLoadSystemComponent.set_target_from_component(source) == False

        self.failedLoadSystemComponent.lock()
        assert self.failedLoadSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLoadSystemComponent.update({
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
        assert self.failedLoadSystemComponent.storageName == "new storage"
        assert self.failedLoadSystemComponent.storageAction == "loaded"
        assert self.failedLoadSystemComponent.targetComponentName == "new component"
        assert self.failedLoadSystemComponent.targetComponentType == "soundCard"
        assert self.failedLoadSystemComponent.targetSystemId == 8
        assert self.failedLoadSystemComponent.targetId == 43
        assert self.failedLoadSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedLoadSystemComponent.targetClassName == "NewTarget"
        assert self.failedLoadSystemComponent.targetClassId == 11
        assert self.failedLoadSystemComponent.targetClassCode == 257
        assert self.failedLoadSystemComponent.description == "updated"

        assert self.failedLoadSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedLoadSystemComponent.update("not_a_dict") == False
        assert self.failedLoadSystemComponent.update({"readOnly": True}) == True
        assert self.failedLoadSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLoadSystemComponent.to_dict()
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
        assert data["checksum"] == self.failedLoadSystemComponent.checksum
        assert "checksum" not in self.failedLoadSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLoadSystemComponent(readOnly=False)
        assert target.from_dict(self.failedLoadSystemComponent.to_dict()) == True
        assert target == self.failedLoadSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLoadSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLoadSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLoadSystemComponent)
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
        assert self.failedLoadSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLoadSystemComponent.uuid == "restored-uuid"
        assert self.failedLoadSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLoadSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLoadSystemComponent.checksum
        assert self.failedLoadSystemComponent.restore_identity({}) == False
        assert self.failedLoadSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLoadSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLoadSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLoadSystemComponent.clone()
            assert clone.uuid != self.failedLoadSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLoadSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLoadSystemComponent = self.build_failedLoadSystemComponent(readOnly=True)
        assert lockedFailedLoadSystemComponent.unlock() == True
        assert lockedFailedLoadSystemComponent.instanceVersion == 2
        assert lockedFailedLoadSystemComponent.unlock() == False
        assert lockedFailedLoadSystemComponent.instanceVersion == 2
