"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedSerializeSystemComponent import *

class Test_failedSerializeSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedSerializeSystemComponent

            attribute:
                failedSerializeSystemComponent: class to test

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

    def build_failedSerializeSystemComponent(self, readOnly: bool = False):
        return FailedSerializeSystemComponent(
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
            eventType="failedSerializeSystemComponent",
            event="failed serialize system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeSystemComponent",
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
            self.failedSerializeSystemComponent = self.build_failedSerializeSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSerializeSystemComponent, FailedSerializeSystemComponent)
        assert isinstance(self.failedSerializeSystemComponent, SystemComponentSerializationError)
        assert isinstance(self.failedSerializeSystemComponent, SystemComponentError)
        assert isinstance(self.failedSerializeSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedSerializeSystemComponent, ClassSerializationError)
        assert isinstance(self.failedSerializeSystemComponent, ClassSerializationEvent)
        assert isinstance(self.failedSerializeSystemComponent, ClassError)
        assert isinstance(self.failedSerializeSystemComponent, ClassEvent)
        assert isinstance(self.failedSerializeSystemComponent, Error)
        assert isinstance(self.failedSerializeSystemComponent, Event)
        assert isinstance(self.failedSerializeSystemComponent, MainClass)
        assert isinstance(self.failedSerializeSystemComponent, Exception)

        assert self.failedSerializeSystemComponent.id == 1
        assert self.failedSerializeSystemComponent.serializationFormat == "json"
        assert self.failedSerializeSystemComponent.targetComponentName == "test component"
        assert self.failedSerializeSystemComponent.targetComponentType == "graphicCard"
        assert self.failedSerializeSystemComponent.targetSystemId == 7
        assert self.failedSerializeSystemComponent.targetId == 42
        assert self.failedSerializeSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSerializeSystemComponent.targetClassName == "TestTarget"
        assert self.failedSerializeSystemComponent.targetClassId == 10
        assert self.failedSerializeSystemComponent.targetClassCode == 256
        assert self.failedSerializeSystemComponent.eventType == "failedSerializeSystemComponent"
        assert self.failedSerializeSystemComponent.event == "failed serialize system component"
        assert self.failedSerializeSystemComponent.classType == "FailedSerializeSystemComponent"
        assert self.failedSerializeSystemComponent.className == "FailedSerializeSystemComponent"
        assert self.failedSerializeSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedSerializeSystemComponent = FailedSerializeSystemComponent()
        assert defaultFailedSerializeSystemComponent.id == 0
        assert defaultFailedSerializeSystemComponent.readOnly == True
        assert defaultFailedSerializeSystemComponent.serializationFormat == "json"
        assert defaultFailedSerializeSystemComponent.targetComponentName == ""
        assert defaultFailedSerializeSystemComponent.targetComponentType == ""
        assert defaultFailedSerializeSystemComponent.targetSystemId == 0
        assert defaultFailedSerializeSystemComponent.targetId == 0
        assert defaultFailedSerializeSystemComponent.targetClassUuid == ""
        assert defaultFailedSerializeSystemComponent.targetClassName == ""
        assert defaultFailedSerializeSystemComponent.targetClassId == 0
        assert defaultFailedSerializeSystemComponent.targetClassCode == 0
        assert defaultFailedSerializeSystemComponent.eventType == "systemComponentSerializationError"
        assert defaultFailedSerializeSystemComponent.event == "failed serialize system component"
        assert defaultFailedSerializeSystemComponent.eventCode == 500
        assert defaultFailedSerializeSystemComponent.eventLevel == 2
        assert defaultFailedSerializeSystemComponent.classType == "FailedSerializeSystemComponent"
        assert defaultFailedSerializeSystemComponent.className == "FailedSerializeSystemComponent"
        assert defaultFailedSerializeSystemComponent.isConform == True

        with self.assertRaises(FailedSerializeSystemComponent):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedSerializeSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedSerializeSystemComponent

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
                FailedSerializeSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSerializeSystemComponent.to_dict()
        createdFailedSerializeSystemComponent = FailedSerializeSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedSerializeSystemComponent, FailedSerializeSystemComponent)
        assert createdFailedSerializeSystemComponent == self.failedSerializeSystemComponent
        assert createdFailedSerializeSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSerializeSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSerializeSystemComponent = FailedSerializeSystemComponent.__init_from_json__(self.failedSerializeSystemComponent.to_json())
        assert isinstance(createdFailedSerializeSystemComponent, FailedSerializeSystemComponent)
        assert createdFailedSerializeSystemComponent == self.failedSerializeSystemComponent

        with self.assertRaises(TypeError):
            FailedSerializeSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSerializeSystemComponent = FailedSerializeSystemComponent.__init_from_bytes__(self.failedSerializeSystemComponent.to_bytes())
        assert isinstance(createdFailedSerializeSystemComponent, FailedSerializeSystemComponent)
        assert createdFailedSerializeSystemComponent == self.failedSerializeSystemComponent

        with self.assertRaises(TypeError):
            FailedSerializeSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSerializeSystemComponent, attributeName, newValue)
            assert getattr(self.failedSerializeSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeSystemComponent, attributeName, badValue)
            assert getattr(self.failedSerializeSystemComponent, attributeName) == newValue

            self.failedSerializeSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSerializeSystemComponent, attributeName, newValue)
            self.failedSerializeSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSerializeSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedSerializeSystemComponent, attributeName)
            setattr(self.failedSerializeSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedSerializeSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedSerializeSystemComponent.check_attributes_conformity() == False
            assert self.failedSerializeSystemComponent.isConform == False
            assert str(self.failedSerializeSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedSerializeSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedSerializeSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedSerializeSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSerializeSystemComponent.set_target_from_instance(source) == True
        assert self.failedSerializeSystemComponent.targetId == 55
        assert self.failedSerializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedSerializeSystemComponent.targetClassName == source.className
        assert self.failedSerializeSystemComponent.targetClassId == 12
        assert self.failedSerializeSystemComponent.targetClassCode == 0x120
        assert self.failedSerializeSystemComponent.targetComponentName == source.componentName
        assert self.failedSerializeSystemComponent.targetComponentType == source.componentType
        assert self.failedSerializeSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedSerializeSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedSerializeSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedSerializeSystemComponent.set_target_from_instance(source) == False

        self.failedSerializeSystemComponent.lock()
        assert self.failedSerializeSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSerializeSystemComponent.set_target_from_component(source) == True
        assert self.failedSerializeSystemComponent.targetId == 55
        assert self.failedSerializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedSerializeSystemComponent.targetClassName == source.className
        assert self.failedSerializeSystemComponent.targetClassId == 12
        assert self.failedSerializeSystemComponent.targetClassCode == 0x120
        assert self.failedSerializeSystemComponent.targetComponentName == source.componentName
        assert self.failedSerializeSystemComponent.targetComponentType == source.componentType
        assert self.failedSerializeSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedSerializeSystemComponent.set_target_from_component(badSource) == False
        assert self.failedSerializeSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedSerializeSystemComponent.set_target_from_component(source) == False

        self.failedSerializeSystemComponent.lock()
        assert self.failedSerializeSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSerializeSystemComponent.update({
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
        assert self.failedSerializeSystemComponent.serializationFormat == "bytes"
        assert self.failedSerializeSystemComponent.targetComponentName == "new component"
        assert self.failedSerializeSystemComponent.targetComponentType == "soundCard"
        assert self.failedSerializeSystemComponent.targetSystemId == 8
        assert self.failedSerializeSystemComponent.targetId == 43
        assert self.failedSerializeSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedSerializeSystemComponent.targetClassName == "NewTarget"
        assert self.failedSerializeSystemComponent.targetClassId == 11
        assert self.failedSerializeSystemComponent.targetClassCode == 257
        assert self.failedSerializeSystemComponent.description == "updated"

        assert self.failedSerializeSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedSerializeSystemComponent.update("not_a_dict") == False
        assert self.failedSerializeSystemComponent.update({"readOnly": True}) == True
        assert self.failedSerializeSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSerializeSystemComponent.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedSerializeSystemComponent.checksum
        assert "checksum" not in self.failedSerializeSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSerializeSystemComponent(readOnly=False)
        assert target.from_dict(self.failedSerializeSystemComponent.to_dict()) == True
        assert target == self.failedSerializeSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSerializeSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSerializeSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSerializeSystemComponent)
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
        assert self.failedSerializeSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSerializeSystemComponent.uuid == "restored-uuid"
        assert self.failedSerializeSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSerializeSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSerializeSystemComponent.checksum
        assert self.failedSerializeSystemComponent.restore_identity({}) == False
        assert self.failedSerializeSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSerializeSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSerializeSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSerializeSystemComponent.clone()
            assert clone.uuid != self.failedSerializeSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSerializeSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSerializeSystemComponent = self.build_failedSerializeSystemComponent(readOnly=True)
        assert lockedFailedSerializeSystemComponent.unlock() == True
        assert lockedFailedSerializeSystemComponent.instanceVersion == 2
        assert lockedFailedSerializeSystemComponent.unlock() == False
        assert lockedFailedSerializeSystemComponent.instanceVersion == 2
