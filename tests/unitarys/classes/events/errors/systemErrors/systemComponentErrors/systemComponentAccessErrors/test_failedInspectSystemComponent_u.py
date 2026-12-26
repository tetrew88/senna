"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedInspectSystemComponent import *

class Test_failedInspectSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedInspectSystemComponent

            attribute:
                failedInspectSystemComponent: class to test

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

    def build_failedInspectSystemComponent(self, readOnly: bool = False):
        return FailedInspectSystemComponent(
            id=1,
            accessorName="test user",
            accessType="read",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedInspectSystemComponent",
            event="failed inspect system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectSystemComponent",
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
            self.failedInspectSystemComponent = self.build_failedInspectSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInspectSystemComponent, FailedInspectSystemComponent)
        assert isinstance(self.failedInspectSystemComponent, SystemComponentAccessError)
        assert isinstance(self.failedInspectSystemComponent, SystemComponentError)
        assert isinstance(self.failedInspectSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedInspectSystemComponent, ClassAccessError)
        assert isinstance(self.failedInspectSystemComponent, ClassAccessEvent)
        assert isinstance(self.failedInspectSystemComponent, ClassError)
        assert isinstance(self.failedInspectSystemComponent, ClassEvent)
        assert isinstance(self.failedInspectSystemComponent, Error)
        assert isinstance(self.failedInspectSystemComponent, Event)
        assert isinstance(self.failedInspectSystemComponent, MainClass)
        assert isinstance(self.failedInspectSystemComponent, Exception)

        assert self.failedInspectSystemComponent.id == 1
        assert self.failedInspectSystemComponent.accessorName == "test user"
        assert self.failedInspectSystemComponent.accessType == "read"
        assert self.failedInspectSystemComponent.targetComponentName == "test component"
        assert self.failedInspectSystemComponent.targetComponentType == "graphicCard"
        assert self.failedInspectSystemComponent.targetSystemId == 7
        assert self.failedInspectSystemComponent.targetId == 42
        assert self.failedInspectSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInspectSystemComponent.targetClassName == "TestTarget"
        assert self.failedInspectSystemComponent.targetClassId == 10
        assert self.failedInspectSystemComponent.targetClassCode == 256
        assert self.failedInspectSystemComponent.eventType == "failedInspectSystemComponent"
        assert self.failedInspectSystemComponent.event == "failed inspect system component"
        assert self.failedInspectSystemComponent.classType == "FailedInspectSystemComponent"
        assert self.failedInspectSystemComponent.className == "FailedInspectSystemComponent"
        assert self.failedInspectSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedInspectSystemComponent = FailedInspectSystemComponent()
        assert defaultFailedInspectSystemComponent.id == 0
        assert defaultFailedInspectSystemComponent.readOnly == True
        assert defaultFailedInspectSystemComponent.accessorName == ""
        assert defaultFailedInspectSystemComponent.accessType == "inspect"
        assert defaultFailedInspectSystemComponent.targetComponentName == ""
        assert defaultFailedInspectSystemComponent.targetComponentType == ""
        assert defaultFailedInspectSystemComponent.targetSystemId == 0
        assert defaultFailedInspectSystemComponent.targetId == 0
        assert defaultFailedInspectSystemComponent.targetClassUuid == ""
        assert defaultFailedInspectSystemComponent.targetClassName == ""
        assert defaultFailedInspectSystemComponent.targetClassId == 0
        assert defaultFailedInspectSystemComponent.targetClassCode == 0
        assert defaultFailedInspectSystemComponent.eventType == "systemComponentAccessError"
        assert defaultFailedInspectSystemComponent.event == "failed inspect system component"
        assert defaultFailedInspectSystemComponent.eventCode == 500
        assert defaultFailedInspectSystemComponent.eventLevel == 2
        assert defaultFailedInspectSystemComponent.classType == "FailedInspectSystemComponent"
        assert defaultFailedInspectSystemComponent.className == "FailedInspectSystemComponent"
        assert defaultFailedInspectSystemComponent.isConform == True

        with self.assertRaises(FailedInspectSystemComponent):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(ClassAccessError):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedInspectSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedInspectSystemComponent

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                FailedInspectSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInspectSystemComponent.to_dict()
        createdFailedInspectSystemComponent = FailedInspectSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedInspectSystemComponent, FailedInspectSystemComponent)
        assert createdFailedInspectSystemComponent == self.failedInspectSystemComponent
        assert createdFailedInspectSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInspectSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInspectSystemComponent = FailedInspectSystemComponent.__init_from_json__(self.failedInspectSystemComponent.to_json())
        assert isinstance(createdFailedInspectSystemComponent, FailedInspectSystemComponent)
        assert createdFailedInspectSystemComponent == self.failedInspectSystemComponent

        with self.assertRaises(TypeError):
            FailedInspectSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInspectSystemComponent = FailedInspectSystemComponent.__init_from_bytes__(self.failedInspectSystemComponent.to_bytes())
        assert isinstance(createdFailedInspectSystemComponent, FailedInspectSystemComponent)
        assert createdFailedInspectSystemComponent == self.failedInspectSystemComponent

        with self.assertRaises(TypeError):
            FailedInspectSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedInspectSystemComponent, attributeName, newValue)
            assert getattr(self.failedInspectSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInspectSystemComponent, attributeName, badValue)
            assert getattr(self.failedInspectSystemComponent, attributeName) == newValue

            self.failedInspectSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInspectSystemComponent, attributeName, newValue)
            self.failedInspectSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInspectSystemComponent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedInspectSystemComponent, attributeName)
            setattr(self.failedInspectSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedInspectSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedInspectSystemComponent.check_attributes_conformity() == False
            assert self.failedInspectSystemComponent.isConform == False
            assert str(self.failedInspectSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedInspectSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedInspectSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedInspectSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInspectSystemComponent.set_target_from_instance(source) == True
        assert self.failedInspectSystemComponent.targetId == 55
        assert self.failedInspectSystemComponent.targetClassUuid == source.uuid
        assert self.failedInspectSystemComponent.targetClassName == source.className
        assert self.failedInspectSystemComponent.targetClassId == 12
        assert self.failedInspectSystemComponent.targetClassCode == 0x120
        assert self.failedInspectSystemComponent.targetComponentName == source.componentName
        assert self.failedInspectSystemComponent.targetComponentType == source.componentType
        assert self.failedInspectSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedInspectSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedInspectSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedInspectSystemComponent.set_target_from_instance(source) == False

        self.failedInspectSystemComponent.lock()
        assert self.failedInspectSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInspectSystemComponent.set_target_from_component(source) == True
        assert self.failedInspectSystemComponent.targetId == 55
        assert self.failedInspectSystemComponent.targetClassUuid == source.uuid
        assert self.failedInspectSystemComponent.targetClassName == source.className
        assert self.failedInspectSystemComponent.targetClassId == 12
        assert self.failedInspectSystemComponent.targetClassCode == 0x120
        assert self.failedInspectSystemComponent.targetComponentName == source.componentName
        assert self.failedInspectSystemComponent.targetComponentType == source.componentType
        assert self.failedInspectSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedInspectSystemComponent.set_target_from_component(badSource) == False
        assert self.failedInspectSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedInspectSystemComponent.set_target_from_component(source) == False

        self.failedInspectSystemComponent.lock()
        assert self.failedInspectSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInspectSystemComponent.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.failedInspectSystemComponent.accessorName == "new user"
        assert self.failedInspectSystemComponent.accessType == "write"
        assert self.failedInspectSystemComponent.targetComponentName == "new component"
        assert self.failedInspectSystemComponent.targetComponentType == "soundCard"
        assert self.failedInspectSystemComponent.targetSystemId == 8
        assert self.failedInspectSystemComponent.targetId == 43
        assert self.failedInspectSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedInspectSystemComponent.targetClassName == "NewTarget"
        assert self.failedInspectSystemComponent.targetClassId == 11
        assert self.failedInspectSystemComponent.targetClassCode == 257
        assert self.failedInspectSystemComponent.description == "updated"

        assert self.failedInspectSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedInspectSystemComponent.update("not_a_dict") == False
        assert self.failedInspectSystemComponent.update({"readOnly": True}) == True
        assert self.failedInspectSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInspectSystemComponent.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedInspectSystemComponent.checksum
        assert "checksum" not in self.failedInspectSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInspectSystemComponent(readOnly=False)
        assert target.from_dict(self.failedInspectSystemComponent.to_dict()) == True
        assert target == self.failedInspectSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInspectSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInspectSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInspectSystemComponent)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.failedInspectSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInspectSystemComponent.uuid == "restored-uuid"
        assert self.failedInspectSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInspectSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInspectSystemComponent.checksum
        assert self.failedInspectSystemComponent.restore_identity({}) == False
        assert self.failedInspectSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInspectSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInspectSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInspectSystemComponent.clone()
            assert clone.uuid != self.failedInspectSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInspectSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInspectSystemComponent = self.build_failedInspectSystemComponent(readOnly=True)
        assert lockedFailedInspectSystemComponent.unlock() == True
        assert lockedFailedInspectSystemComponent.instanceVersion == 2
        assert lockedFailedInspectSystemComponent.unlock() == False
        assert lockedFailedInspectSystemComponent.instanceVersion == 2
