"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedDeserializeSystemComponent import *

class Test_failedDeserializeSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeSystemComponent

            attribute:
                failedDeserializeSystemComponent: class to test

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

    def build_failedDeserializeSystemComponent(self, readOnly: bool = False):
        return FailedDeserializeSystemComponent(
            id=1,
            serializationFormat="json",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedDeserializeSystemComponent",
            event="failed deserialize system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeSystemComponent",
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
            self.failedDeserializeSystemComponent = self.build_failedDeserializeSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeSystemComponent, FailedDeserializeSystemComponent)
        assert isinstance(self.failedDeserializeSystemComponent, SystemComponentSerializationError)
        assert isinstance(self.failedDeserializeSystemComponent, SystemComponentError)
        assert isinstance(self.failedDeserializeSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedDeserializeSystemComponent, ClassSerializationError)
        assert isinstance(self.failedDeserializeSystemComponent, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeSystemComponent, ClassError)
        assert isinstance(self.failedDeserializeSystemComponent, ClassEvent)
        assert isinstance(self.failedDeserializeSystemComponent, Error)
        assert isinstance(self.failedDeserializeSystemComponent, Event)
        assert isinstance(self.failedDeserializeSystemComponent, MainClass)
        assert isinstance(self.failedDeserializeSystemComponent, Exception)

        assert self.failedDeserializeSystemComponent.id == 1
        assert self.failedDeserializeSystemComponent.serializationFormat == "json"
        assert self.failedDeserializeSystemComponent.targetComponentName == "test component"
        assert self.failedDeserializeSystemComponent.targetComponentType == "graphicCard"
        assert self.failedDeserializeSystemComponent.targetSystemId == 7
        assert self.failedDeserializeSystemComponent.targetId == 42
        assert self.failedDeserializeSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDeserializeSystemComponent.targetClassName == "TestTarget"
        assert self.failedDeserializeSystemComponent.targetClassId == 10
        assert self.failedDeserializeSystemComponent.targetClassCode == 256
        assert self.failedDeserializeSystemComponent.eventType == "failedDeserializeSystemComponent"
        assert self.failedDeserializeSystemComponent.event == "failed deserialize system component"
        assert self.failedDeserializeSystemComponent.classType == "FailedDeserializeSystemComponent"
        assert self.failedDeserializeSystemComponent.className == "FailedDeserializeSystemComponent"
        assert self.failedDeserializeSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedDeserializeSystemComponent = FailedDeserializeSystemComponent()
        assert defaultFailedDeserializeSystemComponent.id == 0
        assert defaultFailedDeserializeSystemComponent.readOnly == True
        assert defaultFailedDeserializeSystemComponent.serializationFormat == "json"
        assert defaultFailedDeserializeSystemComponent.targetComponentName == ""
        assert defaultFailedDeserializeSystemComponent.targetComponentType == ""
        assert defaultFailedDeserializeSystemComponent.targetSystemId == 0
        assert defaultFailedDeserializeSystemComponent.targetId == 0
        assert defaultFailedDeserializeSystemComponent.targetClassUuid == ""
        assert defaultFailedDeserializeSystemComponent.targetClassName == ""
        assert defaultFailedDeserializeSystemComponent.targetClassId == 0
        assert defaultFailedDeserializeSystemComponent.targetClassCode == 0
        assert defaultFailedDeserializeSystemComponent.eventType == "systemComponentSerializationError"
        assert defaultFailedDeserializeSystemComponent.event == "failed deserialize system component"
        assert defaultFailedDeserializeSystemComponent.eventCode == 422
        assert defaultFailedDeserializeSystemComponent.eventLevel == 2
        assert defaultFailedDeserializeSystemComponent.classType == "FailedDeserializeSystemComponent"
        assert defaultFailedDeserializeSystemComponent.className == "FailedDeserializeSystemComponent"
        assert defaultFailedDeserializeSystemComponent.isConform == True

        with self.assertRaises(FailedDeserializeSystemComponent):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedDeserializeSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedDeserializeSystemComponent

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                FailedDeserializeSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeSystemComponent.to_dict()
        createdFailedDeserializeSystemComponent = FailedDeserializeSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedDeserializeSystemComponent, FailedDeserializeSystemComponent)
        assert createdFailedDeserializeSystemComponent == self.failedDeserializeSystemComponent
        assert createdFailedDeserializeSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDeserializeSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDeserializeSystemComponent = FailedDeserializeSystemComponent.__init_from_json__(self.failedDeserializeSystemComponent.to_json())
        assert isinstance(createdFailedDeserializeSystemComponent, FailedDeserializeSystemComponent)
        assert createdFailedDeserializeSystemComponent == self.failedDeserializeSystemComponent

        with self.assertRaises(TypeError):
            FailedDeserializeSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDeserializeSystemComponent = FailedDeserializeSystemComponent.__init_from_bytes__(self.failedDeserializeSystemComponent.to_bytes())
        assert isinstance(createdFailedDeserializeSystemComponent, FailedDeserializeSystemComponent)
        assert createdFailedDeserializeSystemComponent == self.failedDeserializeSystemComponent

        with self.assertRaises(TypeError):
            FailedDeserializeSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedDeserializeSystemComponent, attributeName, newValue)
            assert getattr(self.failedDeserializeSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeSystemComponent, attributeName, badValue)
            assert getattr(self.failedDeserializeSystemComponent, attributeName) == newValue

            self.failedDeserializeSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDeserializeSystemComponent, attributeName, newValue)
            self.failedDeserializeSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDeserializeSystemComponent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedDeserializeSystemComponent, attributeName)
            setattr(self.failedDeserializeSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedDeserializeSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedDeserializeSystemComponent.check_attributes_conformity() == False
            assert self.failedDeserializeSystemComponent.isConform == False
            assert str(self.failedDeserializeSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedDeserializeSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedDeserializeSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedDeserializeSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDeserializeSystemComponent.set_target_from_instance(source) == True
        assert self.failedDeserializeSystemComponent.targetId == 55
        assert self.failedDeserializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedDeserializeSystemComponent.targetClassName == source.className
        assert self.failedDeserializeSystemComponent.targetClassId == 12
        assert self.failedDeserializeSystemComponent.targetClassCode == 0x120
        assert self.failedDeserializeSystemComponent.targetComponentName == source.componentName
        assert self.failedDeserializeSystemComponent.targetComponentType == source.componentType
        assert self.failedDeserializeSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedDeserializeSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedDeserializeSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeSystemComponent.set_target_from_instance(source) == False

        self.failedDeserializeSystemComponent.lock()
        assert self.failedDeserializeSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDeserializeSystemComponent.set_target_from_component(source) == True
        assert self.failedDeserializeSystemComponent.targetId == 55
        assert self.failedDeserializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedDeserializeSystemComponent.targetClassName == source.className
        assert self.failedDeserializeSystemComponent.targetClassId == 12
        assert self.failedDeserializeSystemComponent.targetClassCode == 0x120
        assert self.failedDeserializeSystemComponent.targetComponentName == source.componentName
        assert self.failedDeserializeSystemComponent.targetComponentType == source.componentType
        assert self.failedDeserializeSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedDeserializeSystemComponent.set_target_from_component(badSource) == False
        assert self.failedDeserializeSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeSystemComponent.set_target_from_component(source) == False

        self.failedDeserializeSystemComponent.lock()
        assert self.failedDeserializeSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDeserializeSystemComponent.update({
            "serializationFormat": "bytes",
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
        assert self.failedDeserializeSystemComponent.serializationFormat == "bytes"
        assert self.failedDeserializeSystemComponent.targetComponentName == "new component"
        assert self.failedDeserializeSystemComponent.targetComponentType == "soundCard"
        assert self.failedDeserializeSystemComponent.targetSystemId == 8
        assert self.failedDeserializeSystemComponent.targetId == 43
        assert self.failedDeserializeSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedDeserializeSystemComponent.targetClassName == "NewTarget"
        assert self.failedDeserializeSystemComponent.targetClassId == 11
        assert self.failedDeserializeSystemComponent.targetClassCode == 257
        assert self.failedDeserializeSystemComponent.description == "updated"

        assert self.failedDeserializeSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedDeserializeSystemComponent.update("not_a_dict") == False
        assert self.failedDeserializeSystemComponent.update({"readOnly": True}) == True
        assert self.failedDeserializeSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDeserializeSystemComponent.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedDeserializeSystemComponent.checksum
        assert "checksum" not in self.failedDeserializeSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDeserializeSystemComponent(readOnly=False)
        assert target.from_dict(self.failedDeserializeSystemComponent.to_dict()) == True
        assert target == self.failedDeserializeSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDeserializeSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDeserializeSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDeserializeSystemComponent)
        assert "serializationFormat: json" in text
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
        assert self.failedDeserializeSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDeserializeSystemComponent.uuid == "restored-uuid"
        assert self.failedDeserializeSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDeserializeSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDeserializeSystemComponent.checksum
        assert self.failedDeserializeSystemComponent.restore_identity({}) == False
        assert self.failedDeserializeSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDeserializeSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDeserializeSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDeserializeSystemComponent.clone()
            assert clone.uuid != self.failedDeserializeSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDeserializeSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDeserializeSystemComponent = self.build_failedDeserializeSystemComponent(readOnly=True)
        assert lockedFailedDeserializeSystemComponent.unlock() == True
        assert lockedFailedDeserializeSystemComponent.instanceVersion == 2
        assert lockedFailedDeserializeSystemComponent.unlock() == False
        assert lockedFailedDeserializeSystemComponent.instanceVersion == 2
