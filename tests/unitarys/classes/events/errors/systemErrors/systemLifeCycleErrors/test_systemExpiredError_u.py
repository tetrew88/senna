"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemExpiredError import *

class Test_systemExpiredError_u(unittest.TestCase):
    """
        testing class of the SystemExpiredError

            attribute:
                systemExpiredError: class to test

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

    def build_systemExpiredError(self, readOnly: bool = False):
        return SystemExpiredError(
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
            eventType="systemExpiredError",
            event="system expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemExpiredError",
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
            self.systemExpiredError = self.build_systemExpiredError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemExpiredError, SystemExpiredError)
        assert isinstance(self.systemExpiredError, SystemLifeCycleError)
        assert isinstance(self.systemExpiredError, SystemError)
        assert isinstance(self.systemExpiredError, SystemEvent)
        assert isinstance(self.systemExpiredError, ClassLifeCycleError)
        assert isinstance(self.systemExpiredError, ClassLifeCycleEvent)
        assert isinstance(self.systemExpiredError, ClassError)
        assert isinstance(self.systemExpiredError, ClassEvent)
        assert isinstance(self.systemExpiredError, Error)
        assert isinstance(self.systemExpiredError, Event)
        assert isinstance(self.systemExpiredError, MainClass)
        assert isinstance(self.systemExpiredError, Exception)

        assert self.systemExpiredError.id == 1
        assert self.systemExpiredError.targetSystemName == "office-computer"
        assert self.systemExpiredError.targetSystemMachine == "AMD64"
        assert self.systemExpiredError.targetSystemComponentCount == 4
        assert self.systemExpiredError.targetId == 42
        assert self.systemExpiredError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemExpiredError.targetClassName == "TestTarget"
        assert self.systemExpiredError.targetClassId == 10
        assert self.systemExpiredError.targetClassCode == 256
        assert self.systemExpiredError.eventType == "systemExpiredError"
        assert self.systemExpiredError.event == "system expired error"
        assert self.systemExpiredError.classType == "SystemExpiredError"
        assert self.systemExpiredError.className == "SystemExpiredError"
        assert self.systemExpiredError.isConform == True

    def test_creation(self):
        defaultSystemExpiredError = SystemExpiredError()
        assert defaultSystemExpiredError.id == 0
        assert defaultSystemExpiredError.readOnly == True
        assert defaultSystemExpiredError.targetSystemName == ""
        assert defaultSystemExpiredError.targetSystemMachine == ""
        assert defaultSystemExpiredError.targetSystemComponentCount == 0
        assert defaultSystemExpiredError.targetId == 0
        assert defaultSystemExpiredError.targetClassUuid == ""
        assert defaultSystemExpiredError.targetClassName == ""
        assert defaultSystemExpiredError.targetClassId == 0
        assert defaultSystemExpiredError.targetClassCode == 0
        assert defaultSystemExpiredError.eventType == "systemLifeCycleError"
        assert defaultSystemExpiredError.event == "system expired error"
        assert defaultSystemExpiredError.eventCode == 410
        assert defaultSystemExpiredError.eventLevel == 2
        assert defaultSystemExpiredError.classType == "SystemExpiredError"
        assert defaultSystemExpiredError.className == "SystemExpiredError"
        assert defaultSystemExpiredError.isConform == True

        with self.assertRaises(SystemExpiredError):
            raise defaultSystemExpiredError
        with self.assertRaises(SystemLifeCycleError):
            raise defaultSystemExpiredError
        with self.assertRaises(SystemError):
            raise defaultSystemExpiredError
        with self.assertRaises(SystemEvent):
            raise defaultSystemExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultSystemExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemExpiredError
        with self.assertRaises(ClassError):
            raise defaultSystemExpiredError
        with self.assertRaises(ClassEvent):
            raise defaultSystemExpiredError
        with self.assertRaises(Error):
            raise defaultSystemExpiredError
        with self.assertRaises(Event):
            raise defaultSystemExpiredError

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
                SystemExpiredError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemExpiredError.to_dict()
        createdSystemExpiredError = SystemExpiredError.__init_from_dict__(validDict)
        assert isinstance(createdSystemExpiredError, SystemExpiredError)
        assert createdSystemExpiredError == self.systemExpiredError
        assert createdSystemExpiredError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemExpiredError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemExpiredError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemExpiredError = SystemExpiredError.__init_from_json__(self.systemExpiredError.to_json())
        assert isinstance(createdSystemExpiredError, SystemExpiredError)
        assert createdSystemExpiredError == self.systemExpiredError

        with self.assertRaises(TypeError):
            SystemExpiredError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemExpiredError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemExpiredError = SystemExpiredError.__init_from_bytes__(self.systemExpiredError.to_bytes())
        assert isinstance(createdSystemExpiredError, SystemExpiredError)
        assert createdSystemExpiredError == self.systemExpiredError

        with self.assertRaises(TypeError):
            SystemExpiredError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemExpiredError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemExpiredError, attributeName, newValue)
            assert getattr(self.systemExpiredError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemExpiredError, attributeName, badValue)
            assert getattr(self.systemExpiredError, attributeName) == newValue

            self.systemExpiredError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemExpiredError, attributeName, newValue)
            self.systemExpiredError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemExpiredError.check_attributes_conformity() == True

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
            value = getattr(self.systemExpiredError, attributeName)
            setattr(self.systemExpiredError, f"_{attributeName}", badValue)
            assert getattr(self.systemExpiredError, f"check_{attributeName}_conformity")() == False
            assert self.systemExpiredError.check_attributes_conformity() == False
            assert self.systemExpiredError.isConform == False
            assert str(self.systemExpiredError) == NOT_CONFORM_TEXT

            setattr(self.systemExpiredError, f"_{attributeName}", value)
            assert getattr(self.systemExpiredError, f"check_{attributeName}_conformity")() == True
            assert self.systemExpiredError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemExpiredError.set_target_from_instance(source) == True
        assert self.systemExpiredError.targetId == 55
        assert self.systemExpiredError.targetClassUuid == source.uuid
        assert self.systemExpiredError.targetClassName == source.className
        assert self.systemExpiredError.targetClassId == 12
        assert self.systemExpiredError.targetClassCode == 0x120
        assert self.systemExpiredError.targetSystemName == source.systemName
        assert self.systemExpiredError.targetSystemMachine == source.systemMachine
        assert self.systemExpiredError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemExpiredError.set_target_from_instance(badSource) == False
        assert self.systemExpiredError.targetId == 55

        source._systemName = 123
        assert self.systemExpiredError.set_target_from_instance(source) == False

        self.systemExpiredError.lock()
        assert self.systemExpiredError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemExpiredError.set_target_from_system(source) == True
        assert self.systemExpiredError.targetId == 55
        assert self.systemExpiredError.targetClassUuid == source.uuid
        assert self.systemExpiredError.targetClassName == source.className
        assert self.systemExpiredError.targetClassId == 12
        assert self.systemExpiredError.targetClassCode == 0x120
        assert self.systemExpiredError.targetSystemName == source.systemName
        assert self.systemExpiredError.targetSystemMachine == source.systemMachine
        assert self.systemExpiredError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemExpiredError.set_target_from_system(badSource) == False
        assert self.systemExpiredError.targetId == 55

        source._systemName = 123
        assert self.systemExpiredError.set_target_from_system(source) == False

        self.systemExpiredError.lock()
        assert self.systemExpiredError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemExpiredError.update({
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
        assert self.systemExpiredError.targetSystemName == "new-computer"
        assert self.systemExpiredError.targetSystemMachine == "arm64"
        assert self.systemExpiredError.targetSystemComponentCount == 5
        assert self.systemExpiredError.targetId == 43
        assert self.systemExpiredError.targetClassUuid == "new-target-uuid"
        assert self.systemExpiredError.targetClassName == "NewTarget"
        assert self.systemExpiredError.targetClassId == 11
        assert self.systemExpiredError.targetClassCode == 257
        assert self.systemExpiredError.description == "updated"

        assert self.systemExpiredError.update({"unknownKey": 1}) == False
        assert self.systemExpiredError.update("not_a_dict") == False
        assert self.systemExpiredError.update({"readOnly": True}) == True
        assert self.systemExpiredError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemExpiredError.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemExpiredError.checksum
        assert "checksum" not in self.systemExpiredError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemExpiredError(readOnly=False)
        assert target.from_dict(self.systemExpiredError.to_dict()) == True
        assert target == self.systemExpiredError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemExpiredError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemExpiredError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemExpiredError)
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
        assert self.systemExpiredError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemExpiredError.uuid == "restored-uuid"
        assert self.systemExpiredError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemExpiredError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemExpiredError.checksum
        assert self.systemExpiredError.restore_identity({}) == False
        assert self.systemExpiredError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemExpiredError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemExpiredError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemExpiredError.clone()
            assert clone.uuid != self.systemExpiredError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemExpiredError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemExpiredError = self.build_systemExpiredError(readOnly=True)
        assert lockedSystemExpiredError.unlock() == True
        assert lockedSystemExpiredError.instanceVersion == 2
        assert lockedSystemExpiredError.unlock() == False
        assert lockedSystemExpiredError.instanceVersion == 2
