"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentExpiredError import *

class Test_systemComponentExpiredError_u(unittest.TestCase):
    """
        testing class of the SystemComponentExpiredError

            attribute:
                systemComponentExpiredError: class to test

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

    def build_systemComponentExpiredError(self, readOnly: bool = False):
        return SystemComponentExpiredError(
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
            eventType="systemComponentExpiredError",
            event="system component expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentExpiredError",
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
            self.systemComponentExpiredError = self.build_systemComponentExpiredError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentExpiredError, SystemComponentExpiredError)
        assert isinstance(self.systemComponentExpiredError, SystemComponentLifeCycleError)
        assert isinstance(self.systemComponentExpiredError, SystemComponentError)
        assert isinstance(self.systemComponentExpiredError, SystemComponentEvent)
        assert isinstance(self.systemComponentExpiredError, ClassLifeCycleError)
        assert isinstance(self.systemComponentExpiredError, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentExpiredError, ClassError)
        assert isinstance(self.systemComponentExpiredError, ClassEvent)
        assert isinstance(self.systemComponentExpiredError, Error)
        assert isinstance(self.systemComponentExpiredError, Event)
        assert isinstance(self.systemComponentExpiredError, MainClass)
        assert isinstance(self.systemComponentExpiredError, Exception)

        assert self.systemComponentExpiredError.id == 1
        assert self.systemComponentExpiredError.targetComponentName == "test component"
        assert self.systemComponentExpiredError.targetComponentType == "graphicCard"
        assert self.systemComponentExpiredError.targetSystemId == 7
        assert self.systemComponentExpiredError.targetId == 42
        assert self.systemComponentExpiredError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentExpiredError.targetClassName == "TestTarget"
        assert self.systemComponentExpiredError.targetClassId == 10
        assert self.systemComponentExpiredError.targetClassCode == 256
        assert self.systemComponentExpiredError.eventType == "systemComponentExpiredError"
        assert self.systemComponentExpiredError.event == "system component expired error"
        assert self.systemComponentExpiredError.classType == "SystemComponentExpiredError"
        assert self.systemComponentExpiredError.className == "SystemComponentExpiredError"
        assert self.systemComponentExpiredError.isConform == True

    def test_creation(self):
        defaultSystemComponentExpiredError = SystemComponentExpiredError()
        assert defaultSystemComponentExpiredError.id == 0
        assert defaultSystemComponentExpiredError.readOnly == True
        assert defaultSystemComponentExpiredError.targetComponentName == ""
        assert defaultSystemComponentExpiredError.targetComponentType == ""
        assert defaultSystemComponentExpiredError.targetSystemId == 0
        assert defaultSystemComponentExpiredError.targetId == 0
        assert defaultSystemComponentExpiredError.targetClassUuid == ""
        assert defaultSystemComponentExpiredError.targetClassName == ""
        assert defaultSystemComponentExpiredError.targetClassId == 0
        assert defaultSystemComponentExpiredError.targetClassCode == 0
        assert defaultSystemComponentExpiredError.eventType == "systemComponentLifeCycleError"
        assert defaultSystemComponentExpiredError.event == "system component expired error"
        assert defaultSystemComponentExpiredError.eventCode == 410
        assert defaultSystemComponentExpiredError.eventLevel == 2
        assert defaultSystemComponentExpiredError.classType == "SystemComponentExpiredError"
        assert defaultSystemComponentExpiredError.className == "SystemComponentExpiredError"
        assert defaultSystemComponentExpiredError.isConform == True

        with self.assertRaises(SystemComponentExpiredError):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(Error):
            raise defaultSystemComponentExpiredError
        with self.assertRaises(Event):
            raise defaultSystemComponentExpiredError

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
                SystemComponentExpiredError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentExpiredError.to_dict()
        createdSystemComponentExpiredError = SystemComponentExpiredError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentExpiredError, SystemComponentExpiredError)
        assert createdSystemComponentExpiredError == self.systemComponentExpiredError
        assert createdSystemComponentExpiredError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentExpiredError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentExpiredError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentExpiredError = SystemComponentExpiredError.__init_from_json__(self.systemComponentExpiredError.to_json())
        assert isinstance(createdSystemComponentExpiredError, SystemComponentExpiredError)
        assert createdSystemComponentExpiredError == self.systemComponentExpiredError

        with self.assertRaises(TypeError):
            SystemComponentExpiredError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentExpiredError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentExpiredError = SystemComponentExpiredError.__init_from_bytes__(self.systemComponentExpiredError.to_bytes())
        assert isinstance(createdSystemComponentExpiredError, SystemComponentExpiredError)
        assert createdSystemComponentExpiredError == self.systemComponentExpiredError

        with self.assertRaises(TypeError):
            SystemComponentExpiredError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentExpiredError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentExpiredError, attributeName, newValue)
            assert getattr(self.systemComponentExpiredError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentExpiredError, attributeName, badValue)
            assert getattr(self.systemComponentExpiredError, attributeName) == newValue

            self.systemComponentExpiredError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentExpiredError, attributeName, newValue)
            self.systemComponentExpiredError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentExpiredError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentExpiredError, attributeName)
            setattr(self.systemComponentExpiredError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentExpiredError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentExpiredError.check_attributes_conformity() == False
            assert self.systemComponentExpiredError.isConform == False
            assert str(self.systemComponentExpiredError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentExpiredError, f"_{attributeName}", value)
            assert getattr(self.systemComponentExpiredError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentExpiredError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentExpiredError.set_target_from_instance(source) == True
        assert self.systemComponentExpiredError.targetId == 55
        assert self.systemComponentExpiredError.targetClassUuid == source.uuid
        assert self.systemComponentExpiredError.targetClassName == source.className
        assert self.systemComponentExpiredError.targetClassId == 12
        assert self.systemComponentExpiredError.targetClassCode == 0x120
        assert self.systemComponentExpiredError.targetComponentName == source.componentName
        assert self.systemComponentExpiredError.targetComponentType == source.componentType
        assert self.systemComponentExpiredError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentExpiredError.set_target_from_instance(badSource) == False
        assert self.systemComponentExpiredError.targetId == 55

        source._componentName = 123
        assert self.systemComponentExpiredError.set_target_from_instance(source) == False

        self.systemComponentExpiredError.lock()
        assert self.systemComponentExpiredError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentExpiredError.set_target_from_component(source) == True
        assert self.systemComponentExpiredError.targetId == 55
        assert self.systemComponentExpiredError.targetClassUuid == source.uuid
        assert self.systemComponentExpiredError.targetClassName == source.className
        assert self.systemComponentExpiredError.targetClassId == 12
        assert self.systemComponentExpiredError.targetClassCode == 0x120
        assert self.systemComponentExpiredError.targetComponentName == source.componentName
        assert self.systemComponentExpiredError.targetComponentType == source.componentType
        assert self.systemComponentExpiredError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentExpiredError.set_target_from_component(badSource) == False
        assert self.systemComponentExpiredError.targetId == 55

        source._componentName = 123
        assert self.systemComponentExpiredError.set_target_from_component(source) == False

        self.systemComponentExpiredError.lock()
        assert self.systemComponentExpiredError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentExpiredError.update({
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
        assert self.systemComponentExpiredError.targetComponentName == "new component"
        assert self.systemComponentExpiredError.targetComponentType == "soundCard"
        assert self.systemComponentExpiredError.targetSystemId == 8
        assert self.systemComponentExpiredError.targetId == 43
        assert self.systemComponentExpiredError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentExpiredError.targetClassName == "NewTarget"
        assert self.systemComponentExpiredError.targetClassId == 11
        assert self.systemComponentExpiredError.targetClassCode == 257
        assert self.systemComponentExpiredError.description == "updated"

        assert self.systemComponentExpiredError.update({"unknownKey": 1}) == False
        assert self.systemComponentExpiredError.update("not_a_dict") == False
        assert self.systemComponentExpiredError.update({"readOnly": True}) == True
        assert self.systemComponentExpiredError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentExpiredError.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentExpiredError.checksum
        assert "checksum" not in self.systemComponentExpiredError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentExpiredError(readOnly=False)
        assert target.from_dict(self.systemComponentExpiredError.to_dict()) == True
        assert target == self.systemComponentExpiredError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentExpiredError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentExpiredError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentExpiredError)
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
        assert self.systemComponentExpiredError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentExpiredError.uuid == "restored-uuid"
        assert self.systemComponentExpiredError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentExpiredError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentExpiredError.checksum
        assert self.systemComponentExpiredError.restore_identity({}) == False
        assert self.systemComponentExpiredError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentExpiredError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentExpiredError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentExpiredError.clone()
            assert clone.uuid != self.systemComponentExpiredError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentExpiredError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentExpiredError = self.build_systemComponentExpiredError(readOnly=True)
        assert lockedSystemComponentExpiredError.unlock() == True
        assert lockedSystemComponentExpiredError.instanceVersion == 2
        assert lockedSystemComponentExpiredError.unlock() == False
        assert lockedSystemComponentExpiredError.instanceVersion == 2
