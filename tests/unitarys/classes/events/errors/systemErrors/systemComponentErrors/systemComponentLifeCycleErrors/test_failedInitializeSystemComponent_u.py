"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedInitializeSystemComponent import *

class Test_failedInitializeSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedInitializeSystemComponent

            attribute:
                failedInitializeSystemComponent: class to test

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

    def build_failedInitializeSystemComponent(self, readOnly: bool = False):
        return FailedInitializeSystemComponent(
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
            eventType="failedInitializeSystemComponent",
            event="failed initialize system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeSystemComponent",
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
            self.failedInitializeSystemComponent = self.build_failedInitializeSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInitializeSystemComponent, FailedInitializeSystemComponent)
        assert isinstance(self.failedInitializeSystemComponent, SystemComponentLifeCycleError)
        assert isinstance(self.failedInitializeSystemComponent, SystemComponentError)
        assert isinstance(self.failedInitializeSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedInitializeSystemComponent, ClassLifeCycleError)
        assert isinstance(self.failedInitializeSystemComponent, ClassLifeCycleEvent)
        assert isinstance(self.failedInitializeSystemComponent, ClassError)
        assert isinstance(self.failedInitializeSystemComponent, ClassEvent)
        assert isinstance(self.failedInitializeSystemComponent, Error)
        assert isinstance(self.failedInitializeSystemComponent, Event)
        assert isinstance(self.failedInitializeSystemComponent, MainClass)
        assert isinstance(self.failedInitializeSystemComponent, Exception)

        assert self.failedInitializeSystemComponent.id == 1
        assert self.failedInitializeSystemComponent.targetComponentName == "test component"
        assert self.failedInitializeSystemComponent.targetComponentType == "graphicCard"
        assert self.failedInitializeSystemComponent.targetSystemId == 7
        assert self.failedInitializeSystemComponent.targetId == 42
        assert self.failedInitializeSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInitializeSystemComponent.targetClassName == "TestTarget"
        assert self.failedInitializeSystemComponent.targetClassId == 10
        assert self.failedInitializeSystemComponent.targetClassCode == 256
        assert self.failedInitializeSystemComponent.eventType == "failedInitializeSystemComponent"
        assert self.failedInitializeSystemComponent.event == "failed initialize system component"
        assert self.failedInitializeSystemComponent.classType == "FailedInitializeSystemComponent"
        assert self.failedInitializeSystemComponent.className == "FailedInitializeSystemComponent"
        assert self.failedInitializeSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedInitializeSystemComponent = FailedInitializeSystemComponent()
        assert defaultFailedInitializeSystemComponent.id == 0
        assert defaultFailedInitializeSystemComponent.readOnly == True
        assert defaultFailedInitializeSystemComponent.targetComponentName == ""
        assert defaultFailedInitializeSystemComponent.targetComponentType == ""
        assert defaultFailedInitializeSystemComponent.targetSystemId == 0
        assert defaultFailedInitializeSystemComponent.targetId == 0
        assert defaultFailedInitializeSystemComponent.targetClassUuid == ""
        assert defaultFailedInitializeSystemComponent.targetClassName == ""
        assert defaultFailedInitializeSystemComponent.targetClassId == 0
        assert defaultFailedInitializeSystemComponent.targetClassCode == 0
        assert defaultFailedInitializeSystemComponent.eventType == "systemComponentLifeCycleError"
        assert defaultFailedInitializeSystemComponent.event == "failed initialize system component"
        assert defaultFailedInitializeSystemComponent.eventCode == 500
        assert defaultFailedInitializeSystemComponent.eventLevel == 2
        assert defaultFailedInitializeSystemComponent.classType == "FailedInitializeSystemComponent"
        assert defaultFailedInitializeSystemComponent.className == "FailedInitializeSystemComponent"
        assert defaultFailedInitializeSystemComponent.isConform == True

        with self.assertRaises(FailedInitializeSystemComponent):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedInitializeSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedInitializeSystemComponent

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
                FailedInitializeSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInitializeSystemComponent.to_dict()
        createdFailedInitializeSystemComponent = FailedInitializeSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedInitializeSystemComponent, FailedInitializeSystemComponent)
        assert createdFailedInitializeSystemComponent == self.failedInitializeSystemComponent
        assert createdFailedInitializeSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInitializeSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInitializeSystemComponent = FailedInitializeSystemComponent.__init_from_json__(self.failedInitializeSystemComponent.to_json())
        assert isinstance(createdFailedInitializeSystemComponent, FailedInitializeSystemComponent)
        assert createdFailedInitializeSystemComponent == self.failedInitializeSystemComponent

        with self.assertRaises(TypeError):
            FailedInitializeSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInitializeSystemComponent = FailedInitializeSystemComponent.__init_from_bytes__(self.failedInitializeSystemComponent.to_bytes())
        assert isinstance(createdFailedInitializeSystemComponent, FailedInitializeSystemComponent)
        assert createdFailedInitializeSystemComponent == self.failedInitializeSystemComponent

        with self.assertRaises(TypeError):
            FailedInitializeSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInitializeSystemComponent, attributeName, newValue)
            assert getattr(self.failedInitializeSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInitializeSystemComponent, attributeName, badValue)
            assert getattr(self.failedInitializeSystemComponent, attributeName) == newValue

            self.failedInitializeSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInitializeSystemComponent, attributeName, newValue)
            self.failedInitializeSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInitializeSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedInitializeSystemComponent, attributeName)
            setattr(self.failedInitializeSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedInitializeSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedInitializeSystemComponent.check_attributes_conformity() == False
            assert self.failedInitializeSystemComponent.isConform == False
            assert str(self.failedInitializeSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedInitializeSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedInitializeSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedInitializeSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInitializeSystemComponent.set_target_from_instance(source) == True
        assert self.failedInitializeSystemComponent.targetId == 55
        assert self.failedInitializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedInitializeSystemComponent.targetClassName == source.className
        assert self.failedInitializeSystemComponent.targetClassId == 12
        assert self.failedInitializeSystemComponent.targetClassCode == 0x120
        assert self.failedInitializeSystemComponent.targetComponentName == source.componentName
        assert self.failedInitializeSystemComponent.targetComponentType == source.componentType
        assert self.failedInitializeSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedInitializeSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedInitializeSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedInitializeSystemComponent.set_target_from_instance(source) == False

        self.failedInitializeSystemComponent.lock()
        assert self.failedInitializeSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInitializeSystemComponent.set_target_from_component(source) == True
        assert self.failedInitializeSystemComponent.targetId == 55
        assert self.failedInitializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedInitializeSystemComponent.targetClassName == source.className
        assert self.failedInitializeSystemComponent.targetClassId == 12
        assert self.failedInitializeSystemComponent.targetClassCode == 0x120
        assert self.failedInitializeSystemComponent.targetComponentName == source.componentName
        assert self.failedInitializeSystemComponent.targetComponentType == source.componentType
        assert self.failedInitializeSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedInitializeSystemComponent.set_target_from_component(badSource) == False
        assert self.failedInitializeSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedInitializeSystemComponent.set_target_from_component(source) == False

        self.failedInitializeSystemComponent.lock()
        assert self.failedInitializeSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInitializeSystemComponent.update({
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
        assert self.failedInitializeSystemComponent.targetComponentName == "new component"
        assert self.failedInitializeSystemComponent.targetComponentType == "soundCard"
        assert self.failedInitializeSystemComponent.targetSystemId == 8
        assert self.failedInitializeSystemComponent.targetId == 43
        assert self.failedInitializeSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedInitializeSystemComponent.targetClassName == "NewTarget"
        assert self.failedInitializeSystemComponent.targetClassId == 11
        assert self.failedInitializeSystemComponent.targetClassCode == 257
        assert self.failedInitializeSystemComponent.description == "updated"

        assert self.failedInitializeSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedInitializeSystemComponent.update("not_a_dict") == False
        assert self.failedInitializeSystemComponent.update({"readOnly": True}) == True
        assert self.failedInitializeSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInitializeSystemComponent.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedInitializeSystemComponent.checksum
        assert "checksum" not in self.failedInitializeSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInitializeSystemComponent(readOnly=False)
        assert target.from_dict(self.failedInitializeSystemComponent.to_dict()) == True
        assert target == self.failedInitializeSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInitializeSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInitializeSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInitializeSystemComponent)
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
        assert self.failedInitializeSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInitializeSystemComponent.uuid == "restored-uuid"
        assert self.failedInitializeSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInitializeSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInitializeSystemComponent.checksum
        assert self.failedInitializeSystemComponent.restore_identity({}) == False
        assert self.failedInitializeSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInitializeSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInitializeSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInitializeSystemComponent.clone()
            assert clone.uuid != self.failedInitializeSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInitializeSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInitializeSystemComponent = self.build_failedInitializeSystemComponent(readOnly=True)
        assert lockedFailedInitializeSystemComponent.unlock() == True
        assert lockedFailedInitializeSystemComponent.instanceVersion == 2
        assert lockedFailedInitializeSystemComponent.unlock() == False
        assert lockedFailedInitializeSystemComponent.instanceVersion == 2
