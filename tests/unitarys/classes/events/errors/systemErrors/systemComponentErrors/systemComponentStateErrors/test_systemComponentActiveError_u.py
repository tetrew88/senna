"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentActiveError import *

class Test_systemComponentActiveError_u(unittest.TestCase):
    """
        testing class of the SystemComponentActiveError

            attribute:
                systemComponentActiveError: class to test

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

    def build_systemComponentActiveError(self, readOnly: bool = False):
        return SystemComponentActiveError(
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
            eventType="systemComponentActiveError",
            event="system component active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentActiveError",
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
            self.systemComponentActiveError = self.build_systemComponentActiveError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentActiveError, SystemComponentActiveError)
        assert isinstance(self.systemComponentActiveError, SystemComponentStateError)
        assert isinstance(self.systemComponentActiveError, SystemComponentError)
        assert isinstance(self.systemComponentActiveError, SystemComponentEvent)
        assert isinstance(self.systemComponentActiveError, ClassStateError)
        assert isinstance(self.systemComponentActiveError, ClassStateEvent)
        assert isinstance(self.systemComponentActiveError, ClassError)
        assert isinstance(self.systemComponentActiveError, ClassEvent)
        assert isinstance(self.systemComponentActiveError, Error)
        assert isinstance(self.systemComponentActiveError, Event)
        assert isinstance(self.systemComponentActiveError, MainClass)
        assert isinstance(self.systemComponentActiveError, Exception)

        assert self.systemComponentActiveError.id == 1
        assert self.systemComponentActiveError.stateName == "readOnly"
        assert self.systemComponentActiveError.oldState == "False"
        assert self.systemComponentActiveError.newState == "True"
        assert self.systemComponentActiveError.targetComponentName == "test component"
        assert self.systemComponentActiveError.targetComponentType == "graphicCard"
        assert self.systemComponentActiveError.targetSystemId == 7
        assert self.systemComponentActiveError.targetId == 42
        assert self.systemComponentActiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentActiveError.targetClassName == "TestTarget"
        assert self.systemComponentActiveError.targetClassId == 10
        assert self.systemComponentActiveError.targetClassCode == 256
        assert self.systemComponentActiveError.eventType == "systemComponentActiveError"
        assert self.systemComponentActiveError.event == "system component active error"
        assert self.systemComponentActiveError.classType == "SystemComponentActiveError"
        assert self.systemComponentActiveError.className == "SystemComponentActiveError"
        assert self.systemComponentActiveError.isConform == True

    def test_creation(self):
        defaultSystemComponentActiveError = SystemComponentActiveError()
        assert defaultSystemComponentActiveError.id == 0
        assert defaultSystemComponentActiveError.readOnly == True
        assert defaultSystemComponentActiveError.stateName == "isActive"
        assert defaultSystemComponentActiveError.oldState == "True"
        assert defaultSystemComponentActiveError.newState == "False"
        assert defaultSystemComponentActiveError.targetComponentName == ""
        assert defaultSystemComponentActiveError.targetComponentType == ""
        assert defaultSystemComponentActiveError.targetSystemId == 0
        assert defaultSystemComponentActiveError.targetId == 0
        assert defaultSystemComponentActiveError.targetClassUuid == ""
        assert defaultSystemComponentActiveError.targetClassName == ""
        assert defaultSystemComponentActiveError.targetClassId == 0
        assert defaultSystemComponentActiveError.targetClassCode == 0
        assert defaultSystemComponentActiveError.eventType == "systemComponentStateError"
        assert defaultSystemComponentActiveError.event == "system component active error"
        assert defaultSystemComponentActiveError.eventCode == 409
        assert defaultSystemComponentActiveError.eventLevel == 2
        assert defaultSystemComponentActiveError.classType == "SystemComponentActiveError"
        assert defaultSystemComponentActiveError.className == "SystemComponentActiveError"
        assert defaultSystemComponentActiveError.isConform == True

        with self.assertRaises(SystemComponentActiveError):
            raise defaultSystemComponentActiveError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemComponentActiveError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentActiveError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentActiveError
        with self.assertRaises(ClassStateError):
            raise defaultSystemComponentActiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentActiveError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentActiveError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentActiveError
        with self.assertRaises(Error):
            raise defaultSystemComponentActiveError
        with self.assertRaises(Event):
            raise defaultSystemComponentActiveError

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
                SystemComponentActiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentActiveError.to_dict()
        createdSystemComponentActiveError = SystemComponentActiveError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentActiveError, SystemComponentActiveError)
        assert createdSystemComponentActiveError == self.systemComponentActiveError
        assert createdSystemComponentActiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentActiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentActiveError = SystemComponentActiveError.__init_from_json__(self.systemComponentActiveError.to_json())
        assert isinstance(createdSystemComponentActiveError, SystemComponentActiveError)
        assert createdSystemComponentActiveError == self.systemComponentActiveError

        with self.assertRaises(TypeError):
            SystemComponentActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentActiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentActiveError = SystemComponentActiveError.__init_from_bytes__(self.systemComponentActiveError.to_bytes())
        assert isinstance(createdSystemComponentActiveError, SystemComponentActiveError)
        assert createdSystemComponentActiveError == self.systemComponentActiveError

        with self.assertRaises(TypeError):
            SystemComponentActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentActiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentActiveError, attributeName, newValue)
            assert getattr(self.systemComponentActiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentActiveError, attributeName, badValue)
            assert getattr(self.systemComponentActiveError, attributeName) == newValue

            self.systemComponentActiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentActiveError, attributeName, newValue)
            self.systemComponentActiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentActiveError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentActiveError, attributeName)
            setattr(self.systemComponentActiveError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentActiveError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentActiveError.check_attributes_conformity() == False
            assert self.systemComponentActiveError.isConform == False
            assert str(self.systemComponentActiveError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentActiveError, f"_{attributeName}", value)
            assert getattr(self.systemComponentActiveError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentActiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentActiveError.set_target_from_instance(source) == True
        assert self.systemComponentActiveError.targetId == 55
        assert self.systemComponentActiveError.targetClassUuid == source.uuid
        assert self.systemComponentActiveError.targetClassName == source.className
        assert self.systemComponentActiveError.targetClassId == 12
        assert self.systemComponentActiveError.targetClassCode == 0x120
        assert self.systemComponentActiveError.targetComponentName == source.componentName
        assert self.systemComponentActiveError.targetComponentType == source.componentType
        assert self.systemComponentActiveError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentActiveError.set_target_from_instance(badSource) == False
        assert self.systemComponentActiveError.targetId == 55

        source._componentName = 123
        assert self.systemComponentActiveError.set_target_from_instance(source) == False

        self.systemComponentActiveError.lock()
        assert self.systemComponentActiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentActiveError.set_target_from_component(source) == True
        assert self.systemComponentActiveError.targetId == 55
        assert self.systemComponentActiveError.targetClassUuid == source.uuid
        assert self.systemComponentActiveError.targetClassName == source.className
        assert self.systemComponentActiveError.targetClassId == 12
        assert self.systemComponentActiveError.targetClassCode == 0x120
        assert self.systemComponentActiveError.targetComponentName == source.componentName
        assert self.systemComponentActiveError.targetComponentType == source.componentType
        assert self.systemComponentActiveError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentActiveError.set_target_from_component(badSource) == False
        assert self.systemComponentActiveError.targetId == 55

        source._componentName = 123
        assert self.systemComponentActiveError.set_target_from_component(source) == False

        self.systemComponentActiveError.lock()
        assert self.systemComponentActiveError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentActiveError.update({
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
        assert self.systemComponentActiveError.stateName == "isActive"
        assert self.systemComponentActiveError.oldState == "old"
        assert self.systemComponentActiveError.newState == "new"
        assert self.systemComponentActiveError.targetComponentName == "new component"
        assert self.systemComponentActiveError.targetComponentType == "soundCard"
        assert self.systemComponentActiveError.targetSystemId == 8
        assert self.systemComponentActiveError.targetId == 43
        assert self.systemComponentActiveError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentActiveError.targetClassName == "NewTarget"
        assert self.systemComponentActiveError.targetClassId == 11
        assert self.systemComponentActiveError.targetClassCode == 257
        assert self.systemComponentActiveError.description == "updated"

        assert self.systemComponentActiveError.update({"unknownKey": 1}) == False
        assert self.systemComponentActiveError.update("not_a_dict") == False
        assert self.systemComponentActiveError.update({"readOnly": True}) == True
        assert self.systemComponentActiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentActiveError.to_dict()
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
        assert data["checksum"] == self.systemComponentActiveError.checksum
        assert "checksum" not in self.systemComponentActiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentActiveError(readOnly=False)
        assert target.from_dict(self.systemComponentActiveError.to_dict()) == True
        assert target == self.systemComponentActiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentActiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentActiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentActiveError)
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
        assert self.systemComponentActiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentActiveError.uuid == "restored-uuid"
        assert self.systemComponentActiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentActiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentActiveError.checksum
        assert self.systemComponentActiveError.restore_identity({}) == False
        assert self.systemComponentActiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentActiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentActiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentActiveError.clone()
            assert clone.uuid != self.systemComponentActiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentActiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentActiveError = self.build_systemComponentActiveError(readOnly=True)
        assert lockedSystemComponentActiveError.unlock() == True
        assert lockedSystemComponentActiveError.instanceVersion == 2
        assert lockedSystemComponentActiveError.unlock() == False
        assert lockedSystemComponentActiveError.instanceVersion == 2
