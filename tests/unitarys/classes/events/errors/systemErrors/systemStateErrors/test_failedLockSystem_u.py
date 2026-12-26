"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedLockSystem import *

class Test_failedLockSystem_u(unittest.TestCase):
    """
        testing class of the FailedLockSystem

            attribute:
                failedLockSystem: class to test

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

    def build_failedLockSystem(self, readOnly: bool = False):
        return FailedLockSystem(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedLockSystem",
            event="failed lock system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLockSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLockSystem",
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
            self.failedLockSystem = self.build_failedLockSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLockSystem, FailedLockSystem)
        assert isinstance(self.failedLockSystem, SystemStateError)
        assert isinstance(self.failedLockSystem, SystemError)
        assert isinstance(self.failedLockSystem, SystemEvent)
        assert isinstance(self.failedLockSystem, ClassStateError)
        assert isinstance(self.failedLockSystem, ClassStateEvent)
        assert isinstance(self.failedLockSystem, ClassError)
        assert isinstance(self.failedLockSystem, ClassEvent)
        assert isinstance(self.failedLockSystem, Error)
        assert isinstance(self.failedLockSystem, Event)
        assert isinstance(self.failedLockSystem, MainClass)
        assert isinstance(self.failedLockSystem, Exception)

        assert self.failedLockSystem.id == 1
        assert self.failedLockSystem.stateName == "readOnly"
        assert self.failedLockSystem.oldState == "False"
        assert self.failedLockSystem.newState == "True"
        assert self.failedLockSystem.targetSystemName == "office-computer"
        assert self.failedLockSystem.targetSystemMachine == "AMD64"
        assert self.failedLockSystem.targetSystemComponentCount == 4
        assert self.failedLockSystem.targetId == 42
        assert self.failedLockSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLockSystem.targetClassName == "TestTarget"
        assert self.failedLockSystem.targetClassId == 10
        assert self.failedLockSystem.targetClassCode == 256
        assert self.failedLockSystem.eventType == "failedLockSystem"
        assert self.failedLockSystem.event == "failed lock system"
        assert self.failedLockSystem.classType == "FailedLockSystem"
        assert self.failedLockSystem.className == "FailedLockSystem"
        assert self.failedLockSystem.isConform == True

    def test_creation(self):
        defaultFailedLockSystem = FailedLockSystem()
        assert defaultFailedLockSystem.id == 0
        assert defaultFailedLockSystem.readOnly == True
        assert defaultFailedLockSystem.stateName == "readOnly"
        assert defaultFailedLockSystem.oldState == "False"
        assert defaultFailedLockSystem.newState == "True"
        assert defaultFailedLockSystem.targetSystemName == ""
        assert defaultFailedLockSystem.targetSystemMachine == ""
        assert defaultFailedLockSystem.targetSystemComponentCount == 0
        assert defaultFailedLockSystem.targetId == 0
        assert defaultFailedLockSystem.targetClassUuid == ""
        assert defaultFailedLockSystem.targetClassName == ""
        assert defaultFailedLockSystem.targetClassId == 0
        assert defaultFailedLockSystem.targetClassCode == 0
        assert defaultFailedLockSystem.eventType == "systemStateError"
        assert defaultFailedLockSystem.event == "failed lock system"
        assert defaultFailedLockSystem.eventCode == 500
        assert defaultFailedLockSystem.eventLevel == 2
        assert defaultFailedLockSystem.classType == "FailedLockSystem"
        assert defaultFailedLockSystem.className == "FailedLockSystem"
        assert defaultFailedLockSystem.isConform == True

        with self.assertRaises(FailedLockSystem):
            raise defaultFailedLockSystem
        with self.assertRaises(SystemStateError):
            raise defaultFailedLockSystem
        with self.assertRaises(SystemError):
            raise defaultFailedLockSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedLockSystem
        with self.assertRaises(ClassStateError):
            raise defaultFailedLockSystem
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedLockSystem
        with self.assertRaises(ClassError):
            raise defaultFailedLockSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedLockSystem
        with self.assertRaises(Error):
            raise defaultFailedLockSystem
        with self.assertRaises(Event):
            raise defaultFailedLockSystem

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                FailedLockSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLockSystem.to_dict()
        createdFailedLockSystem = FailedLockSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedLockSystem, FailedLockSystem)
        assert createdFailedLockSystem == self.failedLockSystem
        assert createdFailedLockSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLockSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLockSystem = FailedLockSystem.__init_from_json__(self.failedLockSystem.to_json())
        assert isinstance(createdFailedLockSystem, FailedLockSystem)
        assert createdFailedLockSystem == self.failedLockSystem

        with self.assertRaises(TypeError):
            FailedLockSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLockSystem = FailedLockSystem.__init_from_bytes__(self.failedLockSystem.to_bytes())
        assert isinstance(createdFailedLockSystem, FailedLockSystem)
        assert createdFailedLockSystem == self.failedLockSystem

        with self.assertRaises(TypeError):
            FailedLockSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedLockSystem, attributeName, newValue)
            assert getattr(self.failedLockSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockSystem, attributeName, badValue)
            assert getattr(self.failedLockSystem, attributeName) == newValue

            self.failedLockSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLockSystem, attributeName, newValue)
            self.failedLockSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLockSystem.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedLockSystem, attributeName)
            setattr(self.failedLockSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedLockSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedLockSystem.check_attributes_conformity() == False
            assert self.failedLockSystem.isConform == False
            assert str(self.failedLockSystem) == NOT_CONFORM_TEXT

            setattr(self.failedLockSystem, f"_{attributeName}", value)
            assert getattr(self.failedLockSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedLockSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLockSystem.set_target_from_instance(source) == True
        assert self.failedLockSystem.targetId == 55
        assert self.failedLockSystem.targetClassUuid == source.uuid
        assert self.failedLockSystem.targetClassName == source.className
        assert self.failedLockSystem.targetClassId == 12
        assert self.failedLockSystem.targetClassCode == 0x120
        assert self.failedLockSystem.targetSystemName == source.systemName
        assert self.failedLockSystem.targetSystemMachine == source.systemMachine
        assert self.failedLockSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedLockSystem.set_target_from_instance(badSource) == False
        assert self.failedLockSystem.targetId == 55

        source._systemName = 123
        assert self.failedLockSystem.set_target_from_instance(source) == False

        self.failedLockSystem.lock()
        assert self.failedLockSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedLockSystem.set_target_from_system(source) == True
        assert self.failedLockSystem.targetId == 55
        assert self.failedLockSystem.targetClassUuid == source.uuid
        assert self.failedLockSystem.targetClassName == source.className
        assert self.failedLockSystem.targetClassId == 12
        assert self.failedLockSystem.targetClassCode == 0x120
        assert self.failedLockSystem.targetSystemName == source.systemName
        assert self.failedLockSystem.targetSystemMachine == source.systemMachine
        assert self.failedLockSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedLockSystem.set_target_from_system(badSource) == False
        assert self.failedLockSystem.targetId == 55

        source._systemName = 123
        assert self.failedLockSystem.set_target_from_system(source) == False

        self.failedLockSystem.lock()
        assert self.failedLockSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLockSystem.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.failedLockSystem.stateName == "isActive"
        assert self.failedLockSystem.oldState == "old"
        assert self.failedLockSystem.newState == "new"
        assert self.failedLockSystem.targetSystemName == "new-computer"
        assert self.failedLockSystem.targetSystemMachine == "arm64"
        assert self.failedLockSystem.targetSystemComponentCount == 5
        assert self.failedLockSystem.targetId == 43
        assert self.failedLockSystem.targetClassUuid == "new-target-uuid"
        assert self.failedLockSystem.targetClassName == "NewTarget"
        assert self.failedLockSystem.targetClassId == 11
        assert self.failedLockSystem.targetClassCode == 257
        assert self.failedLockSystem.description == "updated"

        assert self.failedLockSystem.update({"unknownKey": 1}) == False
        assert self.failedLockSystem.update("not_a_dict") == False
        assert self.failedLockSystem.update({"readOnly": True}) == True
        assert self.failedLockSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLockSystem.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedLockSystem.checksum
        assert "checksum" not in self.failedLockSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLockSystem(readOnly=False)
        assert target.from_dict(self.failedLockSystem.to_dict()) == True
        assert target == self.failedLockSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLockSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLockSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLockSystem)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.failedLockSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLockSystem.uuid == "restored-uuid"
        assert self.failedLockSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLockSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLockSystem.checksum
        assert self.failedLockSystem.restore_identity({}) == False
        assert self.failedLockSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLockSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLockSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLockSystem.clone()
            assert clone.uuid != self.failedLockSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLockSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLockSystem = self.build_failedLockSystem(readOnly=True)
        assert lockedFailedLockSystem.unlock() == True
        assert lockedFailedLockSystem.instanceVersion == 2
        assert lockedFailedLockSystem.unlock() == False
        assert lockedFailedLockSystem.instanceVersion == 2
