"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedLockSystemComponent import *

class Test_failedLockSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedLockSystemComponent

            attribute:
                failedLockSystemComponent: class to test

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

    def build_failedLockSystemComponent(self, readOnly: bool = False):
        return FailedLockSystemComponent(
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
            eventType="failedLockSystemComponent",
            event="failed lock system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLockSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLockSystemComponent",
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
            self.failedLockSystemComponent = self.build_failedLockSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLockSystemComponent, FailedLockSystemComponent)
        assert isinstance(self.failedLockSystemComponent, SystemComponentStateError)
        assert isinstance(self.failedLockSystemComponent, SystemComponentError)
        assert isinstance(self.failedLockSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedLockSystemComponent, ClassStateError)
        assert isinstance(self.failedLockSystemComponent, ClassStateEvent)
        assert isinstance(self.failedLockSystemComponent, ClassError)
        assert isinstance(self.failedLockSystemComponent, ClassEvent)
        assert isinstance(self.failedLockSystemComponent, Error)
        assert isinstance(self.failedLockSystemComponent, Event)
        assert isinstance(self.failedLockSystemComponent, MainClass)
        assert isinstance(self.failedLockSystemComponent, Exception)

        assert self.failedLockSystemComponent.id == 1
        assert self.failedLockSystemComponent.stateName == "readOnly"
        assert self.failedLockSystemComponent.oldState == "False"
        assert self.failedLockSystemComponent.newState == "True"
        assert self.failedLockSystemComponent.targetComponentName == "test component"
        assert self.failedLockSystemComponent.targetComponentType == "graphicCard"
        assert self.failedLockSystemComponent.targetSystemId == 7
        assert self.failedLockSystemComponent.targetId == 42
        assert self.failedLockSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLockSystemComponent.targetClassName == "TestTarget"
        assert self.failedLockSystemComponent.targetClassId == 10
        assert self.failedLockSystemComponent.targetClassCode == 256
        assert self.failedLockSystemComponent.eventType == "failedLockSystemComponent"
        assert self.failedLockSystemComponent.event == "failed lock system component"
        assert self.failedLockSystemComponent.classType == "FailedLockSystemComponent"
        assert self.failedLockSystemComponent.className == "FailedLockSystemComponent"
        assert self.failedLockSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedLockSystemComponent = FailedLockSystemComponent()
        assert defaultFailedLockSystemComponent.id == 0
        assert defaultFailedLockSystemComponent.readOnly == True
        assert defaultFailedLockSystemComponent.stateName == "readOnly"
        assert defaultFailedLockSystemComponent.oldState == "False"
        assert defaultFailedLockSystemComponent.newState == "True"
        assert defaultFailedLockSystemComponent.targetComponentName == ""
        assert defaultFailedLockSystemComponent.targetComponentType == ""
        assert defaultFailedLockSystemComponent.targetSystemId == 0
        assert defaultFailedLockSystemComponent.targetId == 0
        assert defaultFailedLockSystemComponent.targetClassUuid == ""
        assert defaultFailedLockSystemComponent.targetClassName == ""
        assert defaultFailedLockSystemComponent.targetClassId == 0
        assert defaultFailedLockSystemComponent.targetClassCode == 0
        assert defaultFailedLockSystemComponent.eventType == "systemComponentStateError"
        assert defaultFailedLockSystemComponent.event == "failed lock system component"
        assert defaultFailedLockSystemComponent.eventCode == 500
        assert defaultFailedLockSystemComponent.eventLevel == 2
        assert defaultFailedLockSystemComponent.classType == "FailedLockSystemComponent"
        assert defaultFailedLockSystemComponent.className == "FailedLockSystemComponent"
        assert defaultFailedLockSystemComponent.isConform == True

        with self.assertRaises(FailedLockSystemComponent):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(ClassStateError):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedLockSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedLockSystemComponent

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
                FailedLockSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLockSystemComponent.to_dict()
        createdFailedLockSystemComponent = FailedLockSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedLockSystemComponent, FailedLockSystemComponent)
        assert createdFailedLockSystemComponent == self.failedLockSystemComponent
        assert createdFailedLockSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLockSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLockSystemComponent = FailedLockSystemComponent.__init_from_json__(self.failedLockSystemComponent.to_json())
        assert isinstance(createdFailedLockSystemComponent, FailedLockSystemComponent)
        assert createdFailedLockSystemComponent == self.failedLockSystemComponent

        with self.assertRaises(TypeError):
            FailedLockSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLockSystemComponent = FailedLockSystemComponent.__init_from_bytes__(self.failedLockSystemComponent.to_bytes())
        assert isinstance(createdFailedLockSystemComponent, FailedLockSystemComponent)
        assert createdFailedLockSystemComponent == self.failedLockSystemComponent

        with self.assertRaises(TypeError):
            FailedLockSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLockSystemComponent, attributeName, newValue)
            assert getattr(self.failedLockSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockSystemComponent, attributeName, badValue)
            assert getattr(self.failedLockSystemComponent, attributeName) == newValue

            self.failedLockSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLockSystemComponent, attributeName, newValue)
            self.failedLockSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLockSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedLockSystemComponent, attributeName)
            setattr(self.failedLockSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedLockSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedLockSystemComponent.check_attributes_conformity() == False
            assert self.failedLockSystemComponent.isConform == False
            assert str(self.failedLockSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedLockSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedLockSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedLockSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLockSystemComponent.set_target_from_instance(source) == True
        assert self.failedLockSystemComponent.targetId == 55
        assert self.failedLockSystemComponent.targetClassUuid == source.uuid
        assert self.failedLockSystemComponent.targetClassName == source.className
        assert self.failedLockSystemComponent.targetClassId == 12
        assert self.failedLockSystemComponent.targetClassCode == 0x120
        assert self.failedLockSystemComponent.targetComponentName == source.componentName
        assert self.failedLockSystemComponent.targetComponentType == source.componentType
        assert self.failedLockSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedLockSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedLockSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedLockSystemComponent.set_target_from_instance(source) == False

        self.failedLockSystemComponent.lock()
        assert self.failedLockSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLockSystemComponent.set_target_from_component(source) == True
        assert self.failedLockSystemComponent.targetId == 55
        assert self.failedLockSystemComponent.targetClassUuid == source.uuid
        assert self.failedLockSystemComponent.targetClassName == source.className
        assert self.failedLockSystemComponent.targetClassId == 12
        assert self.failedLockSystemComponent.targetClassCode == 0x120
        assert self.failedLockSystemComponent.targetComponentName == source.componentName
        assert self.failedLockSystemComponent.targetComponentType == source.componentType
        assert self.failedLockSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedLockSystemComponent.set_target_from_component(badSource) == False
        assert self.failedLockSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedLockSystemComponent.set_target_from_component(source) == False

        self.failedLockSystemComponent.lock()
        assert self.failedLockSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLockSystemComponent.update({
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
        assert self.failedLockSystemComponent.stateName == "isActive"
        assert self.failedLockSystemComponent.oldState == "old"
        assert self.failedLockSystemComponent.newState == "new"
        assert self.failedLockSystemComponent.targetComponentName == "new component"
        assert self.failedLockSystemComponent.targetComponentType == "soundCard"
        assert self.failedLockSystemComponent.targetSystemId == 8
        assert self.failedLockSystemComponent.targetId == 43
        assert self.failedLockSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedLockSystemComponent.targetClassName == "NewTarget"
        assert self.failedLockSystemComponent.targetClassId == 11
        assert self.failedLockSystemComponent.targetClassCode == 257
        assert self.failedLockSystemComponent.description == "updated"

        assert self.failedLockSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedLockSystemComponent.update("not_a_dict") == False
        assert self.failedLockSystemComponent.update({"readOnly": True}) == True
        assert self.failedLockSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLockSystemComponent.to_dict()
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
        assert data["checksum"] == self.failedLockSystemComponent.checksum
        assert "checksum" not in self.failedLockSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLockSystemComponent(readOnly=False)
        assert target.from_dict(self.failedLockSystemComponent.to_dict()) == True
        assert target == self.failedLockSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLockSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLockSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLockSystemComponent)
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
        assert self.failedLockSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLockSystemComponent.uuid == "restored-uuid"
        assert self.failedLockSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLockSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLockSystemComponent.checksum
        assert self.failedLockSystemComponent.restore_identity({}) == False
        assert self.failedLockSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLockSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLockSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLockSystemComponent.clone()
            assert clone.uuid != self.failedLockSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLockSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLockSystemComponent = self.build_failedLockSystemComponent(readOnly=True)
        assert lockedFailedLockSystemComponent.unlock() == True
        assert lockedFailedLockSystemComponent.instanceVersion == 2
        assert lockedFailedLockSystemComponent.unlock() == False
        assert lockedFailedLockSystemComponent.instanceVersion == 2
