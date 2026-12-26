"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentUnlockedError import *

class Test_systemComponentUnlockedError_u(unittest.TestCase):
    """
        testing class of the SystemComponentUnlockedError

            attribute:
                systemComponentUnlockedError: class to test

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

    def build_systemComponentUnlockedError(self, readOnly: bool = False):
        return SystemComponentUnlockedError(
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
            eventType="systemComponentUnlockedError",
            event="system component unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentUnlockedError",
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
            self.systemComponentUnlockedError = self.build_systemComponentUnlockedError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentUnlockedError, SystemComponentUnlockedError)
        assert isinstance(self.systemComponentUnlockedError, SystemComponentStateError)
        assert isinstance(self.systemComponentUnlockedError, SystemComponentError)
        assert isinstance(self.systemComponentUnlockedError, SystemComponentEvent)
        assert isinstance(self.systemComponentUnlockedError, ClassStateError)
        assert isinstance(self.systemComponentUnlockedError, ClassStateEvent)
        assert isinstance(self.systemComponentUnlockedError, ClassError)
        assert isinstance(self.systemComponentUnlockedError, ClassEvent)
        assert isinstance(self.systemComponentUnlockedError, Error)
        assert isinstance(self.systemComponentUnlockedError, Event)
        assert isinstance(self.systemComponentUnlockedError, MainClass)
        assert isinstance(self.systemComponentUnlockedError, Exception)

        assert self.systemComponentUnlockedError.id == 1
        assert self.systemComponentUnlockedError.stateName == "readOnly"
        assert self.systemComponentUnlockedError.oldState == "False"
        assert self.systemComponentUnlockedError.newState == "True"
        assert self.systemComponentUnlockedError.targetComponentName == "test component"
        assert self.systemComponentUnlockedError.targetComponentType == "graphicCard"
        assert self.systemComponentUnlockedError.targetSystemId == 7
        assert self.systemComponentUnlockedError.targetId == 42
        assert self.systemComponentUnlockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentUnlockedError.targetClassName == "TestTarget"
        assert self.systemComponentUnlockedError.targetClassId == 10
        assert self.systemComponentUnlockedError.targetClassCode == 256
        assert self.systemComponentUnlockedError.eventType == "systemComponentUnlockedError"
        assert self.systemComponentUnlockedError.event == "system component unlocked error"
        assert self.systemComponentUnlockedError.classType == "SystemComponentUnlockedError"
        assert self.systemComponentUnlockedError.className == "SystemComponentUnlockedError"
        assert self.systemComponentUnlockedError.isConform == True

    def test_creation(self):
        defaultSystemComponentUnlockedError = SystemComponentUnlockedError()
        assert defaultSystemComponentUnlockedError.id == 0
        assert defaultSystemComponentUnlockedError.readOnly == True
        assert defaultSystemComponentUnlockedError.stateName == "readOnly"
        assert defaultSystemComponentUnlockedError.oldState == "False"
        assert defaultSystemComponentUnlockedError.newState == "True"
        assert defaultSystemComponentUnlockedError.targetComponentName == ""
        assert defaultSystemComponentUnlockedError.targetComponentType == ""
        assert defaultSystemComponentUnlockedError.targetSystemId == 0
        assert defaultSystemComponentUnlockedError.targetId == 0
        assert defaultSystemComponentUnlockedError.targetClassUuid == ""
        assert defaultSystemComponentUnlockedError.targetClassName == ""
        assert defaultSystemComponentUnlockedError.targetClassId == 0
        assert defaultSystemComponentUnlockedError.targetClassCode == 0
        assert defaultSystemComponentUnlockedError.eventType == "systemComponentStateError"
        assert defaultSystemComponentUnlockedError.event == "system component unlocked error"
        assert defaultSystemComponentUnlockedError.eventCode == 409
        assert defaultSystemComponentUnlockedError.eventLevel == 2
        assert defaultSystemComponentUnlockedError.classType == "SystemComponentUnlockedError"
        assert defaultSystemComponentUnlockedError.className == "SystemComponentUnlockedError"
        assert defaultSystemComponentUnlockedError.isConform == True

        with self.assertRaises(SystemComponentUnlockedError):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(ClassStateError):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(Error):
            raise defaultSystemComponentUnlockedError
        with self.assertRaises(Event):
            raise defaultSystemComponentUnlockedError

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
                SystemComponentUnlockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentUnlockedError.to_dict()
        createdSystemComponentUnlockedError = SystemComponentUnlockedError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentUnlockedError, SystemComponentUnlockedError)
        assert createdSystemComponentUnlockedError == self.systemComponentUnlockedError
        assert createdSystemComponentUnlockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnlockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentUnlockedError = SystemComponentUnlockedError.__init_from_json__(self.systemComponentUnlockedError.to_json())
        assert isinstance(createdSystemComponentUnlockedError, SystemComponentUnlockedError)
        assert createdSystemComponentUnlockedError == self.systemComponentUnlockedError

        with self.assertRaises(TypeError):
            SystemComponentUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnlockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentUnlockedError = SystemComponentUnlockedError.__init_from_bytes__(self.systemComponentUnlockedError.to_bytes())
        assert isinstance(createdSystemComponentUnlockedError, SystemComponentUnlockedError)
        assert createdSystemComponentUnlockedError == self.systemComponentUnlockedError

        with self.assertRaises(TypeError):
            SystemComponentUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnlockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentUnlockedError, attributeName, newValue)
            assert getattr(self.systemComponentUnlockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentUnlockedError, attributeName, badValue)
            assert getattr(self.systemComponentUnlockedError, attributeName) == newValue

            self.systemComponentUnlockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentUnlockedError, attributeName, newValue)
            self.systemComponentUnlockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentUnlockedError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentUnlockedError, attributeName)
            setattr(self.systemComponentUnlockedError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentUnlockedError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentUnlockedError.check_attributes_conformity() == False
            assert self.systemComponentUnlockedError.isConform == False
            assert str(self.systemComponentUnlockedError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentUnlockedError, f"_{attributeName}", value)
            assert getattr(self.systemComponentUnlockedError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentUnlockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentUnlockedError.set_target_from_instance(source) == True
        assert self.systemComponentUnlockedError.targetId == 55
        assert self.systemComponentUnlockedError.targetClassUuid == source.uuid
        assert self.systemComponentUnlockedError.targetClassName == source.className
        assert self.systemComponentUnlockedError.targetClassId == 12
        assert self.systemComponentUnlockedError.targetClassCode == 0x120
        assert self.systemComponentUnlockedError.targetComponentName == source.componentName
        assert self.systemComponentUnlockedError.targetComponentType == source.componentType
        assert self.systemComponentUnlockedError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentUnlockedError.set_target_from_instance(badSource) == False
        assert self.systemComponentUnlockedError.targetId == 55

        source._componentName = 123
        assert self.systemComponentUnlockedError.set_target_from_instance(source) == False

        self.systemComponentUnlockedError.lock()
        assert self.systemComponentUnlockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentUnlockedError.set_target_from_component(source) == True
        assert self.systemComponentUnlockedError.targetId == 55
        assert self.systemComponentUnlockedError.targetClassUuid == source.uuid
        assert self.systemComponentUnlockedError.targetClassName == source.className
        assert self.systemComponentUnlockedError.targetClassId == 12
        assert self.systemComponentUnlockedError.targetClassCode == 0x120
        assert self.systemComponentUnlockedError.targetComponentName == source.componentName
        assert self.systemComponentUnlockedError.targetComponentType == source.componentType
        assert self.systemComponentUnlockedError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentUnlockedError.set_target_from_component(badSource) == False
        assert self.systemComponentUnlockedError.targetId == 55

        source._componentName = 123
        assert self.systemComponentUnlockedError.set_target_from_component(source) == False

        self.systemComponentUnlockedError.lock()
        assert self.systemComponentUnlockedError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentUnlockedError.update({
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
        assert self.systemComponentUnlockedError.stateName == "isActive"
        assert self.systemComponentUnlockedError.oldState == "old"
        assert self.systemComponentUnlockedError.newState == "new"
        assert self.systemComponentUnlockedError.targetComponentName == "new component"
        assert self.systemComponentUnlockedError.targetComponentType == "soundCard"
        assert self.systemComponentUnlockedError.targetSystemId == 8
        assert self.systemComponentUnlockedError.targetId == 43
        assert self.systemComponentUnlockedError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentUnlockedError.targetClassName == "NewTarget"
        assert self.systemComponentUnlockedError.targetClassId == 11
        assert self.systemComponentUnlockedError.targetClassCode == 257
        assert self.systemComponentUnlockedError.description == "updated"

        assert self.systemComponentUnlockedError.update({"unknownKey": 1}) == False
        assert self.systemComponentUnlockedError.update("not_a_dict") == False
        assert self.systemComponentUnlockedError.update({"readOnly": True}) == True
        assert self.systemComponentUnlockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentUnlockedError.to_dict()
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
        assert data["checksum"] == self.systemComponentUnlockedError.checksum
        assert "checksum" not in self.systemComponentUnlockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentUnlockedError(readOnly=False)
        assert target.from_dict(self.systemComponentUnlockedError.to_dict()) == True
        assert target == self.systemComponentUnlockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentUnlockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentUnlockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentUnlockedError)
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
        assert self.systemComponentUnlockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentUnlockedError.uuid == "restored-uuid"
        assert self.systemComponentUnlockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentUnlockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentUnlockedError.checksum
        assert self.systemComponentUnlockedError.restore_identity({}) == False
        assert self.systemComponentUnlockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentUnlockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentUnlockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentUnlockedError.clone()
            assert clone.uuid != self.systemComponentUnlockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentUnlockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentUnlockedError = self.build_systemComponentUnlockedError(readOnly=True)
        assert lockedSystemComponentUnlockedError.unlock() == True
        assert lockedSystemComponentUnlockedError.instanceVersion == 2
        assert lockedSystemComponentUnlockedError.unlock() == False
        assert lockedSystemComponentUnlockedError.instanceVersion == 2
