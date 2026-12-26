"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedUnlockSystem import *

class Test_failedUnlockSystem_u(unittest.TestCase):
    """
        testing class of the FailedUnlockSystem

            attribute:
                failedUnlockSystem: class to test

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

    def build_failedUnlockSystem(self, readOnly: bool = False):
        return FailedUnlockSystem(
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
            eventType="failedUnlockSystem",
            event="failed unlock system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockSystem",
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
            self.failedUnlockSystem = self.build_failedUnlockSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnlockSystem, FailedUnlockSystem)
        assert isinstance(self.failedUnlockSystem, SystemStateError)
        assert isinstance(self.failedUnlockSystem, SystemError)
        assert isinstance(self.failedUnlockSystem, SystemEvent)
        assert isinstance(self.failedUnlockSystem, ClassStateError)
        assert isinstance(self.failedUnlockSystem, ClassStateEvent)
        assert isinstance(self.failedUnlockSystem, ClassError)
        assert isinstance(self.failedUnlockSystem, ClassEvent)
        assert isinstance(self.failedUnlockSystem, Error)
        assert isinstance(self.failedUnlockSystem, Event)
        assert isinstance(self.failedUnlockSystem, MainClass)
        assert isinstance(self.failedUnlockSystem, Exception)

        assert self.failedUnlockSystem.id == 1
        assert self.failedUnlockSystem.stateName == "readOnly"
        assert self.failedUnlockSystem.oldState == "False"
        assert self.failedUnlockSystem.newState == "True"
        assert self.failedUnlockSystem.targetSystemName == "office-computer"
        assert self.failedUnlockSystem.targetSystemMachine == "AMD64"
        assert self.failedUnlockSystem.targetSystemComponentCount == 4
        assert self.failedUnlockSystem.targetId == 42
        assert self.failedUnlockSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnlockSystem.targetClassName == "TestTarget"
        assert self.failedUnlockSystem.targetClassId == 10
        assert self.failedUnlockSystem.targetClassCode == 256
        assert self.failedUnlockSystem.eventType == "failedUnlockSystem"
        assert self.failedUnlockSystem.event == "failed unlock system"
        assert self.failedUnlockSystem.classType == "FailedUnlockSystem"
        assert self.failedUnlockSystem.className == "FailedUnlockSystem"
        assert self.failedUnlockSystem.isConform == True

    def test_creation(self):
        defaultFailedUnlockSystem = FailedUnlockSystem()
        assert defaultFailedUnlockSystem.id == 0
        assert defaultFailedUnlockSystem.readOnly == True
        assert defaultFailedUnlockSystem.stateName == "readOnly"
        assert defaultFailedUnlockSystem.oldState == "True"
        assert defaultFailedUnlockSystem.newState == "False"
        assert defaultFailedUnlockSystem.targetSystemName == ""
        assert defaultFailedUnlockSystem.targetSystemMachine == ""
        assert defaultFailedUnlockSystem.targetSystemComponentCount == 0
        assert defaultFailedUnlockSystem.targetId == 0
        assert defaultFailedUnlockSystem.targetClassUuid == ""
        assert defaultFailedUnlockSystem.targetClassName == ""
        assert defaultFailedUnlockSystem.targetClassId == 0
        assert defaultFailedUnlockSystem.targetClassCode == 0
        assert defaultFailedUnlockSystem.eventType == "systemStateError"
        assert defaultFailedUnlockSystem.event == "failed unlock system"
        assert defaultFailedUnlockSystem.eventCode == 500
        assert defaultFailedUnlockSystem.eventLevel == 2
        assert defaultFailedUnlockSystem.classType == "FailedUnlockSystem"
        assert defaultFailedUnlockSystem.className == "FailedUnlockSystem"
        assert defaultFailedUnlockSystem.isConform == True

        with self.assertRaises(FailedUnlockSystem):
            raise defaultFailedUnlockSystem
        with self.assertRaises(SystemStateError):
            raise defaultFailedUnlockSystem
        with self.assertRaises(SystemError):
            raise defaultFailedUnlockSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedUnlockSystem
        with self.assertRaises(ClassStateError):
            raise defaultFailedUnlockSystem
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedUnlockSystem
        with self.assertRaises(ClassError):
            raise defaultFailedUnlockSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnlockSystem
        with self.assertRaises(Error):
            raise defaultFailedUnlockSystem
        with self.assertRaises(Event):
            raise defaultFailedUnlockSystem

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
                FailedUnlockSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnlockSystem.to_dict()
        createdFailedUnlockSystem = FailedUnlockSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnlockSystem, FailedUnlockSystem)
        assert createdFailedUnlockSystem == self.failedUnlockSystem
        assert createdFailedUnlockSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnlockSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnlockSystem = FailedUnlockSystem.__init_from_json__(self.failedUnlockSystem.to_json())
        assert isinstance(createdFailedUnlockSystem, FailedUnlockSystem)
        assert createdFailedUnlockSystem == self.failedUnlockSystem

        with self.assertRaises(TypeError):
            FailedUnlockSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnlockSystem = FailedUnlockSystem.__init_from_bytes__(self.failedUnlockSystem.to_bytes())
        assert isinstance(createdFailedUnlockSystem, FailedUnlockSystem)
        assert createdFailedUnlockSystem == self.failedUnlockSystem

        with self.assertRaises(TypeError):
            FailedUnlockSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnlockSystem, attributeName, newValue)
            assert getattr(self.failedUnlockSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnlockSystem, attributeName, badValue)
            assert getattr(self.failedUnlockSystem, attributeName) == newValue

            self.failedUnlockSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnlockSystem, attributeName, newValue)
            self.failedUnlockSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnlockSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedUnlockSystem, attributeName)
            setattr(self.failedUnlockSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedUnlockSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedUnlockSystem.check_attributes_conformity() == False
            assert self.failedUnlockSystem.isConform == False
            assert str(self.failedUnlockSystem) == NOT_CONFORM_TEXT

            setattr(self.failedUnlockSystem, f"_{attributeName}", value)
            assert getattr(self.failedUnlockSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedUnlockSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnlockSystem.set_target_from_instance(source) == True
        assert self.failedUnlockSystem.targetId == 55
        assert self.failedUnlockSystem.targetClassUuid == source.uuid
        assert self.failedUnlockSystem.targetClassName == source.className
        assert self.failedUnlockSystem.targetClassId == 12
        assert self.failedUnlockSystem.targetClassCode == 0x120
        assert self.failedUnlockSystem.targetSystemName == source.systemName
        assert self.failedUnlockSystem.targetSystemMachine == source.systemMachine
        assert self.failedUnlockSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUnlockSystem.set_target_from_instance(badSource) == False
        assert self.failedUnlockSystem.targetId == 55

        source._systemName = 123
        assert self.failedUnlockSystem.set_target_from_instance(source) == False

        self.failedUnlockSystem.lock()
        assert self.failedUnlockSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUnlockSystem.set_target_from_system(source) == True
        assert self.failedUnlockSystem.targetId == 55
        assert self.failedUnlockSystem.targetClassUuid == source.uuid
        assert self.failedUnlockSystem.targetClassName == source.className
        assert self.failedUnlockSystem.targetClassId == 12
        assert self.failedUnlockSystem.targetClassCode == 0x120
        assert self.failedUnlockSystem.targetSystemName == source.systemName
        assert self.failedUnlockSystem.targetSystemMachine == source.systemMachine
        assert self.failedUnlockSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUnlockSystem.set_target_from_system(badSource) == False
        assert self.failedUnlockSystem.targetId == 55

        source._systemName = 123
        assert self.failedUnlockSystem.set_target_from_system(source) == False

        self.failedUnlockSystem.lock()
        assert self.failedUnlockSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnlockSystem.update({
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
        assert self.failedUnlockSystem.stateName == "isActive"
        assert self.failedUnlockSystem.oldState == "old"
        assert self.failedUnlockSystem.newState == "new"
        assert self.failedUnlockSystem.targetSystemName == "new-computer"
        assert self.failedUnlockSystem.targetSystemMachine == "arm64"
        assert self.failedUnlockSystem.targetSystemComponentCount == 5
        assert self.failedUnlockSystem.targetId == 43
        assert self.failedUnlockSystem.targetClassUuid == "new-target-uuid"
        assert self.failedUnlockSystem.targetClassName == "NewTarget"
        assert self.failedUnlockSystem.targetClassId == 11
        assert self.failedUnlockSystem.targetClassCode == 257
        assert self.failedUnlockSystem.description == "updated"

        assert self.failedUnlockSystem.update({"unknownKey": 1}) == False
        assert self.failedUnlockSystem.update("not_a_dict") == False
        assert self.failedUnlockSystem.update({"readOnly": True}) == True
        assert self.failedUnlockSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnlockSystem.to_dict()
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
        assert data["checksum"] == self.failedUnlockSystem.checksum
        assert "checksum" not in self.failedUnlockSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnlockSystem(readOnly=False)
        assert target.from_dict(self.failedUnlockSystem.to_dict()) == True
        assert target == self.failedUnlockSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnlockSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnlockSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnlockSystem)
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
        assert self.failedUnlockSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnlockSystem.uuid == "restored-uuid"
        assert self.failedUnlockSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnlockSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnlockSystem.checksum
        assert self.failedUnlockSystem.restore_identity({}) == False
        assert self.failedUnlockSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnlockSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnlockSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnlockSystem.clone()
            assert clone.uuid != self.failedUnlockSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnlockSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnlockSystem = self.build_failedUnlockSystem(readOnly=True)
        assert lockedFailedUnlockSystem.unlock() == True
        assert lockedFailedUnlockSystem.instanceVersion == 2
        assert lockedFailedUnlockSystem.unlock() == False
        assert lockedFailedUnlockSystem.instanceVersion == 2
