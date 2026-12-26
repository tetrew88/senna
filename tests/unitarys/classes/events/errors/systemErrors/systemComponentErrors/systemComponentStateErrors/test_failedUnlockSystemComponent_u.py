"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedUnlockSystemComponent import *

class Test_failedUnlockSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedUnlockSystemComponent

            attribute:
                failedUnlockSystemComponent: class to test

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

    def build_failedUnlockSystemComponent(self, readOnly: bool = False):
        return FailedUnlockSystemComponent(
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
            eventType="failedUnlockSystemComponent",
            event="failed unlock system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockSystemComponent",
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
            self.failedUnlockSystemComponent = self.build_failedUnlockSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnlockSystemComponent, FailedUnlockSystemComponent)
        assert isinstance(self.failedUnlockSystemComponent, SystemComponentStateError)
        assert isinstance(self.failedUnlockSystemComponent, SystemComponentError)
        assert isinstance(self.failedUnlockSystemComponent, SystemComponentEvent)
        assert isinstance(self.failedUnlockSystemComponent, ClassStateError)
        assert isinstance(self.failedUnlockSystemComponent, ClassStateEvent)
        assert isinstance(self.failedUnlockSystemComponent, ClassError)
        assert isinstance(self.failedUnlockSystemComponent, ClassEvent)
        assert isinstance(self.failedUnlockSystemComponent, Error)
        assert isinstance(self.failedUnlockSystemComponent, Event)
        assert isinstance(self.failedUnlockSystemComponent, MainClass)
        assert isinstance(self.failedUnlockSystemComponent, Exception)

        assert self.failedUnlockSystemComponent.id == 1
        assert self.failedUnlockSystemComponent.stateName == "readOnly"
        assert self.failedUnlockSystemComponent.oldState == "False"
        assert self.failedUnlockSystemComponent.newState == "True"
        assert self.failedUnlockSystemComponent.targetComponentName == "test component"
        assert self.failedUnlockSystemComponent.targetComponentType == "graphicCard"
        assert self.failedUnlockSystemComponent.targetSystemId == 7
        assert self.failedUnlockSystemComponent.targetId == 42
        assert self.failedUnlockSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnlockSystemComponent.targetClassName == "TestTarget"
        assert self.failedUnlockSystemComponent.targetClassId == 10
        assert self.failedUnlockSystemComponent.targetClassCode == 256
        assert self.failedUnlockSystemComponent.eventType == "failedUnlockSystemComponent"
        assert self.failedUnlockSystemComponent.event == "failed unlock system component"
        assert self.failedUnlockSystemComponent.classType == "FailedUnlockSystemComponent"
        assert self.failedUnlockSystemComponent.className == "FailedUnlockSystemComponent"
        assert self.failedUnlockSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedUnlockSystemComponent = FailedUnlockSystemComponent()
        assert defaultFailedUnlockSystemComponent.id == 0
        assert defaultFailedUnlockSystemComponent.readOnly == True
        assert defaultFailedUnlockSystemComponent.stateName == "readOnly"
        assert defaultFailedUnlockSystemComponent.oldState == "True"
        assert defaultFailedUnlockSystemComponent.newState == "False"
        assert defaultFailedUnlockSystemComponent.targetComponentName == ""
        assert defaultFailedUnlockSystemComponent.targetComponentType == ""
        assert defaultFailedUnlockSystemComponent.targetSystemId == 0
        assert defaultFailedUnlockSystemComponent.targetId == 0
        assert defaultFailedUnlockSystemComponent.targetClassUuid == ""
        assert defaultFailedUnlockSystemComponent.targetClassName == ""
        assert defaultFailedUnlockSystemComponent.targetClassId == 0
        assert defaultFailedUnlockSystemComponent.targetClassCode == 0
        assert defaultFailedUnlockSystemComponent.eventType == "systemComponentStateError"
        assert defaultFailedUnlockSystemComponent.event == "failed unlock system component"
        assert defaultFailedUnlockSystemComponent.eventCode == 500
        assert defaultFailedUnlockSystemComponent.eventLevel == 2
        assert defaultFailedUnlockSystemComponent.classType == "FailedUnlockSystemComponent"
        assert defaultFailedUnlockSystemComponent.className == "FailedUnlockSystemComponent"
        assert defaultFailedUnlockSystemComponent.isConform == True

        with self.assertRaises(FailedUnlockSystemComponent):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(ClassStateError):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedUnlockSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedUnlockSystemComponent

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
                FailedUnlockSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnlockSystemComponent.to_dict()
        createdFailedUnlockSystemComponent = FailedUnlockSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnlockSystemComponent, FailedUnlockSystemComponent)
        assert createdFailedUnlockSystemComponent == self.failedUnlockSystemComponent
        assert createdFailedUnlockSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnlockSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnlockSystemComponent = FailedUnlockSystemComponent.__init_from_json__(self.failedUnlockSystemComponent.to_json())
        assert isinstance(createdFailedUnlockSystemComponent, FailedUnlockSystemComponent)
        assert createdFailedUnlockSystemComponent == self.failedUnlockSystemComponent

        with self.assertRaises(TypeError):
            FailedUnlockSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnlockSystemComponent = FailedUnlockSystemComponent.__init_from_bytes__(self.failedUnlockSystemComponent.to_bytes())
        assert isinstance(createdFailedUnlockSystemComponent, FailedUnlockSystemComponent)
        assert createdFailedUnlockSystemComponent == self.failedUnlockSystemComponent

        with self.assertRaises(TypeError):
            FailedUnlockSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnlockSystemComponent, attributeName, newValue)
            assert getattr(self.failedUnlockSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnlockSystemComponent, attributeName, badValue)
            assert getattr(self.failedUnlockSystemComponent, attributeName) == newValue

            self.failedUnlockSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnlockSystemComponent, attributeName, newValue)
            self.failedUnlockSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnlockSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedUnlockSystemComponent, attributeName)
            setattr(self.failedUnlockSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedUnlockSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedUnlockSystemComponent.check_attributes_conformity() == False
            assert self.failedUnlockSystemComponent.isConform == False
            assert str(self.failedUnlockSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedUnlockSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedUnlockSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedUnlockSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnlockSystemComponent.set_target_from_instance(source) == True
        assert self.failedUnlockSystemComponent.targetId == 55
        assert self.failedUnlockSystemComponent.targetClassUuid == source.uuid
        assert self.failedUnlockSystemComponent.targetClassName == source.className
        assert self.failedUnlockSystemComponent.targetClassId == 12
        assert self.failedUnlockSystemComponent.targetClassCode == 0x120
        assert self.failedUnlockSystemComponent.targetComponentName == source.componentName
        assert self.failedUnlockSystemComponent.targetComponentType == source.componentType
        assert self.failedUnlockSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUnlockSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedUnlockSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedUnlockSystemComponent.set_target_from_instance(source) == False

        self.failedUnlockSystemComponent.lock()
        assert self.failedUnlockSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnlockSystemComponent.set_target_from_component(source) == True
        assert self.failedUnlockSystemComponent.targetId == 55
        assert self.failedUnlockSystemComponent.targetClassUuid == source.uuid
        assert self.failedUnlockSystemComponent.targetClassName == source.className
        assert self.failedUnlockSystemComponent.targetClassId == 12
        assert self.failedUnlockSystemComponent.targetClassCode == 0x120
        assert self.failedUnlockSystemComponent.targetComponentName == source.componentName
        assert self.failedUnlockSystemComponent.targetComponentType == source.componentType
        assert self.failedUnlockSystemComponent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUnlockSystemComponent.set_target_from_component(badSource) == False
        assert self.failedUnlockSystemComponent.targetId == 55

        source._componentName = 123
        assert self.failedUnlockSystemComponent.set_target_from_component(source) == False

        self.failedUnlockSystemComponent.lock()
        assert self.failedUnlockSystemComponent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnlockSystemComponent.update({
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
        assert self.failedUnlockSystemComponent.stateName == "isActive"
        assert self.failedUnlockSystemComponent.oldState == "old"
        assert self.failedUnlockSystemComponent.newState == "new"
        assert self.failedUnlockSystemComponent.targetComponentName == "new component"
        assert self.failedUnlockSystemComponent.targetComponentType == "soundCard"
        assert self.failedUnlockSystemComponent.targetSystemId == 8
        assert self.failedUnlockSystemComponent.targetId == 43
        assert self.failedUnlockSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedUnlockSystemComponent.targetClassName == "NewTarget"
        assert self.failedUnlockSystemComponent.targetClassId == 11
        assert self.failedUnlockSystemComponent.targetClassCode == 257
        assert self.failedUnlockSystemComponent.description == "updated"

        assert self.failedUnlockSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedUnlockSystemComponent.update("not_a_dict") == False
        assert self.failedUnlockSystemComponent.update({"readOnly": True}) == True
        assert self.failedUnlockSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnlockSystemComponent.to_dict()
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
        assert data["checksum"] == self.failedUnlockSystemComponent.checksum
        assert "checksum" not in self.failedUnlockSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnlockSystemComponent(readOnly=False)
        assert target.from_dict(self.failedUnlockSystemComponent.to_dict()) == True
        assert target == self.failedUnlockSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnlockSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnlockSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnlockSystemComponent)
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
        assert self.failedUnlockSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnlockSystemComponent.uuid == "restored-uuid"
        assert self.failedUnlockSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnlockSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnlockSystemComponent.checksum
        assert self.failedUnlockSystemComponent.restore_identity({}) == False
        assert self.failedUnlockSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnlockSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnlockSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnlockSystemComponent.clone()
            assert clone.uuid != self.failedUnlockSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnlockSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnlockSystemComponent = self.build_failedUnlockSystemComponent(readOnly=True)
        assert lockedFailedUnlockSystemComponent.unlock() == True
        assert lockedFailedUnlockSystemComponent.instanceVersion == 2
        assert lockedFailedUnlockSystemComponent.unlock() == False
        assert lockedFailedUnlockSystemComponent.instanceVersion == 2
