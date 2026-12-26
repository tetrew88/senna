"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedInitializeSystem import *

class Test_failedInitializeSystem_u(unittest.TestCase):
    """
        testing class of the FailedInitializeSystem

            attribute:
                failedInitializeSystem: class to test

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

    def build_failedInitializeSystem(self, readOnly: bool = False):
        return FailedInitializeSystem(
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
            eventType="failedInitializeSystem",
            event="failed initialize system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeSystem",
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
            self.failedInitializeSystem = self.build_failedInitializeSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInitializeSystem, FailedInitializeSystem)
        assert isinstance(self.failedInitializeSystem, SystemLifeCycleError)
        assert isinstance(self.failedInitializeSystem, SystemError)
        assert isinstance(self.failedInitializeSystem, SystemEvent)
        assert isinstance(self.failedInitializeSystem, ClassLifeCycleError)
        assert isinstance(self.failedInitializeSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedInitializeSystem, ClassError)
        assert isinstance(self.failedInitializeSystem, ClassEvent)
        assert isinstance(self.failedInitializeSystem, Error)
        assert isinstance(self.failedInitializeSystem, Event)
        assert isinstance(self.failedInitializeSystem, MainClass)
        assert isinstance(self.failedInitializeSystem, Exception)

        assert self.failedInitializeSystem.id == 1
        assert self.failedInitializeSystem.targetSystemName == "office-computer"
        assert self.failedInitializeSystem.targetSystemMachine == "AMD64"
        assert self.failedInitializeSystem.targetSystemComponentCount == 4
        assert self.failedInitializeSystem.targetId == 42
        assert self.failedInitializeSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInitializeSystem.targetClassName == "TestTarget"
        assert self.failedInitializeSystem.targetClassId == 10
        assert self.failedInitializeSystem.targetClassCode == 256
        assert self.failedInitializeSystem.eventType == "failedInitializeSystem"
        assert self.failedInitializeSystem.event == "failed initialize system"
        assert self.failedInitializeSystem.classType == "FailedInitializeSystem"
        assert self.failedInitializeSystem.className == "FailedInitializeSystem"
        assert self.failedInitializeSystem.isConform == True

    def test_creation(self):
        defaultFailedInitializeSystem = FailedInitializeSystem()
        assert defaultFailedInitializeSystem.id == 0
        assert defaultFailedInitializeSystem.readOnly == True
        assert defaultFailedInitializeSystem.targetSystemName == ""
        assert defaultFailedInitializeSystem.targetSystemMachine == ""
        assert defaultFailedInitializeSystem.targetSystemComponentCount == 0
        assert defaultFailedInitializeSystem.targetId == 0
        assert defaultFailedInitializeSystem.targetClassUuid == ""
        assert defaultFailedInitializeSystem.targetClassName == ""
        assert defaultFailedInitializeSystem.targetClassId == 0
        assert defaultFailedInitializeSystem.targetClassCode == 0
        assert defaultFailedInitializeSystem.eventType == "systemLifeCycleError"
        assert defaultFailedInitializeSystem.event == "failed initialize system"
        assert defaultFailedInitializeSystem.eventCode == 500
        assert defaultFailedInitializeSystem.eventLevel == 2
        assert defaultFailedInitializeSystem.classType == "FailedInitializeSystem"
        assert defaultFailedInitializeSystem.className == "FailedInitializeSystem"
        assert defaultFailedInitializeSystem.isConform == True

        with self.assertRaises(FailedInitializeSystem):
            raise defaultFailedInitializeSystem
        with self.assertRaises(SystemLifeCycleError):
            raise defaultFailedInitializeSystem
        with self.assertRaises(SystemError):
            raise defaultFailedInitializeSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedInitializeSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedInitializeSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedInitializeSystem
        with self.assertRaises(ClassError):
            raise defaultFailedInitializeSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedInitializeSystem
        with self.assertRaises(Error):
            raise defaultFailedInitializeSystem
        with self.assertRaises(Event):
            raise defaultFailedInitializeSystem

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
                FailedInitializeSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInitializeSystem.to_dict()
        createdFailedInitializeSystem = FailedInitializeSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedInitializeSystem, FailedInitializeSystem)
        assert createdFailedInitializeSystem == self.failedInitializeSystem
        assert createdFailedInitializeSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInitializeSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInitializeSystem = FailedInitializeSystem.__init_from_json__(self.failedInitializeSystem.to_json())
        assert isinstance(createdFailedInitializeSystem, FailedInitializeSystem)
        assert createdFailedInitializeSystem == self.failedInitializeSystem

        with self.assertRaises(TypeError):
            FailedInitializeSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInitializeSystem = FailedInitializeSystem.__init_from_bytes__(self.failedInitializeSystem.to_bytes())
        assert isinstance(createdFailedInitializeSystem, FailedInitializeSystem)
        assert createdFailedInitializeSystem == self.failedInitializeSystem

        with self.assertRaises(TypeError):
            FailedInitializeSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInitializeSystem, attributeName, newValue)
            assert getattr(self.failedInitializeSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInitializeSystem, attributeName, badValue)
            assert getattr(self.failedInitializeSystem, attributeName) == newValue

            self.failedInitializeSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInitializeSystem, attributeName, newValue)
            self.failedInitializeSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInitializeSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedInitializeSystem, attributeName)
            setattr(self.failedInitializeSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedInitializeSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedInitializeSystem.check_attributes_conformity() == False
            assert self.failedInitializeSystem.isConform == False
            assert str(self.failedInitializeSystem) == NOT_CONFORM_TEXT

            setattr(self.failedInitializeSystem, f"_{attributeName}", value)
            assert getattr(self.failedInitializeSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedInitializeSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInitializeSystem.set_target_from_instance(source) == True
        assert self.failedInitializeSystem.targetId == 55
        assert self.failedInitializeSystem.targetClassUuid == source.uuid
        assert self.failedInitializeSystem.targetClassName == source.className
        assert self.failedInitializeSystem.targetClassId == 12
        assert self.failedInitializeSystem.targetClassCode == 0x120
        assert self.failedInitializeSystem.targetSystemName == source.systemName
        assert self.failedInitializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedInitializeSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedInitializeSystem.set_target_from_instance(badSource) == False
        assert self.failedInitializeSystem.targetId == 55

        source._systemName = 123
        assert self.failedInitializeSystem.set_target_from_instance(source) == False

        self.failedInitializeSystem.lock()
        assert self.failedInitializeSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedInitializeSystem.set_target_from_system(source) == True
        assert self.failedInitializeSystem.targetId == 55
        assert self.failedInitializeSystem.targetClassUuid == source.uuid
        assert self.failedInitializeSystem.targetClassName == source.className
        assert self.failedInitializeSystem.targetClassId == 12
        assert self.failedInitializeSystem.targetClassCode == 0x120
        assert self.failedInitializeSystem.targetSystemName == source.systemName
        assert self.failedInitializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedInitializeSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedInitializeSystem.set_target_from_system(badSource) == False
        assert self.failedInitializeSystem.targetId == 55

        source._systemName = 123
        assert self.failedInitializeSystem.set_target_from_system(source) == False

        self.failedInitializeSystem.lock()
        assert self.failedInitializeSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInitializeSystem.update({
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
        assert self.failedInitializeSystem.targetSystemName == "new-computer"
        assert self.failedInitializeSystem.targetSystemMachine == "arm64"
        assert self.failedInitializeSystem.targetSystemComponentCount == 5
        assert self.failedInitializeSystem.targetId == 43
        assert self.failedInitializeSystem.targetClassUuid == "new-target-uuid"
        assert self.failedInitializeSystem.targetClassName == "NewTarget"
        assert self.failedInitializeSystem.targetClassId == 11
        assert self.failedInitializeSystem.targetClassCode == 257
        assert self.failedInitializeSystem.description == "updated"

        assert self.failedInitializeSystem.update({"unknownKey": 1}) == False
        assert self.failedInitializeSystem.update("not_a_dict") == False
        assert self.failedInitializeSystem.update({"readOnly": True}) == True
        assert self.failedInitializeSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInitializeSystem.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedInitializeSystem.checksum
        assert "checksum" not in self.failedInitializeSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInitializeSystem(readOnly=False)
        assert target.from_dict(self.failedInitializeSystem.to_dict()) == True
        assert target == self.failedInitializeSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInitializeSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInitializeSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInitializeSystem)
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
        assert self.failedInitializeSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInitializeSystem.uuid == "restored-uuid"
        assert self.failedInitializeSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInitializeSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInitializeSystem.checksum
        assert self.failedInitializeSystem.restore_identity({}) == False
        assert self.failedInitializeSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInitializeSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInitializeSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInitializeSystem.clone()
            assert clone.uuid != self.failedInitializeSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInitializeSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInitializeSystem = self.build_failedInitializeSystem(readOnly=True)
        assert lockedFailedInitializeSystem.unlock() == True
        assert lockedFailedInitializeSystem.instanceVersion == 2
        assert lockedFailedInitializeSystem.unlock() == False
        assert lockedFailedInitializeSystem.instanceVersion == 2
