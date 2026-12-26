"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentLifeCycleError import *

class Test_systemComponentLifeCycleError_u(unittest.TestCase):
    """
        testing class of the SystemComponentLifeCycleError

            attribute:
                systemComponentLifeCycleError: class to test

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

    def build_systemComponentLifeCycleError(self, readOnly: bool = False):
        return SystemComponentLifeCycleError(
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
            eventType="systemComponentLifeCycleError",
            event="system component life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentLifeCycleError",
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
            self.systemComponentLifeCycleError = self.build_systemComponentLifeCycleError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentLifeCycleError, SystemComponentLifeCycleError)
        assert isinstance(self.systemComponentLifeCycleError, SystemComponentError)
        assert isinstance(self.systemComponentLifeCycleError, SystemComponentEvent)
        assert isinstance(self.systemComponentLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.systemComponentLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentLifeCycleError, ClassError)
        assert isinstance(self.systemComponentLifeCycleError, ClassEvent)
        assert isinstance(self.systemComponentLifeCycleError, Error)
        assert isinstance(self.systemComponentLifeCycleError, Event)
        assert isinstance(self.systemComponentLifeCycleError, MainClass)
        assert isinstance(self.systemComponentLifeCycleError, Exception)

        assert self.systemComponentLifeCycleError.id == 1
        assert self.systemComponentLifeCycleError.targetComponentName == "test component"
        assert self.systemComponentLifeCycleError.targetComponentType == "graphicCard"
        assert self.systemComponentLifeCycleError.targetSystemId == 7
        assert self.systemComponentLifeCycleError.targetId == 42
        assert self.systemComponentLifeCycleError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentLifeCycleError.targetClassName == "TestTarget"
        assert self.systemComponentLifeCycleError.targetClassId == 10
        assert self.systemComponentLifeCycleError.targetClassCode == 256
        assert self.systemComponentLifeCycleError.eventType == "systemComponentLifeCycleError"
        assert self.systemComponentLifeCycleError.event == "system component life cycle error"
        assert self.systemComponentLifeCycleError.classType == "SystemComponentLifeCycleError"
        assert self.systemComponentLifeCycleError.className == "SystemComponentLifeCycleError"
        assert self.systemComponentLifeCycleError.isConform == True

    def test_creation(self):
        defaultSystemComponentLifeCycleError = SystemComponentLifeCycleError()
        assert defaultSystemComponentLifeCycleError.id == 0
        assert defaultSystemComponentLifeCycleError.readOnly == True
        assert defaultSystemComponentLifeCycleError.targetComponentName == ""
        assert defaultSystemComponentLifeCycleError.targetComponentType == ""
        assert defaultSystemComponentLifeCycleError.targetSystemId == 0
        assert defaultSystemComponentLifeCycleError.targetId == 0
        assert defaultSystemComponentLifeCycleError.targetClassUuid == ""
        assert defaultSystemComponentLifeCycleError.targetClassName == ""
        assert defaultSystemComponentLifeCycleError.targetClassId == 0
        assert defaultSystemComponentLifeCycleError.targetClassCode == 0
        assert defaultSystemComponentLifeCycleError.eventType == "systemComponentLifeCycleError"
        assert defaultSystemComponentLifeCycleError.event == "system component life cycle error"
        assert defaultSystemComponentLifeCycleError.eventCode == 500
        assert defaultSystemComponentLifeCycleError.eventLevel == 2
        assert defaultSystemComponentLifeCycleError.classType == "SystemComponentLifeCycleError"
        assert defaultSystemComponentLifeCycleError.className == "SystemComponentLifeCycleError"
        assert defaultSystemComponentLifeCycleError.isConform == True

        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultSystemComponentLifeCycleError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentLifeCycleError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultSystemComponentLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentLifeCycleError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentLifeCycleError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentLifeCycleError
        with self.assertRaises(Error):
            raise defaultSystemComponentLifeCycleError
        with self.assertRaises(Event):
            raise defaultSystemComponentLifeCycleError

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
                SystemComponentLifeCycleError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentLifeCycleError.to_dict()
        createdSystemComponentLifeCycleError = SystemComponentLifeCycleError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentLifeCycleError, SystemComponentLifeCycleError)
        assert createdSystemComponentLifeCycleError == self.systemComponentLifeCycleError
        assert createdSystemComponentLifeCycleError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentLifeCycleError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentLifeCycleError = SystemComponentLifeCycleError.__init_from_json__(self.systemComponentLifeCycleError.to_json())
        assert isinstance(createdSystemComponentLifeCycleError, SystemComponentLifeCycleError)
        assert createdSystemComponentLifeCycleError == self.systemComponentLifeCycleError

        with self.assertRaises(TypeError):
            SystemComponentLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentLifeCycleError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentLifeCycleError = SystemComponentLifeCycleError.__init_from_bytes__(self.systemComponentLifeCycleError.to_bytes())
        assert isinstance(createdSystemComponentLifeCycleError, SystemComponentLifeCycleError)
        assert createdSystemComponentLifeCycleError == self.systemComponentLifeCycleError

        with self.assertRaises(TypeError):
            SystemComponentLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentLifeCycleError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentLifeCycleError, attributeName, newValue)
            assert getattr(self.systemComponentLifeCycleError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentLifeCycleError, attributeName, badValue)
            assert getattr(self.systemComponentLifeCycleError, attributeName) == newValue

            self.systemComponentLifeCycleError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentLifeCycleError, attributeName, newValue)
            self.systemComponentLifeCycleError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentLifeCycleError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentLifeCycleError, attributeName)
            setattr(self.systemComponentLifeCycleError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentLifeCycleError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentLifeCycleError.check_attributes_conformity() == False
            assert self.systemComponentLifeCycleError.isConform == False
            assert str(self.systemComponentLifeCycleError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentLifeCycleError, f"_{attributeName}", value)
            assert getattr(self.systemComponentLifeCycleError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentLifeCycleError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentLifeCycleError.set_target_from_instance(source) == True
        assert self.systemComponentLifeCycleError.targetId == 55
        assert self.systemComponentLifeCycleError.targetClassUuid == source.uuid
        assert self.systemComponentLifeCycleError.targetClassName == source.className
        assert self.systemComponentLifeCycleError.targetClassId == 12
        assert self.systemComponentLifeCycleError.targetClassCode == 0x120
        assert self.systemComponentLifeCycleError.targetComponentName == source.componentName
        assert self.systemComponentLifeCycleError.targetComponentType == source.componentType
        assert self.systemComponentLifeCycleError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLifeCycleError.set_target_from_instance(badSource) == False
        assert self.systemComponentLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.systemComponentLifeCycleError.set_target_from_instance(source) == False

        self.systemComponentLifeCycleError.lock()
        assert self.systemComponentLifeCycleError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentLifeCycleError.set_target_from_component(source) == True
        assert self.systemComponentLifeCycleError.targetId == 55
        assert self.systemComponentLifeCycleError.targetClassUuid == source.uuid
        assert self.systemComponentLifeCycleError.targetClassName == source.className
        assert self.systemComponentLifeCycleError.targetClassId == 12
        assert self.systemComponentLifeCycleError.targetClassCode == 0x120
        assert self.systemComponentLifeCycleError.targetComponentName == source.componentName
        assert self.systemComponentLifeCycleError.targetComponentType == source.componentType
        assert self.systemComponentLifeCycleError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLifeCycleError.set_target_from_component(badSource) == False
        assert self.systemComponentLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.systemComponentLifeCycleError.set_target_from_component(source) == False

        self.systemComponentLifeCycleError.lock()
        assert self.systemComponentLifeCycleError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentLifeCycleError.update({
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
        assert self.systemComponentLifeCycleError.targetComponentName == "new component"
        assert self.systemComponentLifeCycleError.targetComponentType == "soundCard"
        assert self.systemComponentLifeCycleError.targetSystemId == 8
        assert self.systemComponentLifeCycleError.targetId == 43
        assert self.systemComponentLifeCycleError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentLifeCycleError.targetClassName == "NewTarget"
        assert self.systemComponentLifeCycleError.targetClassId == 11
        assert self.systemComponentLifeCycleError.targetClassCode == 257
        assert self.systemComponentLifeCycleError.description == "updated"

        assert self.systemComponentLifeCycleError.update({"unknownKey": 1}) == False
        assert self.systemComponentLifeCycleError.update("not_a_dict") == False
        assert self.systemComponentLifeCycleError.update({"readOnly": True}) == True
        assert self.systemComponentLifeCycleError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentLifeCycleError.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentLifeCycleError.checksum
        assert "checksum" not in self.systemComponentLifeCycleError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentLifeCycleError(readOnly=False)
        assert target.from_dict(self.systemComponentLifeCycleError.to_dict()) == True
        assert target == self.systemComponentLifeCycleError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentLifeCycleError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentLifeCycleError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentLifeCycleError)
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
        assert self.systemComponentLifeCycleError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentLifeCycleError.uuid == "restored-uuid"
        assert self.systemComponentLifeCycleError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentLifeCycleError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentLifeCycleError.checksum
        assert self.systemComponentLifeCycleError.restore_identity({}) == False
        assert self.systemComponentLifeCycleError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentLifeCycleError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentLifeCycleError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentLifeCycleError.clone()
            assert clone.uuid != self.systemComponentLifeCycleError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentLifeCycleError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentLifeCycleError = self.build_systemComponentLifeCycleError(readOnly=True)
        assert lockedSystemComponentLifeCycleError.unlock() == True
        assert lockedSystemComponentLifeCycleError.instanceVersion == 2
        assert lockedSystemComponentLifeCycleError.unlock() == False
        assert lockedSystemComponentLifeCycleError.instanceVersion == 2
