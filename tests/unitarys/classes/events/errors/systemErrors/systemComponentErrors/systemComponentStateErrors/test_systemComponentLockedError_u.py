"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentLockedError import *

class Test_systemComponentLockedError_u(unittest.TestCase):
    """
        testing class of the SystemComponentLockedError

            attribute:
                systemComponentLockedError: class to test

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

    def build_systemComponentLockedError(self, readOnly: bool = False):
        return SystemComponentLockedError(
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
            eventType="systemComponentLockedError",
            event="system component locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentLockedError",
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
            self.systemComponentLockedError = self.build_systemComponentLockedError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentLockedError, SystemComponentLockedError)
        assert isinstance(self.systemComponentLockedError, SystemComponentStateError)
        assert isinstance(self.systemComponentLockedError, SystemComponentError)
        assert isinstance(self.systemComponentLockedError, SystemComponentEvent)
        assert isinstance(self.systemComponentLockedError, ClassStateError)
        assert isinstance(self.systemComponentLockedError, ClassStateEvent)
        assert isinstance(self.systemComponentLockedError, ClassError)
        assert isinstance(self.systemComponentLockedError, ClassEvent)
        assert isinstance(self.systemComponentLockedError, Error)
        assert isinstance(self.systemComponentLockedError, Event)
        assert isinstance(self.systemComponentLockedError, MainClass)
        assert isinstance(self.systemComponentLockedError, Exception)

        assert self.systemComponentLockedError.id == 1
        assert self.systemComponentLockedError.stateName == "readOnly"
        assert self.systemComponentLockedError.oldState == "False"
        assert self.systemComponentLockedError.newState == "True"
        assert self.systemComponentLockedError.targetComponentName == "test component"
        assert self.systemComponentLockedError.targetComponentType == "graphicCard"
        assert self.systemComponentLockedError.targetSystemId == 7
        assert self.systemComponentLockedError.targetId == 42
        assert self.systemComponentLockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentLockedError.targetClassName == "TestTarget"
        assert self.systemComponentLockedError.targetClassId == 10
        assert self.systemComponentLockedError.targetClassCode == 256
        assert self.systemComponentLockedError.eventType == "systemComponentLockedError"
        assert self.systemComponentLockedError.event == "system component locked error"
        assert self.systemComponentLockedError.classType == "SystemComponentLockedError"
        assert self.systemComponentLockedError.className == "SystemComponentLockedError"
        assert self.systemComponentLockedError.isConform == True

    def test_creation(self):
        defaultSystemComponentLockedError = SystemComponentLockedError()
        assert defaultSystemComponentLockedError.id == 0
        assert defaultSystemComponentLockedError.readOnly == True
        assert defaultSystemComponentLockedError.stateName == "readOnly"
        assert defaultSystemComponentLockedError.oldState == "True"
        assert defaultSystemComponentLockedError.newState == "False"
        assert defaultSystemComponentLockedError.targetComponentName == ""
        assert defaultSystemComponentLockedError.targetComponentType == ""
        assert defaultSystemComponentLockedError.targetSystemId == 0
        assert defaultSystemComponentLockedError.targetId == 0
        assert defaultSystemComponentLockedError.targetClassUuid == ""
        assert defaultSystemComponentLockedError.targetClassName == ""
        assert defaultSystemComponentLockedError.targetClassId == 0
        assert defaultSystemComponentLockedError.targetClassCode == 0
        assert defaultSystemComponentLockedError.eventType == "systemComponentStateError"
        assert defaultSystemComponentLockedError.event == "system component locked error"
        assert defaultSystemComponentLockedError.eventCode == 423
        assert defaultSystemComponentLockedError.eventLevel == 2
        assert defaultSystemComponentLockedError.classType == "SystemComponentLockedError"
        assert defaultSystemComponentLockedError.className == "SystemComponentLockedError"
        assert defaultSystemComponentLockedError.isConform == True

        with self.assertRaises(SystemComponentLockedError):
            raise defaultSystemComponentLockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemComponentLockedError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentLockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentLockedError
        with self.assertRaises(ClassStateError):
            raise defaultSystemComponentLockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentLockedError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentLockedError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentLockedError
        with self.assertRaises(Error):
            raise defaultSystemComponentLockedError
        with self.assertRaises(Event):
            raise defaultSystemComponentLockedError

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
                SystemComponentLockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentLockedError.to_dict()
        createdSystemComponentLockedError = SystemComponentLockedError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentLockedError, SystemComponentLockedError)
        assert createdSystemComponentLockedError == self.systemComponentLockedError
        assert createdSystemComponentLockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentLockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentLockedError = SystemComponentLockedError.__init_from_json__(self.systemComponentLockedError.to_json())
        assert isinstance(createdSystemComponentLockedError, SystemComponentLockedError)
        assert createdSystemComponentLockedError == self.systemComponentLockedError

        with self.assertRaises(TypeError):
            SystemComponentLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentLockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentLockedError = SystemComponentLockedError.__init_from_bytes__(self.systemComponentLockedError.to_bytes())
        assert isinstance(createdSystemComponentLockedError, SystemComponentLockedError)
        assert createdSystemComponentLockedError == self.systemComponentLockedError

        with self.assertRaises(TypeError):
            SystemComponentLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentLockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentLockedError, attributeName, newValue)
            assert getattr(self.systemComponentLockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentLockedError, attributeName, badValue)
            assert getattr(self.systemComponentLockedError, attributeName) == newValue

            self.systemComponentLockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentLockedError, attributeName, newValue)
            self.systemComponentLockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentLockedError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentLockedError, attributeName)
            setattr(self.systemComponentLockedError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentLockedError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentLockedError.check_attributes_conformity() == False
            assert self.systemComponentLockedError.isConform == False
            assert str(self.systemComponentLockedError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentLockedError, f"_{attributeName}", value)
            assert getattr(self.systemComponentLockedError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentLockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentLockedError.set_target_from_instance(source) == True
        assert self.systemComponentLockedError.targetId == 55
        assert self.systemComponentLockedError.targetClassUuid == source.uuid
        assert self.systemComponentLockedError.targetClassName == source.className
        assert self.systemComponentLockedError.targetClassId == 12
        assert self.systemComponentLockedError.targetClassCode == 0x120
        assert self.systemComponentLockedError.targetComponentName == source.componentName
        assert self.systemComponentLockedError.targetComponentType == source.componentType
        assert self.systemComponentLockedError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLockedError.set_target_from_instance(badSource) == False
        assert self.systemComponentLockedError.targetId == 55

        source._componentName = 123
        assert self.systemComponentLockedError.set_target_from_instance(source) == False

        self.systemComponentLockedError.lock()
        assert self.systemComponentLockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentLockedError.set_target_from_component(source) == True
        assert self.systemComponentLockedError.targetId == 55
        assert self.systemComponentLockedError.targetClassUuid == source.uuid
        assert self.systemComponentLockedError.targetClassName == source.className
        assert self.systemComponentLockedError.targetClassId == 12
        assert self.systemComponentLockedError.targetClassCode == 0x120
        assert self.systemComponentLockedError.targetComponentName == source.componentName
        assert self.systemComponentLockedError.targetComponentType == source.componentType
        assert self.systemComponentLockedError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLockedError.set_target_from_component(badSource) == False
        assert self.systemComponentLockedError.targetId == 55

        source._componentName = 123
        assert self.systemComponentLockedError.set_target_from_component(source) == False

        self.systemComponentLockedError.lock()
        assert self.systemComponentLockedError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentLockedError.update({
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
        assert self.systemComponentLockedError.stateName == "isActive"
        assert self.systemComponentLockedError.oldState == "old"
        assert self.systemComponentLockedError.newState == "new"
        assert self.systemComponentLockedError.targetComponentName == "new component"
        assert self.systemComponentLockedError.targetComponentType == "soundCard"
        assert self.systemComponentLockedError.targetSystemId == 8
        assert self.systemComponentLockedError.targetId == 43
        assert self.systemComponentLockedError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentLockedError.targetClassName == "NewTarget"
        assert self.systemComponentLockedError.targetClassId == 11
        assert self.systemComponentLockedError.targetClassCode == 257
        assert self.systemComponentLockedError.description == "updated"

        assert self.systemComponentLockedError.update({"unknownKey": 1}) == False
        assert self.systemComponentLockedError.update("not_a_dict") == False
        assert self.systemComponentLockedError.update({"readOnly": True}) == True
        assert self.systemComponentLockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentLockedError.to_dict()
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
        assert data["checksum"] == self.systemComponentLockedError.checksum
        assert "checksum" not in self.systemComponentLockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentLockedError(readOnly=False)
        assert target.from_dict(self.systemComponentLockedError.to_dict()) == True
        assert target == self.systemComponentLockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentLockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentLockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentLockedError)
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
        assert self.systemComponentLockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentLockedError.uuid == "restored-uuid"
        assert self.systemComponentLockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentLockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentLockedError.checksum
        assert self.systemComponentLockedError.restore_identity({}) == False
        assert self.systemComponentLockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentLockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentLockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentLockedError.clone()
            assert clone.uuid != self.systemComponentLockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentLockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentLockedError = self.build_systemComponentLockedError(readOnly=True)
        assert lockedSystemComponentLockedError.unlock() == True
        assert lockedSystemComponentLockedError.instanceVersion == 2
        assert lockedSystemComponentLockedError.unlock() == False
        assert lockedSystemComponentLockedError.instanceVersion == 2
