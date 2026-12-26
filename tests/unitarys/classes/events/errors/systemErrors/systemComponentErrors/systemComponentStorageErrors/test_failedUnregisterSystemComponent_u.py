"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedUnregisterSystemComponent import *

class Test_failedUnregisterSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterSystemComponent

            attribute:
                failedUnregisterSystemComponent: class to test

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

    def build_failedUnregisterSystemComponent(self, readOnly: bool = False):
        return FailedUnregisterSystemComponent(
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
            eventType="failedUnregisterSystemComponent",
            event="failed unregister system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterSystemComponent",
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
            self.failedUnregisterSystemComponent = self.build_failedUnregisterSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterSystemComponent, FailedUnregisterSystemComponent)
        assert isinstance(self.failedUnregisterSystemComponent, SystemComponentStorageError)
        assert isinstance(self.failedUnregisterSystemComponent, SystemComponentError)
        assert isinstance(self.failedUnregisterSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedUnregisterSystemComponent, ClassStorageError)
        assert isinstance(self.failedUnregisterSystemComponent, ClassStorageEvent)
        assert isinstance(self.failedUnregisterSystemComponent, ClassError)
        assert isinstance(self.failedUnregisterSystemComponent, ClassEvent)
        assert isinstance(self.failedUnregisterSystemComponent, Error)
        assert isinstance(self.failedUnregisterSystemComponent, Event)
        assert isinstance(self.failedUnregisterSystemComponent, MainClass)
        assert isinstance(self.failedUnregisterSystemComponent, Exception)

        assert self.failedUnregisterSystemComponent.id == 1
        assert self.failedUnregisterSystemComponent.storageName == "test storage"
        assert self.failedUnregisterSystemComponent.storageAction == "saved"
        assert self.failedUnregisterSystemComponent.targetComponentName == "test component"
        assert self.failedUnregisterSystemComponent.targetComponentType == "graphicCard"
        assert self.failedUnregisterSystemComponent.targetSystemId == 7
        assert self.failedUnregisterSystemComponent.targetId == 42
        assert self.failedUnregisterSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnregisterSystemComponent.targetClassName == "TestTarget"
        assert self.failedUnregisterSystemComponent.targetClassId == 10
        assert self.failedUnregisterSystemComponent.targetClassCode == 256
        assert self.failedUnregisterSystemComponent.eventType == "failedUnregisterSystemComponent"
        assert self.failedUnregisterSystemComponent.event == "failed unregister system component"
        assert self.failedUnregisterSystemComponent.classType == "FailedUnregisterSystemComponent"
        assert self.failedUnregisterSystemComponent.className == "FailedUnregisterSystemComponent"
        assert self.failedUnregisterSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedUnregisterSystemComponent = FailedUnregisterSystemComponent()
        assert defaultFailedUnregisterSystemComponent.id == 0
        assert defaultFailedUnregisterSystemComponent.readOnly == True
        assert defaultFailedUnregisterSystemComponent.storageName == ""
        assert defaultFailedUnregisterSystemComponent.storageAction == "unregister"
        assert defaultFailedUnregisterSystemComponent.targetComponentName == ""
        assert defaultFailedUnregisterSystemComponent.targetComponentType == ""
        assert defaultFailedUnregisterSystemComponent.targetSystemId == 0
        assert defaultFailedUnregisterSystemComponent.targetId == 0
        assert defaultFailedUnregisterSystemComponent.targetClassUuid == ""
        assert defaultFailedUnregisterSystemComponent.targetClassName == ""
        assert defaultFailedUnregisterSystemComponent.targetClassId == 0
        assert defaultFailedUnregisterSystemComponent.targetClassCode == 0
        assert defaultFailedUnregisterSystemComponent.eventType == "systemComponentStorageError"
        assert defaultFailedUnregisterSystemComponent.event == "failed unregister system component"
        assert defaultFailedUnregisterSystemComponent.eventCode == 500
        assert defaultFailedUnregisterSystemComponent.eventLevel == 2
        assert defaultFailedUnregisterSystemComponent.classType == "FailedUnregisterSystemComponent"
        assert defaultFailedUnregisterSystemComponent.className == "FailedUnregisterSystemComponent"
        assert defaultFailedUnregisterSystemComponent.isConform == True

        with self.assertRaises(FailedUnregisterSystemComponent):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(ClassStorageError):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedUnregisterSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedUnregisterSystemComponent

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
                FailedUnregisterSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterSystemComponent.to_dict()
        createdFailedUnregisterSystemComponent = FailedUnregisterSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnregisterSystemComponent, FailedUnregisterSystemComponent)
        assert createdFailedUnregisterSystemComponent == self.failedUnregisterSystemComponent
        assert createdFailedUnregisterSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnregisterSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnregisterSystemComponent = FailedUnregisterSystemComponent.__init_from_json__(self.failedUnregisterSystemComponent.to_json())
        assert isinstance(createdFailedUnregisterSystemComponent, FailedUnregisterSystemComponent)
        assert createdFailedUnregisterSystemComponent == self.failedUnregisterSystemComponent

        with self.assertRaises(TypeError):
            FailedUnregisterSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnregisterSystemComponent = FailedUnregisterSystemComponent.__init_from_bytes__(self.failedUnregisterSystemComponent.to_bytes())
        assert isinstance(createdFailedUnregisterSystemComponent, FailedUnregisterSystemComponent)
        assert createdFailedUnregisterSystemComponent == self.failedUnregisterSystemComponent

        with self.assertRaises(TypeError):
            FailedUnregisterSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnregisterSystemComponent, attributeName, newValue)
            assert getattr(self.failedUnregisterSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterSystemComponent, attributeName, badValue)
            assert getattr(self.failedUnregisterSystemComponent, attributeName) == newValue

            self.failedUnregisterSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnregisterSystemComponent, attributeName, newValue)
            self.failedUnregisterSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnregisterSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedUnregisterSystemComponent, attributeName)
            setattr(self.failedUnregisterSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedUnregisterSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedUnregisterSystemComponent.check_attributes_conformity() == False
            assert self.failedUnregisterSystemComponent.isConform == False
            assert str(self.failedUnregisterSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedUnregisterSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedUnregisterSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedUnregisterSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnregisterSystemComponent.set_target_from_instance(source) == True
        assert self.failedUnregisterSystemComponent.targetId == 55
        assert self.failedUnregisterSystemComponent.targetClassUuid == source.uuid
        assert self.failedUnregisterSystemComponent.targetClassName == source.className
        assert self.failedUnregisterSystemComponent.targetClassId == 12
        assert self.failedUnregisterSystemComponent.targetClassCode == 0x120
        assert self.failedUnregisterSystemComponent.targetComponentName == source.componentName
        assert self.failedUnregisterSystemComponent.targetComponentType == source.componentType
        assert self.failedUnregisterSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUnregisterSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedUnregisterSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterSystemComponent.set_target_from_instance(source) == False

        self.failedUnregisterSystemComponent.lock()
        assert self.failedUnregisterSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnregisterSystemComponent.set_target_from_component(source) == True
        assert self.failedUnregisterSystemComponent.targetId == 55
        assert self.failedUnregisterSystemComponent.targetClassUuid == source.uuid
        assert self.failedUnregisterSystemComponent.targetClassName == source.className
        assert self.failedUnregisterSystemComponent.targetClassId == 12
        assert self.failedUnregisterSystemComponent.targetClassCode == 0x120
        assert self.failedUnregisterSystemComponent.targetComponentName == source.componentName
        assert self.failedUnregisterSystemComponent.targetComponentType == source.componentType
        assert self.failedUnregisterSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUnregisterSystemComponent.set_target_from_component(badSource) == False
        assert self.failedUnregisterSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterSystemComponent.set_target_from_component(source) == False

        self.failedUnregisterSystemComponent.lock()
        assert self.failedUnregisterSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnregisterSystemComponent.update({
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
        assert self.failedUnregisterSystemComponent.storageName == "new storage"
        assert self.failedUnregisterSystemComponent.storageAction == "loaded"
        assert self.failedUnregisterSystemComponent.targetComponentName == "new component"
        assert self.failedUnregisterSystemComponent.targetComponentType == "soundCard"
        assert self.failedUnregisterSystemComponent.targetSystemId == 8
        assert self.failedUnregisterSystemComponent.targetId == 43
        assert self.failedUnregisterSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedUnregisterSystemComponent.targetClassName == "NewTarget"
        assert self.failedUnregisterSystemComponent.targetClassId == 11
        assert self.failedUnregisterSystemComponent.targetClassCode == 257
        assert self.failedUnregisterSystemComponent.description == "updated"

        assert self.failedUnregisterSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedUnregisterSystemComponent.update("not_a_dict") == False
        assert self.failedUnregisterSystemComponent.update({"readOnly": True}) == True
        assert self.failedUnregisterSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnregisterSystemComponent.to_dict()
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
        assert data["checksum"] == self.failedUnregisterSystemComponent.checksum
        assert "checksum" not in self.failedUnregisterSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnregisterSystemComponent(readOnly=False)
        assert target.from_dict(self.failedUnregisterSystemComponent.to_dict()) == True
        assert target == self.failedUnregisterSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnregisterSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnregisterSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnregisterSystemComponent)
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
        assert self.failedUnregisterSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnregisterSystemComponent.uuid == "restored-uuid"
        assert self.failedUnregisterSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnregisterSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnregisterSystemComponent.checksum
        assert self.failedUnregisterSystemComponent.restore_identity({}) == False
        assert self.failedUnregisterSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnregisterSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnregisterSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnregisterSystemComponent.clone()
            assert clone.uuid != self.failedUnregisterSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnregisterSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnregisterSystemComponent = self.build_failedUnregisterSystemComponent(readOnly=True)
        assert lockedFailedUnregisterSystemComponent.unlock() == True
        assert lockedFailedUnregisterSystemComponent.instanceVersion == 2
        assert lockedFailedUnregisterSystemComponent.unlock() == False
        assert lockedFailedUnregisterSystemComponent.instanceVersion == 2
