"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemLifeCycleError import *

class Test_systemLifeCycleError_u(unittest.TestCase):
    """
        testing class of the SystemLifeCycleError

            attribute:
                systemLifeCycleError: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_system
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemLifeCycleError(self, readOnly: bool = False):
        return SystemLifeCycleError(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemLifeCycleError",
            event="system life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLifeCycleError",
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
            self.systemLifeCycleError = self.build_systemLifeCycleError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemLifeCycleError, SystemLifeCycleError)
        assert isinstance(self.systemLifeCycleError, SystemError)
        assert isinstance(self.systemLifeCycleError, SystemEvent)
        assert isinstance(self.systemLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.systemLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.systemLifeCycleError, ClassError)
        assert isinstance(self.systemLifeCycleError, ClassEvent)
        assert isinstance(self.systemLifeCycleError, Error)
        assert isinstance(self.systemLifeCycleError, Event)
        assert isinstance(self.systemLifeCycleError, MainClass)
        assert isinstance(self.systemLifeCycleError, Exception)

        assert self.systemLifeCycleError.id == 1
        assert self.systemLifeCycleError.targetSystemName == "office-computer"
        assert self.systemLifeCycleError.targetSystemMachine == "AMD64"
        assert self.systemLifeCycleError.targetSystemComponentCount == 4
        assert self.systemLifeCycleError.targetId == 42
        assert self.systemLifeCycleError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemLifeCycleError.targetClassName == "TestTarget"
        assert self.systemLifeCycleError.targetClassId == 10
        assert self.systemLifeCycleError.targetClassCode == 256
        assert self.systemLifeCycleError.eventType == "systemLifeCycleError"
        assert self.systemLifeCycleError.event == "system life cycle error"
        assert self.systemLifeCycleError.classType == "SystemLifeCycleError"
        assert self.systemLifeCycleError.className == "SystemLifeCycleError"
        assert self.systemLifeCycleError.isConform == True

    def test_creation(self):
        defaultSystemLifeCycleError = SystemLifeCycleError()
        assert defaultSystemLifeCycleError.id == 0
        assert defaultSystemLifeCycleError.readOnly == True
        assert defaultSystemLifeCycleError.targetSystemName == ""
        assert defaultSystemLifeCycleError.targetSystemMachine == ""
        assert defaultSystemLifeCycleError.targetSystemComponentCount == 0
        assert defaultSystemLifeCycleError.targetId == 0
        assert defaultSystemLifeCycleError.targetClassUuid == ""
        assert defaultSystemLifeCycleError.targetClassName == ""
        assert defaultSystemLifeCycleError.targetClassId == 0
        assert defaultSystemLifeCycleError.targetClassCode == 0
        assert defaultSystemLifeCycleError.eventType == "systemLifeCycleError"
        assert defaultSystemLifeCycleError.event == "system life cycle error"
        assert defaultSystemLifeCycleError.eventCode == 500
        assert defaultSystemLifeCycleError.eventLevel == 2
        assert defaultSystemLifeCycleError.classType == "SystemLifeCycleError"
        assert defaultSystemLifeCycleError.className == "SystemLifeCycleError"
        assert defaultSystemLifeCycleError.isConform == True

        with self.assertRaises(SystemLifeCycleError):
            raise defaultSystemLifeCycleError
        with self.assertRaises(SystemError):
            raise defaultSystemLifeCycleError
        with self.assertRaises(SystemEvent):
            raise defaultSystemLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultSystemLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemLifeCycleError
        with self.assertRaises(ClassError):
            raise defaultSystemLifeCycleError
        with self.assertRaises(ClassEvent):
            raise defaultSystemLifeCycleError
        with self.assertRaises(Error):
            raise defaultSystemLifeCycleError
        with self.assertRaises(Event):
            raise defaultSystemLifeCycleError

        for attributeName, badValue in [
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                SystemLifeCycleError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemLifeCycleError.to_dict()
        createdSystemLifeCycleError = SystemLifeCycleError.__init_from_dict__(validDict)
        assert isinstance(createdSystemLifeCycleError, SystemLifeCycleError)
        assert createdSystemLifeCycleError == self.systemLifeCycleError
        assert createdSystemLifeCycleError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemLifeCycleError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemLifeCycleError = SystemLifeCycleError.__init_from_json__(self.systemLifeCycleError.to_json())
        assert isinstance(createdSystemLifeCycleError, SystemLifeCycleError)
        assert createdSystemLifeCycleError == self.systemLifeCycleError

        with self.assertRaises(TypeError):
            SystemLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemLifeCycleError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemLifeCycleError = SystemLifeCycleError.__init_from_bytes__(self.systemLifeCycleError.to_bytes())
        assert isinstance(createdSystemLifeCycleError, SystemLifeCycleError)
        assert createdSystemLifeCycleError == self.systemLifeCycleError

        with self.assertRaises(TypeError):
            SystemLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemLifeCycleError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemLifeCycleError, attributeName, newValue)
            assert getattr(self.systemLifeCycleError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemLifeCycleError, attributeName, badValue)
            assert getattr(self.systemLifeCycleError, attributeName) == newValue

            self.systemLifeCycleError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemLifeCycleError, attributeName, newValue)
            self.systemLifeCycleError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemLifeCycleError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemLifeCycleError, attributeName)
            setattr(self.systemLifeCycleError, f"_{attributeName}", badValue)
            assert getattr(self.systemLifeCycleError, f"check_{attributeName}_conformity")() == False
            assert self.systemLifeCycleError.check_attributes_conformity() == False
            assert self.systemLifeCycleError.isConform == False
            assert str(self.systemLifeCycleError) == NOT_CONFORM_TEXT

            setattr(self.systemLifeCycleError, f"_{attributeName}", value)
            assert getattr(self.systemLifeCycleError, f"check_{attributeName}_conformity")() == True
            assert self.systemLifeCycleError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemLifeCycleError.set_target_from_instance(source) == True
        assert self.systemLifeCycleError.targetId == 55
        assert self.systemLifeCycleError.targetClassUuid == source.uuid
        assert self.systemLifeCycleError.targetClassName == source.className
        assert self.systemLifeCycleError.targetClassId == 12
        assert self.systemLifeCycleError.targetClassCode == 0x120
        assert self.systemLifeCycleError.targetSystemName == source.systemName
        assert self.systemLifeCycleError.targetSystemMachine == source.systemMachine
        assert self.systemLifeCycleError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLifeCycleError.set_target_from_instance(badSource) == False
        assert self.systemLifeCycleError.targetId == 55

        source._systemName = 123
        assert self.systemLifeCycleError.set_target_from_instance(source) == False

        self.systemLifeCycleError.lock()
        assert self.systemLifeCycleError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemLifeCycleError.set_target_from_system(source) == True
        assert self.systemLifeCycleError.targetId == 55
        assert self.systemLifeCycleError.targetClassUuid == source.uuid
        assert self.systemLifeCycleError.targetClassName == source.className
        assert self.systemLifeCycleError.targetClassId == 12
        assert self.systemLifeCycleError.targetClassCode == 0x120
        assert self.systemLifeCycleError.targetSystemName == source.systemName
        assert self.systemLifeCycleError.targetSystemMachine == source.systemMachine
        assert self.systemLifeCycleError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLifeCycleError.set_target_from_system(badSource) == False
        assert self.systemLifeCycleError.targetId == 55

        source._systemName = 123
        assert self.systemLifeCycleError.set_target_from_system(source) == False

        self.systemLifeCycleError.lock()
        assert self.systemLifeCycleError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemLifeCycleError.update({
            "targetSystemName": "new-computer",
            "targetSystemMachine": "arm64",
            "targetSystemComponentCount": 5,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.systemLifeCycleError.targetSystemName == "new-computer"
        assert self.systemLifeCycleError.targetSystemMachine == "arm64"
        assert self.systemLifeCycleError.targetSystemComponentCount == 5
        assert self.systemLifeCycleError.targetId == 43
        assert self.systemLifeCycleError.targetClassUuid == "new-target-uuid"
        assert self.systemLifeCycleError.targetClassName == "NewTarget"
        assert self.systemLifeCycleError.targetClassId == 11
        assert self.systemLifeCycleError.targetClassCode == 257
        assert self.systemLifeCycleError.description == "updated"

        assert self.systemLifeCycleError.update({"unknownKey": 1}) == False
        assert self.systemLifeCycleError.update("not_a_dict") == False
        assert self.systemLifeCycleError.update({"readOnly": True}) == True
        assert self.systemLifeCycleError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemLifeCycleError.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemLifeCycleError.checksum
        assert "checksum" not in self.systemLifeCycleError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemLifeCycleError(readOnly=False)
        assert target.from_dict(self.systemLifeCycleError.to_dict()) == True
        assert target == self.systemLifeCycleError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemLifeCycleError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemLifeCycleError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemLifeCycleError)
        assert "targetSystemName: office-computer" in text
        assert "targetSystemMachine: AMD64" in text
        assert "targetSystemComponentCount: 4" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.systemLifeCycleError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemLifeCycleError.uuid == "restored-uuid"
        assert self.systemLifeCycleError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemLifeCycleError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemLifeCycleError.checksum
        assert self.systemLifeCycleError.restore_identity({}) == False
        assert self.systemLifeCycleError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemLifeCycleError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemLifeCycleError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemLifeCycleError.clone()
            assert clone.uuid != self.systemLifeCycleError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemLifeCycleError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemLifeCycleError = self.build_systemLifeCycleError(readOnly=True)
        assert lockedSystemLifeCycleError.unlock() == True
        assert lockedSystemLifeCycleError.instanceVersion == 2
        assert lockedSystemLifeCycleError.unlock() == False
        assert lockedSystemLifeCycleError.instanceVersion == 2
