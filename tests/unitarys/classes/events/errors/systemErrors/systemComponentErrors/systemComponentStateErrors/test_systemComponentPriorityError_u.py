"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentPriorityError import *

class Test_systemComponentPriorityError_u(unittest.TestCase):
    """
        testing class of the SystemComponentPriorityError

            attribute:
                systemComponentPriorityError: class to test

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

    def build_systemComponentPriorityError(self, readOnly: bool = False):
        return SystemComponentPriorityError(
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
            eventType="systemComponentPriorityError",
            event="system component priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentPriorityError",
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
            self.systemComponentPriorityError = self.build_systemComponentPriorityError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentPriorityError, SystemComponentPriorityError)
        assert isinstance(self.systemComponentPriorityError, SystemComponentStateError)
        assert isinstance(self.systemComponentPriorityError, SystemComponentError)
        assert isinstance(self.systemComponentPriorityError, SystemComponentEvent)
        assert isinstance(self.systemComponentPriorityError, ClassStateError)
        assert isinstance(self.systemComponentPriorityError, ClassStateEvent)
        assert isinstance(self.systemComponentPriorityError, ClassError)
        assert isinstance(self.systemComponentPriorityError, ClassEvent)
        assert isinstance(self.systemComponentPriorityError, Error)
        assert isinstance(self.systemComponentPriorityError, Event)
        assert isinstance(self.systemComponentPriorityError, MainClass)
        assert isinstance(self.systemComponentPriorityError, Exception)

        assert self.systemComponentPriorityError.id == 1
        assert self.systemComponentPriorityError.stateName == "readOnly"
        assert self.systemComponentPriorityError.oldState == "False"
        assert self.systemComponentPriorityError.newState == "True"
        assert self.systemComponentPriorityError.targetComponentName == "test component"
        assert self.systemComponentPriorityError.targetComponentType == "graphicCard"
        assert self.systemComponentPriorityError.targetSystemId == 7
        assert self.systemComponentPriorityError.targetId == 42
        assert self.systemComponentPriorityError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentPriorityError.targetClassName == "TestTarget"
        assert self.systemComponentPriorityError.targetClassId == 10
        assert self.systemComponentPriorityError.targetClassCode == 256
        assert self.systemComponentPriorityError.eventType == "systemComponentPriorityError"
        assert self.systemComponentPriorityError.event == "system component priority error"
        assert self.systemComponentPriorityError.classType == "SystemComponentPriorityError"
        assert self.systemComponentPriorityError.className == "SystemComponentPriorityError"
        assert self.systemComponentPriorityError.isConform == True

    def test_creation(self):
        defaultSystemComponentPriorityError = SystemComponentPriorityError()
        assert defaultSystemComponentPriorityError.id == 0
        assert defaultSystemComponentPriorityError.readOnly == True
        assert defaultSystemComponentPriorityError.stateName == "priority"
        assert defaultSystemComponentPriorityError.oldState == "0"
        assert defaultSystemComponentPriorityError.newState == "3"
        assert defaultSystemComponentPriorityError.targetComponentName == ""
        assert defaultSystemComponentPriorityError.targetComponentType == ""
        assert defaultSystemComponentPriorityError.targetSystemId == 0
        assert defaultSystemComponentPriorityError.targetId == 0
        assert defaultSystemComponentPriorityError.targetClassUuid == ""
        assert defaultSystemComponentPriorityError.targetClassName == ""
        assert defaultSystemComponentPriorityError.targetClassId == 0
        assert defaultSystemComponentPriorityError.targetClassCode == 0
        assert defaultSystemComponentPriorityError.eventType == "systemComponentStateError"
        assert defaultSystemComponentPriorityError.event == "system component priority error"
        assert defaultSystemComponentPriorityError.eventCode == 403
        assert defaultSystemComponentPriorityError.eventLevel == 2
        assert defaultSystemComponentPriorityError.classType == "SystemComponentPriorityError"
        assert defaultSystemComponentPriorityError.className == "SystemComponentPriorityError"
        assert defaultSystemComponentPriorityError.isConform == True

        with self.assertRaises(SystemComponentPriorityError):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(ClassStateError):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(Error):
            raise defaultSystemComponentPriorityError
        with self.assertRaises(Event):
            raise defaultSystemComponentPriorityError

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
                SystemComponentPriorityError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentPriorityError.to_dict()
        createdSystemComponentPriorityError = SystemComponentPriorityError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentPriorityError, SystemComponentPriorityError)
        assert createdSystemComponentPriorityError == self.systemComponentPriorityError
        assert createdSystemComponentPriorityError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentPriorityError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentPriorityError = SystemComponentPriorityError.__init_from_json__(self.systemComponentPriorityError.to_json())
        assert isinstance(createdSystemComponentPriorityError, SystemComponentPriorityError)
        assert createdSystemComponentPriorityError == self.systemComponentPriorityError

        with self.assertRaises(TypeError):
            SystemComponentPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentPriorityError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentPriorityError = SystemComponentPriorityError.__init_from_bytes__(self.systemComponentPriorityError.to_bytes())
        assert isinstance(createdSystemComponentPriorityError, SystemComponentPriorityError)
        assert createdSystemComponentPriorityError == self.systemComponentPriorityError

        with self.assertRaises(TypeError):
            SystemComponentPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentPriorityError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentPriorityError, attributeName, newValue)
            assert getattr(self.systemComponentPriorityError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentPriorityError, attributeName, badValue)
            assert getattr(self.systemComponentPriorityError, attributeName) == newValue

            self.systemComponentPriorityError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentPriorityError, attributeName, newValue)
            self.systemComponentPriorityError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentPriorityError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentPriorityError, attributeName)
            setattr(self.systemComponentPriorityError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentPriorityError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentPriorityError.check_attributes_conformity() == False
            assert self.systemComponentPriorityError.isConform == False
            assert str(self.systemComponentPriorityError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentPriorityError, f"_{attributeName}", value)
            assert getattr(self.systemComponentPriorityError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentPriorityError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentPriorityError.set_target_from_instance(source) == True
        assert self.systemComponentPriorityError.targetId == 55
        assert self.systemComponentPriorityError.targetClassUuid == source.uuid
        assert self.systemComponentPriorityError.targetClassName == source.className
        assert self.systemComponentPriorityError.targetClassId == 12
        assert self.systemComponentPriorityError.targetClassCode == 0x120
        assert self.systemComponentPriorityError.targetComponentName == source.componentName
        assert self.systemComponentPriorityError.targetComponentType == source.componentType
        assert self.systemComponentPriorityError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentPriorityError.set_target_from_instance(badSource) == False
        assert self.systemComponentPriorityError.targetId == 55

        source._componentName = 123
        assert self.systemComponentPriorityError.set_target_from_instance(source) == False

        self.systemComponentPriorityError.lock()
        assert self.systemComponentPriorityError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentPriorityError.set_target_from_component(source) == True
        assert self.systemComponentPriorityError.targetId == 55
        assert self.systemComponentPriorityError.targetClassUuid == source.uuid
        assert self.systemComponentPriorityError.targetClassName == source.className
        assert self.systemComponentPriorityError.targetClassId == 12
        assert self.systemComponentPriorityError.targetClassCode == 0x120
        assert self.systemComponentPriorityError.targetComponentName == source.componentName
        assert self.systemComponentPriorityError.targetComponentType == source.componentType
        assert self.systemComponentPriorityError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentPriorityError.set_target_from_component(badSource) == False
        assert self.systemComponentPriorityError.targetId == 55

        source._componentName = 123
        assert self.systemComponentPriorityError.set_target_from_component(source) == False

        self.systemComponentPriorityError.lock()
        assert self.systemComponentPriorityError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentPriorityError.update({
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
        assert self.systemComponentPriorityError.stateName == "isActive"
        assert self.systemComponentPriorityError.oldState == "old"
        assert self.systemComponentPriorityError.newState == "new"
        assert self.systemComponentPriorityError.targetComponentName == "new component"
        assert self.systemComponentPriorityError.targetComponentType == "soundCard"
        assert self.systemComponentPriorityError.targetSystemId == 8
        assert self.systemComponentPriorityError.targetId == 43
        assert self.systemComponentPriorityError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentPriorityError.targetClassName == "NewTarget"
        assert self.systemComponentPriorityError.targetClassId == 11
        assert self.systemComponentPriorityError.targetClassCode == 257
        assert self.systemComponentPriorityError.description == "updated"

        assert self.systemComponentPriorityError.update({"unknownKey": 1}) == False
        assert self.systemComponentPriorityError.update("not_a_dict") == False
        assert self.systemComponentPriorityError.update({"readOnly": True}) == True
        assert self.systemComponentPriorityError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentPriorityError.to_dict()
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
        assert data["checksum"] == self.systemComponentPriorityError.checksum
        assert "checksum" not in self.systemComponentPriorityError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentPriorityError(readOnly=False)
        assert target.from_dict(self.systemComponentPriorityError.to_dict()) == True
        assert target == self.systemComponentPriorityError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentPriorityError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentPriorityError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentPriorityError)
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
        assert self.systemComponentPriorityError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentPriorityError.uuid == "restored-uuid"
        assert self.systemComponentPriorityError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentPriorityError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentPriorityError.checksum
        assert self.systemComponentPriorityError.restore_identity({}) == False
        assert self.systemComponentPriorityError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentPriorityError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentPriorityError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentPriorityError.clone()
            assert clone.uuid != self.systemComponentPriorityError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentPriorityError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentPriorityError = self.build_systemComponentPriorityError(readOnly=True)
        assert lockedSystemComponentPriorityError.unlock() == True
        assert lockedSystemComponentPriorityError.instanceVersion == 2
        assert lockedSystemComponentPriorityError.unlock() == False
        assert lockedSystemComponentPriorityError.instanceVersion == 2
