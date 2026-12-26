"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedActivateSystemComponent import *

class Test_failedActivateSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedActivateSystemComponent

            attribute:
                failedActivateSystemComponent: class to test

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

    def build_failedActivateSystemComponent(self, readOnly: bool = False):
        return FailedActivateSystemComponent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedActivateSystemComponent",
            event="failed activate system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateSystemComponent",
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
            self.failedActivateSystemComponent = self.build_failedActivateSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedActivateSystemComponent, FailedActivateSystemComponent)
        assert isinstance(self.failedActivateSystemComponent, SystemComponentStateError)
        assert isinstance(self.failedActivateSystemComponent, SystemComponentError)
        assert isinstance(self.failedActivateSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedActivateSystemComponent, ClassStateError)
        assert isinstance(self.failedActivateSystemComponent, ClassStateEvent)
        assert isinstance(self.failedActivateSystemComponent, ClassError)
        assert isinstance(self.failedActivateSystemComponent, ClassEvent)
        assert isinstance(self.failedActivateSystemComponent, Error)
        assert isinstance(self.failedActivateSystemComponent, Event)
        assert isinstance(self.failedActivateSystemComponent, MainClass)
        assert isinstance(self.failedActivateSystemComponent, Exception)

        assert self.failedActivateSystemComponent.id == 1
        assert self.failedActivateSystemComponent.stateName == "readOnly"
        assert self.failedActivateSystemComponent.oldState == "False"
        assert self.failedActivateSystemComponent.newState == "True"
        assert self.failedActivateSystemComponent.targetComponentName == "test component"
        assert self.failedActivateSystemComponent.targetComponentType == "graphicCard"
        assert self.failedActivateSystemComponent.targetSystemId == 7
        assert self.failedActivateSystemComponent.targetId == 42
        assert self.failedActivateSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedActivateSystemComponent.targetClassName == "TestTarget"
        assert self.failedActivateSystemComponent.targetClassId == 10
        assert self.failedActivateSystemComponent.targetClassCode == 256
        assert self.failedActivateSystemComponent.eventType == "failedActivateSystemComponent"
        assert self.failedActivateSystemComponent.event == "failed activate system component"
        assert self.failedActivateSystemComponent.classType == "FailedActivateSystemComponent"
        assert self.failedActivateSystemComponent.className == "FailedActivateSystemComponent"
        assert self.failedActivateSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedActivateSystemComponent = FailedActivateSystemComponent()
        assert defaultFailedActivateSystemComponent.id == 0
        assert defaultFailedActivateSystemComponent.readOnly == True
        assert defaultFailedActivateSystemComponent.stateName == "isActive"
        assert defaultFailedActivateSystemComponent.oldState == "False"
        assert defaultFailedActivateSystemComponent.newState == "True"
        assert defaultFailedActivateSystemComponent.targetComponentName == ""
        assert defaultFailedActivateSystemComponent.targetComponentType == ""
        assert defaultFailedActivateSystemComponent.targetSystemId == 0
        assert defaultFailedActivateSystemComponent.targetId == 0
        assert defaultFailedActivateSystemComponent.targetClassUuid == ""
        assert defaultFailedActivateSystemComponent.targetClassName == ""
        assert defaultFailedActivateSystemComponent.targetClassId == 0
        assert defaultFailedActivateSystemComponent.targetClassCode == 0
        assert defaultFailedActivateSystemComponent.eventType == "systemComponentStateError"
        assert defaultFailedActivateSystemComponent.event == "failed activate system component"
        assert defaultFailedActivateSystemComponent.eventCode == 500
        assert defaultFailedActivateSystemComponent.eventLevel == 2
        assert defaultFailedActivateSystemComponent.classType == "FailedActivateSystemComponent"
        assert defaultFailedActivateSystemComponent.className == "FailedActivateSystemComponent"
        assert defaultFailedActivateSystemComponent.isConform == True

        with self.assertRaises(FailedActivateSystemComponent):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(ClassStateError):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedActivateSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedActivateSystemComponent

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                FailedActivateSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedActivateSystemComponent.to_dict()
        createdFailedActivateSystemComponent = FailedActivateSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedActivateSystemComponent, FailedActivateSystemComponent)
        assert createdFailedActivateSystemComponent == self.failedActivateSystemComponent
        assert createdFailedActivateSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedActivateSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedActivateSystemComponent = FailedActivateSystemComponent.__init_from_json__(self.failedActivateSystemComponent.to_json())
        assert isinstance(createdFailedActivateSystemComponent, FailedActivateSystemComponent)
        assert createdFailedActivateSystemComponent == self.failedActivateSystemComponent

        with self.assertRaises(TypeError):
            FailedActivateSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedActivateSystemComponent = FailedActivateSystemComponent.__init_from_bytes__(self.failedActivateSystemComponent.to_bytes())
        assert isinstance(createdFailedActivateSystemComponent, FailedActivateSystemComponent)
        assert createdFailedActivateSystemComponent == self.failedActivateSystemComponent

        with self.assertRaises(TypeError):
            FailedActivateSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedActivateSystemComponent, attributeName, newValue)
            assert getattr(self.failedActivateSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateSystemComponent, attributeName, badValue)
            assert getattr(self.failedActivateSystemComponent, attributeName) == newValue

            self.failedActivateSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedActivateSystemComponent, attributeName, newValue)
            self.failedActivateSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedActivateSystemComponent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedActivateSystemComponent, attributeName)
            setattr(self.failedActivateSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedActivateSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedActivateSystemComponent.check_attributes_conformity() == False
            assert self.failedActivateSystemComponent.isConform == False
            assert str(self.failedActivateSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedActivateSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedActivateSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedActivateSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedActivateSystemComponent.set_target_from_instance(source) == True
        assert self.failedActivateSystemComponent.targetId == 55
        assert self.failedActivateSystemComponent.targetClassUuid == source.uuid
        assert self.failedActivateSystemComponent.targetClassName == source.className
        assert self.failedActivateSystemComponent.targetClassId == 12
        assert self.failedActivateSystemComponent.targetClassCode == 0x120
        assert self.failedActivateSystemComponent.targetComponentName == source.componentName
        assert self.failedActivateSystemComponent.targetComponentType == source.componentType
        assert self.failedActivateSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedActivateSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedActivateSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedActivateSystemComponent.set_target_from_instance(source) == False

        self.failedActivateSystemComponent.lock()
        assert self.failedActivateSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedActivateSystemComponent.set_target_from_component(source) == True
        assert self.failedActivateSystemComponent.targetId == 55
        assert self.failedActivateSystemComponent.targetClassUuid == source.uuid
        assert self.failedActivateSystemComponent.targetClassName == source.className
        assert self.failedActivateSystemComponent.targetClassId == 12
        assert self.failedActivateSystemComponent.targetClassCode == 0x120
        assert self.failedActivateSystemComponent.targetComponentName == source.componentName
        assert self.failedActivateSystemComponent.targetComponentType == source.componentType
        assert self.failedActivateSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedActivateSystemComponent.set_target_from_component(badSource) == False
        assert self.failedActivateSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedActivateSystemComponent.set_target_from_component(source) == False

        self.failedActivateSystemComponent.lock()
        assert self.failedActivateSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedActivateSystemComponent.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.failedActivateSystemComponent.stateName == "isActive"
        assert self.failedActivateSystemComponent.oldState == "old"
        assert self.failedActivateSystemComponent.newState == "new"
        assert self.failedActivateSystemComponent.targetComponentName == "new component"
        assert self.failedActivateSystemComponent.targetComponentType == "soundCard"
        assert self.failedActivateSystemComponent.targetSystemId == 8
        assert self.failedActivateSystemComponent.targetId == 43
        assert self.failedActivateSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedActivateSystemComponent.targetClassName == "NewTarget"
        assert self.failedActivateSystemComponent.targetClassId == 11
        assert self.failedActivateSystemComponent.targetClassCode == 257
        assert self.failedActivateSystemComponent.description == "updated"

        assert self.failedActivateSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedActivateSystemComponent.update("not_a_dict") == False
        assert self.failedActivateSystemComponent.update({"readOnly": True}) == True
        assert self.failedActivateSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedActivateSystemComponent.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedActivateSystemComponent.checksum
        assert "checksum" not in self.failedActivateSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedActivateSystemComponent(readOnly=False)
        assert target.from_dict(self.failedActivateSystemComponent.to_dict()) == True
        assert target == self.failedActivateSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedActivateSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedActivateSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedActivateSystemComponent)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.failedActivateSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedActivateSystemComponent.uuid == "restored-uuid"
        assert self.failedActivateSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedActivateSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedActivateSystemComponent.checksum
        assert self.failedActivateSystemComponent.restore_identity({}) == False
        assert self.failedActivateSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedActivateSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedActivateSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedActivateSystemComponent.clone()
            assert clone.uuid != self.failedActivateSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedActivateSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedActivateSystemComponent = self.build_failedActivateSystemComponent(readOnly=True)
        assert lockedFailedActivateSystemComponent.unlock() == True
        assert lockedFailedActivateSystemComponent.instanceVersion == 2
        assert lockedFailedActivateSystemComponent.unlock() == False
        assert lockedFailedActivateSystemComponent.instanceVersion == 2
