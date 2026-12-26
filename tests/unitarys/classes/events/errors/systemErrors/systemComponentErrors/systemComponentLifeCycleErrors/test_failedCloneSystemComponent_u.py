"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedCloneSystemComponent import *

class Test_failedCloneSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedCloneSystemComponent

            attribute:
                failedCloneSystemComponent: class to test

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

    def build_failedCloneSystemComponent(self, readOnly: bool = False):
        return FailedCloneSystemComponent(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCloneSystemComponent",
            event="failed clone system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneSystemComponent",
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
            self.failedCloneSystemComponent = self.build_failedCloneSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCloneSystemComponent, FailedCloneSystemComponent)
        assert isinstance(self.failedCloneSystemComponent, SystemComponentLifeCycleError)
        assert isinstance(self.failedCloneSystemComponent, SystemComponentError)
        assert isinstance(self.failedCloneSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedCloneSystemComponent, ClassLifeCycleError)
        assert isinstance(self.failedCloneSystemComponent, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneSystemComponent, ClassError)
        assert isinstance(self.failedCloneSystemComponent, ClassEvent)
        assert isinstance(self.failedCloneSystemComponent, Error)
        assert isinstance(self.failedCloneSystemComponent, Event)
        assert isinstance(self.failedCloneSystemComponent, MainClass)
        assert isinstance(self.failedCloneSystemComponent, Exception)

        assert self.failedCloneSystemComponent.id == 1
        assert self.failedCloneSystemComponent.targetComponentName == "test component"
        assert self.failedCloneSystemComponent.targetComponentType == "graphicCard"
        assert self.failedCloneSystemComponent.targetSystemId == 7
        assert self.failedCloneSystemComponent.targetId == 42
        assert self.failedCloneSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCloneSystemComponent.targetClassName == "TestTarget"
        assert self.failedCloneSystemComponent.targetClassId == 10
        assert self.failedCloneSystemComponent.targetClassCode == 256
        assert self.failedCloneSystemComponent.eventType == "failedCloneSystemComponent"
        assert self.failedCloneSystemComponent.event == "failed clone system component"
        assert self.failedCloneSystemComponent.classType == "FailedCloneSystemComponent"
        assert self.failedCloneSystemComponent.className == "FailedCloneSystemComponent"
        assert self.failedCloneSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedCloneSystemComponent = FailedCloneSystemComponent()
        assert defaultFailedCloneSystemComponent.id == 0
        assert defaultFailedCloneSystemComponent.readOnly == True
        assert defaultFailedCloneSystemComponent.targetComponentName == ""
        assert defaultFailedCloneSystemComponent.targetComponentType == ""
        assert defaultFailedCloneSystemComponent.targetSystemId == 0
        assert defaultFailedCloneSystemComponent.targetId == 0
        assert defaultFailedCloneSystemComponent.targetClassUuid == ""
        assert defaultFailedCloneSystemComponent.targetClassName == ""
        assert defaultFailedCloneSystemComponent.targetClassId == 0
        assert defaultFailedCloneSystemComponent.targetClassCode == 0
        assert defaultFailedCloneSystemComponent.eventType == "systemComponentLifeCycleError"
        assert defaultFailedCloneSystemComponent.event == "failed clone system component"
        assert defaultFailedCloneSystemComponent.eventCode == 500
        assert defaultFailedCloneSystemComponent.eventLevel == 2
        assert defaultFailedCloneSystemComponent.classType == "FailedCloneSystemComponent"
        assert defaultFailedCloneSystemComponent.className == "FailedCloneSystemComponent"
        assert defaultFailedCloneSystemComponent.isConform == True

        with self.assertRaises(FailedCloneSystemComponent):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedCloneSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedCloneSystemComponent

        for attributeName, badValue in [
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
                FailedCloneSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCloneSystemComponent.to_dict()
        createdFailedCloneSystemComponent = FailedCloneSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedCloneSystemComponent, FailedCloneSystemComponent)
        assert createdFailedCloneSystemComponent == self.failedCloneSystemComponent
        assert createdFailedCloneSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCloneSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCloneSystemComponent = FailedCloneSystemComponent.__init_from_json__(self.failedCloneSystemComponent.to_json())
        assert isinstance(createdFailedCloneSystemComponent, FailedCloneSystemComponent)
        assert createdFailedCloneSystemComponent == self.failedCloneSystemComponent

        with self.assertRaises(TypeError):
            FailedCloneSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCloneSystemComponent = FailedCloneSystemComponent.__init_from_bytes__(self.failedCloneSystemComponent.to_bytes())
        assert isinstance(createdFailedCloneSystemComponent, FailedCloneSystemComponent)
        assert createdFailedCloneSystemComponent == self.failedCloneSystemComponent

        with self.assertRaises(TypeError):
            FailedCloneSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedCloneSystemComponent, attributeName, newValue)
            assert getattr(self.failedCloneSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneSystemComponent, attributeName, badValue)
            assert getattr(self.failedCloneSystemComponent, attributeName) == newValue

            self.failedCloneSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCloneSystemComponent, attributeName, newValue)
            self.failedCloneSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCloneSystemComponent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedCloneSystemComponent, attributeName)
            setattr(self.failedCloneSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedCloneSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedCloneSystemComponent.check_attributes_conformity() == False
            assert self.failedCloneSystemComponent.isConform == False
            assert str(self.failedCloneSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedCloneSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedCloneSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedCloneSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCloneSystemComponent.set_target_from_instance(source) == True
        assert self.failedCloneSystemComponent.targetId == 55
        assert self.failedCloneSystemComponent.targetClassUuid == source.uuid
        assert self.failedCloneSystemComponent.targetClassName == source.className
        assert self.failedCloneSystemComponent.targetClassId == 12
        assert self.failedCloneSystemComponent.targetClassCode == 0x120
        assert self.failedCloneSystemComponent.targetComponentName == source.componentName
        assert self.failedCloneSystemComponent.targetComponentType == source.componentType
        assert self.failedCloneSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCloneSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedCloneSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedCloneSystemComponent.set_target_from_instance(source) == False

        self.failedCloneSystemComponent.lock()
        assert self.failedCloneSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCloneSystemComponent.set_target_from_component(source) == True
        assert self.failedCloneSystemComponent.targetId == 55
        assert self.failedCloneSystemComponent.targetClassUuid == source.uuid
        assert self.failedCloneSystemComponent.targetClassName == source.className
        assert self.failedCloneSystemComponent.targetClassId == 12
        assert self.failedCloneSystemComponent.targetClassCode == 0x120
        assert self.failedCloneSystemComponent.targetComponentName == source.componentName
        assert self.failedCloneSystemComponent.targetComponentType == source.componentType
        assert self.failedCloneSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCloneSystemComponent.set_target_from_component(badSource) == False
        assert self.failedCloneSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedCloneSystemComponent.set_target_from_component(source) == False

        self.failedCloneSystemComponent.lock()
        assert self.failedCloneSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCloneSystemComponent.update({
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
        assert self.failedCloneSystemComponent.targetComponentName == "new component"
        assert self.failedCloneSystemComponent.targetComponentType == "soundCard"
        assert self.failedCloneSystemComponent.targetSystemId == 8
        assert self.failedCloneSystemComponent.targetId == 43
        assert self.failedCloneSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedCloneSystemComponent.targetClassName == "NewTarget"
        assert self.failedCloneSystemComponent.targetClassId == 11
        assert self.failedCloneSystemComponent.targetClassCode == 257
        assert self.failedCloneSystemComponent.description == "updated"

        assert self.failedCloneSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedCloneSystemComponent.update("not_a_dict") == False
        assert self.failedCloneSystemComponent.update({"readOnly": True}) == True
        assert self.failedCloneSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCloneSystemComponent.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedCloneSystemComponent.checksum
        assert "checksum" not in self.failedCloneSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCloneSystemComponent(readOnly=False)
        assert target.from_dict(self.failedCloneSystemComponent.to_dict()) == True
        assert target == self.failedCloneSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCloneSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCloneSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCloneSystemComponent)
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
        assert self.failedCloneSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCloneSystemComponent.uuid == "restored-uuid"
        assert self.failedCloneSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCloneSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCloneSystemComponent.checksum
        assert self.failedCloneSystemComponent.restore_identity({}) == False
        assert self.failedCloneSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCloneSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCloneSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCloneSystemComponent.clone()
            assert clone.uuid != self.failedCloneSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCloneSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCloneSystemComponent = self.build_failedCloneSystemComponent(readOnly=True)
        assert lockedFailedCloneSystemComponent.unlock() == True
        assert lockedFailedCloneSystemComponent.instanceVersion == 2
        assert lockedFailedCloneSystemComponent.unlock() == False
        assert lockedFailedCloneSystemComponent.instanceVersion == 2
