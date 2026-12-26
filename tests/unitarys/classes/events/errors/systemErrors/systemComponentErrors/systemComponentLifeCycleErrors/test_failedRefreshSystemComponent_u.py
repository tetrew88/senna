"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedRefreshSystemComponent import *

class Test_failedRefreshSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedRefreshSystemComponent

            attribute:
                failedRefreshSystemComponent: class to test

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

    def build_failedRefreshSystemComponent(self, readOnly: bool = False):
        return FailedRefreshSystemComponent(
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
            eventType="failedRefreshSystemComponent",
            event="failed refresh system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshSystemComponent",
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
            self.failedRefreshSystemComponent = self.build_failedRefreshSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRefreshSystemComponent, FailedRefreshSystemComponent)
        assert isinstance(self.failedRefreshSystemComponent, SystemComponentLifeCycleError)
        assert isinstance(self.failedRefreshSystemComponent, SystemComponentError)
        assert isinstance(self.failedRefreshSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedRefreshSystemComponent, ClassLifeCycleError)
        assert isinstance(self.failedRefreshSystemComponent, ClassLifeCycleEvent)
        assert isinstance(self.failedRefreshSystemComponent, ClassError)
        assert isinstance(self.failedRefreshSystemComponent, ClassEvent)
        assert isinstance(self.failedRefreshSystemComponent, Error)
        assert isinstance(self.failedRefreshSystemComponent, Event)
        assert isinstance(self.failedRefreshSystemComponent, MainClass)
        assert isinstance(self.failedRefreshSystemComponent, Exception)

        assert self.failedRefreshSystemComponent.id == 1
        assert self.failedRefreshSystemComponent.targetComponentName == "test component"
        assert self.failedRefreshSystemComponent.targetComponentType == "graphicCard"
        assert self.failedRefreshSystemComponent.targetSystemId == 7
        assert self.failedRefreshSystemComponent.targetId == 42
        assert self.failedRefreshSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRefreshSystemComponent.targetClassName == "TestTarget"
        assert self.failedRefreshSystemComponent.targetClassId == 10
        assert self.failedRefreshSystemComponent.targetClassCode == 256
        assert self.failedRefreshSystemComponent.eventType == "failedRefreshSystemComponent"
        assert self.failedRefreshSystemComponent.event == "failed refresh system component"
        assert self.failedRefreshSystemComponent.classType == "FailedRefreshSystemComponent"
        assert self.failedRefreshSystemComponent.className == "FailedRefreshSystemComponent"
        assert self.failedRefreshSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedRefreshSystemComponent = FailedRefreshSystemComponent()
        assert defaultFailedRefreshSystemComponent.id == 0
        assert defaultFailedRefreshSystemComponent.readOnly == True
        assert defaultFailedRefreshSystemComponent.targetComponentName == ""
        assert defaultFailedRefreshSystemComponent.targetComponentType == ""
        assert defaultFailedRefreshSystemComponent.targetSystemId == 0
        assert defaultFailedRefreshSystemComponent.targetId == 0
        assert defaultFailedRefreshSystemComponent.targetClassUuid == ""
        assert defaultFailedRefreshSystemComponent.targetClassName == ""
        assert defaultFailedRefreshSystemComponent.targetClassId == 0
        assert defaultFailedRefreshSystemComponent.targetClassCode == 0
        assert defaultFailedRefreshSystemComponent.eventType == "systemComponentLifeCycleError"
        assert defaultFailedRefreshSystemComponent.event == "failed refresh system component"
        assert defaultFailedRefreshSystemComponent.eventCode == 500
        assert defaultFailedRefreshSystemComponent.eventLevel == 2
        assert defaultFailedRefreshSystemComponent.classType == "FailedRefreshSystemComponent"
        assert defaultFailedRefreshSystemComponent.className == "FailedRefreshSystemComponent"
        assert defaultFailedRefreshSystemComponent.isConform == True

        with self.assertRaises(FailedRefreshSystemComponent):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedRefreshSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedRefreshSystemComponent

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
                FailedRefreshSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRefreshSystemComponent.to_dict()
        createdFailedRefreshSystemComponent = FailedRefreshSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedRefreshSystemComponent, FailedRefreshSystemComponent)
        assert createdFailedRefreshSystemComponent == self.failedRefreshSystemComponent
        assert createdFailedRefreshSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRefreshSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRefreshSystemComponent = FailedRefreshSystemComponent.__init_from_json__(self.failedRefreshSystemComponent.to_json())
        assert isinstance(createdFailedRefreshSystemComponent, FailedRefreshSystemComponent)
        assert createdFailedRefreshSystemComponent == self.failedRefreshSystemComponent

        with self.assertRaises(TypeError):
            FailedRefreshSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRefreshSystemComponent = FailedRefreshSystemComponent.__init_from_bytes__(self.failedRefreshSystemComponent.to_bytes())
        assert isinstance(createdFailedRefreshSystemComponent, FailedRefreshSystemComponent)
        assert createdFailedRefreshSystemComponent == self.failedRefreshSystemComponent

        with self.assertRaises(TypeError):
            FailedRefreshSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRefreshSystemComponent, attributeName, newValue)
            assert getattr(self.failedRefreshSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRefreshSystemComponent, attributeName, badValue)
            assert getattr(self.failedRefreshSystemComponent, attributeName) == newValue

            self.failedRefreshSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRefreshSystemComponent, attributeName, newValue)
            self.failedRefreshSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRefreshSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedRefreshSystemComponent, attributeName)
            setattr(self.failedRefreshSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedRefreshSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedRefreshSystemComponent.check_attributes_conformity() == False
            assert self.failedRefreshSystemComponent.isConform == False
            assert str(self.failedRefreshSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedRefreshSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedRefreshSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedRefreshSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRefreshSystemComponent.set_target_from_instance(source) == True
        assert self.failedRefreshSystemComponent.targetId == 55
        assert self.failedRefreshSystemComponent.targetClassUuid == source.uuid
        assert self.failedRefreshSystemComponent.targetClassName == source.className
        assert self.failedRefreshSystemComponent.targetClassId == 12
        assert self.failedRefreshSystemComponent.targetClassCode == 0x120
        assert self.failedRefreshSystemComponent.targetComponentName == source.componentName
        assert self.failedRefreshSystemComponent.targetComponentType == source.componentType
        assert self.failedRefreshSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedRefreshSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedRefreshSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedRefreshSystemComponent.set_target_from_instance(source) == False

        self.failedRefreshSystemComponent.lock()
        assert self.failedRefreshSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRefreshSystemComponent.set_target_from_component(source) == True
        assert self.failedRefreshSystemComponent.targetId == 55
        assert self.failedRefreshSystemComponent.targetClassUuid == source.uuid
        assert self.failedRefreshSystemComponent.targetClassName == source.className
        assert self.failedRefreshSystemComponent.targetClassId == 12
        assert self.failedRefreshSystemComponent.targetClassCode == 0x120
        assert self.failedRefreshSystemComponent.targetComponentName == source.componentName
        assert self.failedRefreshSystemComponent.targetComponentType == source.componentType
        assert self.failedRefreshSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedRefreshSystemComponent.set_target_from_component(badSource) == False
        assert self.failedRefreshSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedRefreshSystemComponent.set_target_from_component(source) == False

        self.failedRefreshSystemComponent.lock()
        assert self.failedRefreshSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRefreshSystemComponent.update({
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
        assert self.failedRefreshSystemComponent.targetComponentName == "new component"
        assert self.failedRefreshSystemComponent.targetComponentType == "soundCard"
        assert self.failedRefreshSystemComponent.targetSystemId == 8
        assert self.failedRefreshSystemComponent.targetId == 43
        assert self.failedRefreshSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedRefreshSystemComponent.targetClassName == "NewTarget"
        assert self.failedRefreshSystemComponent.targetClassId == 11
        assert self.failedRefreshSystemComponent.targetClassCode == 257
        assert self.failedRefreshSystemComponent.description == "updated"

        assert self.failedRefreshSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedRefreshSystemComponent.update("not_a_dict") == False
        assert self.failedRefreshSystemComponent.update({"readOnly": True}) == True
        assert self.failedRefreshSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRefreshSystemComponent.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedRefreshSystemComponent.checksum
        assert "checksum" not in self.failedRefreshSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRefreshSystemComponent(readOnly=False)
        assert target.from_dict(self.failedRefreshSystemComponent.to_dict()) == True
        assert target == self.failedRefreshSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRefreshSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRefreshSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRefreshSystemComponent)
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
        assert self.failedRefreshSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRefreshSystemComponent.uuid == "restored-uuid"
        assert self.failedRefreshSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRefreshSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRefreshSystemComponent.checksum
        assert self.failedRefreshSystemComponent.restore_identity({}) == False
        assert self.failedRefreshSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRefreshSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRefreshSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRefreshSystemComponent.clone()
            assert clone.uuid != self.failedRefreshSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRefreshSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRefreshSystemComponent = self.build_failedRefreshSystemComponent(readOnly=True)
        assert lockedFailedRefreshSystemComponent.unlock() == True
        assert lockedFailedRefreshSystemComponent.instanceVersion == 2
        assert lockedFailedRefreshSystemComponent.unlock() == False
        assert lockedFailedRefreshSystemComponent.instanceVersion == 2
