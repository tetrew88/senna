"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedDisableSystem import *

class Test_failedDisableSystem_u(unittest.TestCase):
    """
        testing class of the FailedDisableSystem

            attribute:
                failedDisableSystem: class to test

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

    def build_failedDisableSystem(self, readOnly: bool = False):
        return FailedDisableSystem(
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
            eventType="failedDisableSystem",
            event="failed disable system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableSystem",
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
            self.failedDisableSystem = self.build_failedDisableSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDisableSystem, FailedDisableSystem)
        assert isinstance(self.failedDisableSystem, SystemStateError)
        assert isinstance(self.failedDisableSystem, SystemError)
        assert isinstance(self.failedDisableSystem, SystemEvent)
        assert isinstance(self.failedDisableSystem, ClassStateError)
        assert isinstance(self.failedDisableSystem, ClassStateEvent)
        assert isinstance(self.failedDisableSystem, ClassError)
        assert isinstance(self.failedDisableSystem, ClassEvent)
        assert isinstance(self.failedDisableSystem, Error)
        assert isinstance(self.failedDisableSystem, Event)
        assert isinstance(self.failedDisableSystem, MainClass)
        assert isinstance(self.failedDisableSystem, Exception)

        assert self.failedDisableSystem.id == 1
        assert self.failedDisableSystem.stateName == "readOnly"
        assert self.failedDisableSystem.oldState == "False"
        assert self.failedDisableSystem.newState == "True"
        assert self.failedDisableSystem.targetSystemName == "office-computer"
        assert self.failedDisableSystem.targetSystemMachine == "AMD64"
        assert self.failedDisableSystem.targetSystemComponentCount == 4
        assert self.failedDisableSystem.targetId == 42
        assert self.failedDisableSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDisableSystem.targetClassName == "TestTarget"
        assert self.failedDisableSystem.targetClassId == 10
        assert self.failedDisableSystem.targetClassCode == 256
        assert self.failedDisableSystem.eventType == "failedDisableSystem"
        assert self.failedDisableSystem.event == "failed disable system"
        assert self.failedDisableSystem.classType == "FailedDisableSystem"
        assert self.failedDisableSystem.className == "FailedDisableSystem"
        assert self.failedDisableSystem.isConform == True

    def test_creation(self):
        defaultFailedDisableSystem = FailedDisableSystem()
        assert defaultFailedDisableSystem.id == 0
        assert defaultFailedDisableSystem.readOnly == True
        assert defaultFailedDisableSystem.stateName == "isActive"
        assert defaultFailedDisableSystem.oldState == "True"
        assert defaultFailedDisableSystem.newState == "False"
        assert defaultFailedDisableSystem.targetSystemName == ""
        assert defaultFailedDisableSystem.targetSystemMachine == ""
        assert defaultFailedDisableSystem.targetSystemComponentCount == 0
        assert defaultFailedDisableSystem.targetId == 0
        assert defaultFailedDisableSystem.targetClassUuid == ""
        assert defaultFailedDisableSystem.targetClassName == ""
        assert defaultFailedDisableSystem.targetClassId == 0
        assert defaultFailedDisableSystem.targetClassCode == 0
        assert defaultFailedDisableSystem.eventType == "systemStateError"
        assert defaultFailedDisableSystem.event == "failed disable system"
        assert defaultFailedDisableSystem.eventCode == 500
        assert defaultFailedDisableSystem.eventLevel == 2
        assert defaultFailedDisableSystem.classType == "FailedDisableSystem"
        assert defaultFailedDisableSystem.className == "FailedDisableSystem"
        assert defaultFailedDisableSystem.isConform == True

        with self.assertRaises(FailedDisableSystem):
            raise defaultFailedDisableSystem
        with self.assertRaises(SystemStateError):
            raise defaultFailedDisableSystem
        with self.assertRaises(SystemError):
            raise defaultFailedDisableSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedDisableSystem
        with self.assertRaises(ClassStateError):
            raise defaultFailedDisableSystem
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedDisableSystem
        with self.assertRaises(ClassError):
            raise defaultFailedDisableSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedDisableSystem
        with self.assertRaises(Error):
            raise defaultFailedDisableSystem
        with self.assertRaises(Event):
            raise defaultFailedDisableSystem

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
                FailedDisableSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDisableSystem.to_dict()
        createdFailedDisableSystem = FailedDisableSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedDisableSystem, FailedDisableSystem)
        assert createdFailedDisableSystem == self.failedDisableSystem
        assert createdFailedDisableSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDisableSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDisableSystem = FailedDisableSystem.__init_from_json__(self.failedDisableSystem.to_json())
        assert isinstance(createdFailedDisableSystem, FailedDisableSystem)
        assert createdFailedDisableSystem == self.failedDisableSystem

        with self.assertRaises(TypeError):
            FailedDisableSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDisableSystem = FailedDisableSystem.__init_from_bytes__(self.failedDisableSystem.to_bytes())
        assert isinstance(createdFailedDisableSystem, FailedDisableSystem)
        assert createdFailedDisableSystem == self.failedDisableSystem

        with self.assertRaises(TypeError):
            FailedDisableSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedDisableSystem, attributeName, newValue)
            assert getattr(self.failedDisableSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDisableSystem, attributeName, badValue)
            assert getattr(self.failedDisableSystem, attributeName) == newValue

            self.failedDisableSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDisableSystem, attributeName, newValue)
            self.failedDisableSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDisableSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedDisableSystem, attributeName)
            setattr(self.failedDisableSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedDisableSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedDisableSystem.check_attributes_conformity() == False
            assert self.failedDisableSystem.isConform == False
            assert str(self.failedDisableSystem) == NOT_CONFORM_TEXT

            setattr(self.failedDisableSystem, f"_{attributeName}", value)
            assert getattr(self.failedDisableSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedDisableSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDisableSystem.set_target_from_instance(source) == True
        assert self.failedDisableSystem.targetId == 55
        assert self.failedDisableSystem.targetClassUuid == source.uuid
        assert self.failedDisableSystem.targetClassName == source.className
        assert self.failedDisableSystem.targetClassId == 12
        assert self.failedDisableSystem.targetClassCode == 0x120
        assert self.failedDisableSystem.targetSystemName == source.systemName
        assert self.failedDisableSystem.targetSystemMachine == source.systemMachine
        assert self.failedDisableSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedDisableSystem.set_target_from_instance(badSource) == False
        assert self.failedDisableSystem.targetId == 55

        source._systemName = 123
        assert self.failedDisableSystem.set_target_from_instance(source) == False

        self.failedDisableSystem.lock()
        assert self.failedDisableSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedDisableSystem.set_target_from_system(source) == True
        assert self.failedDisableSystem.targetId == 55
        assert self.failedDisableSystem.targetClassUuid == source.uuid
        assert self.failedDisableSystem.targetClassName == source.className
        assert self.failedDisableSystem.targetClassId == 12
        assert self.failedDisableSystem.targetClassCode == 0x120
        assert self.failedDisableSystem.targetSystemName == source.systemName
        assert self.failedDisableSystem.targetSystemMachine == source.systemMachine
        assert self.failedDisableSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedDisableSystem.set_target_from_system(badSource) == False
        assert self.failedDisableSystem.targetId == 55

        source._systemName = 123
        assert self.failedDisableSystem.set_target_from_system(source) == False

        self.failedDisableSystem.lock()
        assert self.failedDisableSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDisableSystem.update({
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
        assert self.failedDisableSystem.stateName == "isActive"
        assert self.failedDisableSystem.oldState == "old"
        assert self.failedDisableSystem.newState == "new"
        assert self.failedDisableSystem.targetSystemName == "new-computer"
        assert self.failedDisableSystem.targetSystemMachine == "arm64"
        assert self.failedDisableSystem.targetSystemComponentCount == 5
        assert self.failedDisableSystem.targetId == 43
        assert self.failedDisableSystem.targetClassUuid == "new-target-uuid"
        assert self.failedDisableSystem.targetClassName == "NewTarget"
        assert self.failedDisableSystem.targetClassId == 11
        assert self.failedDisableSystem.targetClassCode == 257
        assert self.failedDisableSystem.description == "updated"

        assert self.failedDisableSystem.update({"unknownKey": 1}) == False
        assert self.failedDisableSystem.update("not_a_dict") == False
        assert self.failedDisableSystem.update({"readOnly": True}) == True
        assert self.failedDisableSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDisableSystem.to_dict()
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
        assert data["checksum"] == self.failedDisableSystem.checksum
        assert "checksum" not in self.failedDisableSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDisableSystem(readOnly=False)
        assert target.from_dict(self.failedDisableSystem.to_dict()) == True
        assert target == self.failedDisableSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDisableSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDisableSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDisableSystem)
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
        assert self.failedDisableSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDisableSystem.uuid == "restored-uuid"
        assert self.failedDisableSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDisableSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDisableSystem.checksum
        assert self.failedDisableSystem.restore_identity({}) == False
        assert self.failedDisableSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDisableSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDisableSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDisableSystem.clone()
            assert clone.uuid != self.failedDisableSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDisableSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDisableSystem = self.build_failedDisableSystem(readOnly=True)
        assert lockedFailedDisableSystem.unlock() == True
        assert lockedFailedDisableSystem.instanceVersion == 2
        assert lockedFailedDisableSystem.unlock() == False
        assert lockedFailedDisableSystem.instanceVersion == 2
