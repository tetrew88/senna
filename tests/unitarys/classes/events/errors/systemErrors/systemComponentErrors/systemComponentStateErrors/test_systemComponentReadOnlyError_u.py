"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentReadOnlyError import *

class Test_systemComponentReadOnlyError_u(unittest.TestCase):
    """
        testing class of the SystemComponentReadOnlyError

            attribute:
                systemComponentReadOnlyError: class to test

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

    def build_systemComponentReadOnlyError(self, readOnly: bool = False):
        return SystemComponentReadOnlyError(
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
            eventType="systemComponentReadOnlyError",
            event="system component read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentReadOnlyError",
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
            self.systemComponentReadOnlyError = self.build_systemComponentReadOnlyError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentReadOnlyError, SystemComponentReadOnlyError)
        assert isinstance(self.systemComponentReadOnlyError, SystemComponentStateError)
        assert isinstance(self.systemComponentReadOnlyError, SystemComponentError)
        assert isinstance(self.systemComponentReadOnlyError, SystemComponentEvent)
        assert isinstance(self.systemComponentReadOnlyError, ClassStateError)
        assert isinstance(self.systemComponentReadOnlyError, ClassStateEvent)
        assert isinstance(self.systemComponentReadOnlyError, ClassError)
        assert isinstance(self.systemComponentReadOnlyError, ClassEvent)
        assert isinstance(self.systemComponentReadOnlyError, Error)
        assert isinstance(self.systemComponentReadOnlyError, Event)
        assert isinstance(self.systemComponentReadOnlyError, MainClass)
        assert isinstance(self.systemComponentReadOnlyError, Exception)

        assert self.systemComponentReadOnlyError.id == 1
        assert self.systemComponentReadOnlyError.stateName == "readOnly"
        assert self.systemComponentReadOnlyError.oldState == "False"
        assert self.systemComponentReadOnlyError.newState == "True"
        assert self.systemComponentReadOnlyError.targetComponentName == "test component"
        assert self.systemComponentReadOnlyError.targetComponentType == "graphicCard"
        assert self.systemComponentReadOnlyError.targetSystemId == 7
        assert self.systemComponentReadOnlyError.targetId == 42
        assert self.systemComponentReadOnlyError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentReadOnlyError.targetClassName == "TestTarget"
        assert self.systemComponentReadOnlyError.targetClassId == 10
        assert self.systemComponentReadOnlyError.targetClassCode == 256
        assert self.systemComponentReadOnlyError.eventType == "systemComponentReadOnlyError"
        assert self.systemComponentReadOnlyError.event == "system component read only error"
        assert self.systemComponentReadOnlyError.classType == "SystemComponentReadOnlyError"
        assert self.systemComponentReadOnlyError.className == "SystemComponentReadOnlyError"
        assert self.systemComponentReadOnlyError.isConform == True

    def test_creation(self):
        defaultSystemComponentReadOnlyError = SystemComponentReadOnlyError()
        assert defaultSystemComponentReadOnlyError.id == 0
        assert defaultSystemComponentReadOnlyError.readOnly == True
        assert defaultSystemComponentReadOnlyError.stateName == "readOnly"
        assert defaultSystemComponentReadOnlyError.oldState == "True"
        assert defaultSystemComponentReadOnlyError.newState == "False"
        assert defaultSystemComponentReadOnlyError.targetComponentName == ""
        assert defaultSystemComponentReadOnlyError.targetComponentType == ""
        assert defaultSystemComponentReadOnlyError.targetSystemId == 0
        assert defaultSystemComponentReadOnlyError.targetId == 0
        assert defaultSystemComponentReadOnlyError.targetClassUuid == ""
        assert defaultSystemComponentReadOnlyError.targetClassName == ""
        assert defaultSystemComponentReadOnlyError.targetClassId == 0
        assert defaultSystemComponentReadOnlyError.targetClassCode == 0
        assert defaultSystemComponentReadOnlyError.eventType == "systemComponentStateError"
        assert defaultSystemComponentReadOnlyError.event == "system component read only error"
        assert defaultSystemComponentReadOnlyError.eventCode == 403
        assert defaultSystemComponentReadOnlyError.eventLevel == 2
        assert defaultSystemComponentReadOnlyError.classType == "SystemComponentReadOnlyError"
        assert defaultSystemComponentReadOnlyError.className == "SystemComponentReadOnlyError"
        assert defaultSystemComponentReadOnlyError.isConform == True

        with self.assertRaises(SystemComponentReadOnlyError):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(ClassStateError):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(Error):
            raise defaultSystemComponentReadOnlyError
        with self.assertRaises(Event):
            raise defaultSystemComponentReadOnlyError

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
                SystemComponentReadOnlyError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentReadOnlyError.to_dict()
        createdSystemComponentReadOnlyError = SystemComponentReadOnlyError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentReadOnlyError, SystemComponentReadOnlyError)
        assert createdSystemComponentReadOnlyError == self.systemComponentReadOnlyError
        assert createdSystemComponentReadOnlyError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentReadOnlyError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentReadOnlyError = SystemComponentReadOnlyError.__init_from_json__(self.systemComponentReadOnlyError.to_json())
        assert isinstance(createdSystemComponentReadOnlyError, SystemComponentReadOnlyError)
        assert createdSystemComponentReadOnlyError == self.systemComponentReadOnlyError

        with self.assertRaises(TypeError):
            SystemComponentReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentReadOnlyError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentReadOnlyError = SystemComponentReadOnlyError.__init_from_bytes__(self.systemComponentReadOnlyError.to_bytes())
        assert isinstance(createdSystemComponentReadOnlyError, SystemComponentReadOnlyError)
        assert createdSystemComponentReadOnlyError == self.systemComponentReadOnlyError

        with self.assertRaises(TypeError):
            SystemComponentReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentReadOnlyError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentReadOnlyError, attributeName, newValue)
            assert getattr(self.systemComponentReadOnlyError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentReadOnlyError, attributeName, badValue)
            assert getattr(self.systemComponentReadOnlyError, attributeName) == newValue

            self.systemComponentReadOnlyError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentReadOnlyError, attributeName, newValue)
            self.systemComponentReadOnlyError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentReadOnlyError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentReadOnlyError, attributeName)
            setattr(self.systemComponentReadOnlyError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentReadOnlyError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentReadOnlyError.check_attributes_conformity() == False
            assert self.systemComponentReadOnlyError.isConform == False
            assert str(self.systemComponentReadOnlyError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentReadOnlyError, f"_{attributeName}", value)
            assert getattr(self.systemComponentReadOnlyError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentReadOnlyError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentReadOnlyError.set_target_from_instance(source) == True
        assert self.systemComponentReadOnlyError.targetId == 55
        assert self.systemComponentReadOnlyError.targetClassUuid == source.uuid
        assert self.systemComponentReadOnlyError.targetClassName == source.className
        assert self.systemComponentReadOnlyError.targetClassId == 12
        assert self.systemComponentReadOnlyError.targetClassCode == 0x120
        assert self.systemComponentReadOnlyError.targetComponentName == source.componentName
        assert self.systemComponentReadOnlyError.targetComponentType == source.componentType
        assert self.systemComponentReadOnlyError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentReadOnlyError.set_target_from_instance(badSource) == False
        assert self.systemComponentReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.systemComponentReadOnlyError.set_target_from_instance(source) == False

        self.systemComponentReadOnlyError.lock()
        assert self.systemComponentReadOnlyError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentReadOnlyError.set_target_from_component(source) == True
        assert self.systemComponentReadOnlyError.targetId == 55
        assert self.systemComponentReadOnlyError.targetClassUuid == source.uuid
        assert self.systemComponentReadOnlyError.targetClassName == source.className
        assert self.systemComponentReadOnlyError.targetClassId == 12
        assert self.systemComponentReadOnlyError.targetClassCode == 0x120
        assert self.systemComponentReadOnlyError.targetComponentName == source.componentName
        assert self.systemComponentReadOnlyError.targetComponentType == source.componentType
        assert self.systemComponentReadOnlyError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentReadOnlyError.set_target_from_component(badSource) == False
        assert self.systemComponentReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.systemComponentReadOnlyError.set_target_from_component(source) == False

        self.systemComponentReadOnlyError.lock()
        assert self.systemComponentReadOnlyError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentReadOnlyError.update({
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
        assert self.systemComponentReadOnlyError.stateName == "isActive"
        assert self.systemComponentReadOnlyError.oldState == "old"
        assert self.systemComponentReadOnlyError.newState == "new"
        assert self.systemComponentReadOnlyError.targetComponentName == "new component"
        assert self.systemComponentReadOnlyError.targetComponentType == "soundCard"
        assert self.systemComponentReadOnlyError.targetSystemId == 8
        assert self.systemComponentReadOnlyError.targetId == 43
        assert self.systemComponentReadOnlyError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentReadOnlyError.targetClassName == "NewTarget"
        assert self.systemComponentReadOnlyError.targetClassId == 11
        assert self.systemComponentReadOnlyError.targetClassCode == 257
        assert self.systemComponentReadOnlyError.description == "updated"

        assert self.systemComponentReadOnlyError.update({"unknownKey": 1}) == False
        assert self.systemComponentReadOnlyError.update("not_a_dict") == False
        assert self.systemComponentReadOnlyError.update({"readOnly": True}) == True
        assert self.systemComponentReadOnlyError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentReadOnlyError.to_dict()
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
        assert data["checksum"] == self.systemComponentReadOnlyError.checksum
        assert "checksum" not in self.systemComponentReadOnlyError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentReadOnlyError(readOnly=False)
        assert target.from_dict(self.systemComponentReadOnlyError.to_dict()) == True
        assert target == self.systemComponentReadOnlyError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentReadOnlyError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentReadOnlyError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentReadOnlyError)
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
        assert self.systemComponentReadOnlyError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentReadOnlyError.uuid == "restored-uuid"
        assert self.systemComponentReadOnlyError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentReadOnlyError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentReadOnlyError.checksum
        assert self.systemComponentReadOnlyError.restore_identity({}) == False
        assert self.systemComponentReadOnlyError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentReadOnlyError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentReadOnlyError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentReadOnlyError.clone()
            assert clone.uuid != self.systemComponentReadOnlyError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentReadOnlyError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentReadOnlyError = self.build_systemComponentReadOnlyError(readOnly=True)
        assert lockedSystemComponentReadOnlyError.unlock() == True
        assert lockedSystemComponentReadOnlyError.instanceVersion == 2
        assert lockedSystemComponentReadOnlyError.unlock() == False
        assert lockedSystemComponentReadOnlyError.instanceVersion == 2
