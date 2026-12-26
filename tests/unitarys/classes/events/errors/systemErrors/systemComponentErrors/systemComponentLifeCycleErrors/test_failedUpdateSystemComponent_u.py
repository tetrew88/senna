"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedUpdateSystemComponent import *

class Test_failedUpdateSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponent

            attribute:
                failedUpdateSystemComponent: class to test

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

    def build_failedUpdateSystemComponent(self, readOnly: bool = False):
        return FailedUpdateSystemComponent(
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
            eventType="failedUpdateSystemComponent",
            event="failed update system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponent",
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
            self.failedUpdateSystemComponent = self.build_failedUpdateSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemComponent, FailedUpdateSystemComponent)
        assert isinstance(self.failedUpdateSystemComponent, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateSystemComponent, SystemComponentError)
        assert isinstance(self.failedUpdateSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemComponent, ClassLifeCycleError)
        assert isinstance(self.failedUpdateSystemComponent, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateSystemComponent, ClassError)
        assert isinstance(self.failedUpdateSystemComponent, ClassEvent)
        assert isinstance(self.failedUpdateSystemComponent, Error)
        assert isinstance(self.failedUpdateSystemComponent, Event)
        assert isinstance(self.failedUpdateSystemComponent, MainClass)
        assert isinstance(self.failedUpdateSystemComponent, Exception)

        assert self.failedUpdateSystemComponent.id == 1
        assert self.failedUpdateSystemComponent.targetComponentName == "test component"
        assert self.failedUpdateSystemComponent.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemComponent.targetSystemId == 7
        assert self.failedUpdateSystemComponent.targetId == 42
        assert self.failedUpdateSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemComponent.targetClassName == "TestTarget"
        assert self.failedUpdateSystemComponent.targetClassId == 10
        assert self.failedUpdateSystemComponent.targetClassCode == 256
        assert self.failedUpdateSystemComponent.eventType == "failedUpdateSystemComponent"
        assert self.failedUpdateSystemComponent.event == "failed update system component"
        assert self.failedUpdateSystemComponent.classType == "FailedUpdateSystemComponent"
        assert self.failedUpdateSystemComponent.className == "FailedUpdateSystemComponent"
        assert self.failedUpdateSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemComponent = FailedUpdateSystemComponent()
        assert defaultFailedUpdateSystemComponent.id == 0
        assert defaultFailedUpdateSystemComponent.readOnly == True
        assert defaultFailedUpdateSystemComponent.targetComponentName == ""
        assert defaultFailedUpdateSystemComponent.targetComponentType == ""
        assert defaultFailedUpdateSystemComponent.targetSystemId == 0
        assert defaultFailedUpdateSystemComponent.targetId == 0
        assert defaultFailedUpdateSystemComponent.targetClassUuid == ""
        assert defaultFailedUpdateSystemComponent.targetClassName == ""
        assert defaultFailedUpdateSystemComponent.targetClassId == 0
        assert defaultFailedUpdateSystemComponent.targetClassCode == 0
        assert defaultFailedUpdateSystemComponent.eventType == "systemComponentLifeCycleError"
        assert defaultFailedUpdateSystemComponent.event == "failed update system component"
        assert defaultFailedUpdateSystemComponent.eventCode == 500
        assert defaultFailedUpdateSystemComponent.eventLevel == 2
        assert defaultFailedUpdateSystemComponent.classType == "FailedUpdateSystemComponent"
        assert defaultFailedUpdateSystemComponent.className == "FailedUpdateSystemComponent"
        assert defaultFailedUpdateSystemComponent.isConform == True

        with self.assertRaises(FailedUpdateSystemComponent):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemComponent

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
                FailedUpdateSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemComponent.to_dict()
        createdFailedUpdateSystemComponent = FailedUpdateSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemComponent, FailedUpdateSystemComponent)
        assert createdFailedUpdateSystemComponent == self.failedUpdateSystemComponent
        assert createdFailedUpdateSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemComponent = FailedUpdateSystemComponent.__init_from_json__(self.failedUpdateSystemComponent.to_json())
        assert isinstance(createdFailedUpdateSystemComponent, FailedUpdateSystemComponent)
        assert createdFailedUpdateSystemComponent == self.failedUpdateSystemComponent

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemComponent = FailedUpdateSystemComponent.__init_from_bytes__(self.failedUpdateSystemComponent.to_bytes())
        assert isinstance(createdFailedUpdateSystemComponent, FailedUpdateSystemComponent)
        assert createdFailedUpdateSystemComponent == self.failedUpdateSystemComponent

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemComponent, attributeName, newValue)
            assert getattr(self.failedUpdateSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemComponent, attributeName, badValue)
            assert getattr(self.failedUpdateSystemComponent, attributeName) == newValue

            self.failedUpdateSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponent, attributeName, newValue)
            self.failedUpdateSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemComponent, attributeName)
            setattr(self.failedUpdateSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemComponent.check_attributes_conformity() == False
            assert self.failedUpdateSystemComponent.isConform == False
            assert str(self.failedUpdateSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponent.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponent.targetId == 55
        assert self.failedUpdateSystemComponent.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponent.targetClassName == source.className
        assert self.failedUpdateSystemComponent.targetClassId == 12
        assert self.failedUpdateSystemComponent.targetClassCode == 0x120
        assert self.failedUpdateSystemComponent.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponent.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponent.set_target_from_instance(source) == False

        self.failedUpdateSystemComponent.lock()
        assert self.failedUpdateSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponent.set_target_from_component(source) == True
        assert self.failedUpdateSystemComponent.targetId == 55
        assert self.failedUpdateSystemComponent.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponent.targetClassName == source.className
        assert self.failedUpdateSystemComponent.targetClassId == 12
        assert self.failedUpdateSystemComponent.targetClassCode == 0x120
        assert self.failedUpdateSystemComponent.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponent.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponent.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponent.set_target_from_component(source) == False

        self.failedUpdateSystemComponent.lock()
        assert self.failedUpdateSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemComponent.update({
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
        assert self.failedUpdateSystemComponent.targetComponentName == "new component"
        assert self.failedUpdateSystemComponent.targetComponentType == "soundCard"
        assert self.failedUpdateSystemComponent.targetSystemId == 8
        assert self.failedUpdateSystemComponent.targetId == 43
        assert self.failedUpdateSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemComponent.targetClassName == "NewTarget"
        assert self.failedUpdateSystemComponent.targetClassId == 11
        assert self.failedUpdateSystemComponent.targetClassCode == 257
        assert self.failedUpdateSystemComponent.description == "updated"

        assert self.failedUpdateSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemComponent.update("not_a_dict") == False
        assert self.failedUpdateSystemComponent.update({"readOnly": True}) == True
        assert self.failedUpdateSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemComponent.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateSystemComponent.checksum
        assert "checksum" not in self.failedUpdateSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemComponent(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemComponent.to_dict()) == True
        assert target == self.failedUpdateSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemComponent)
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
        assert self.failedUpdateSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemComponent.uuid == "restored-uuid"
        assert self.failedUpdateSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemComponent.checksum
        assert self.failedUpdateSystemComponent.restore_identity({}) == False
        assert self.failedUpdateSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemComponent.clone()
            assert clone.uuid != self.failedUpdateSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemComponent = self.build_failedUpdateSystemComponent(readOnly=True)
        assert lockedFailedUpdateSystemComponent.unlock() == True
        assert lockedFailedUpdateSystemComponent.instanceVersion == 2
        assert lockedFailedUpdateSystemComponent.unlock() == False
        assert lockedFailedUpdateSystemComponent.instanceVersion == 2
