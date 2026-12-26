"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystem import *

class Test_failedUpdateSystem_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystem

            attribute:
                failedUpdateSystem: class to test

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

    def build_failedUpdateSystem(self, readOnly: bool = False):
        return FailedUpdateSystem(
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
            eventType="failedUpdateSystem",
            event="failed update system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystem",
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
            self.failedUpdateSystem = self.build_failedUpdateSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystem, FailedUpdateSystem)
        assert isinstance(self.failedUpdateSystem, SystemLifeCycleError)
        assert isinstance(self.failedUpdateSystem, SystemError)
        assert isinstance(self.failedUpdateSystem, SystemEvent)
        assert isinstance(self.failedUpdateSystem, ClassLifeCycleError)
        assert isinstance(self.failedUpdateSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateSystem, ClassError)
        assert isinstance(self.failedUpdateSystem, ClassEvent)
        assert isinstance(self.failedUpdateSystem, Error)
        assert isinstance(self.failedUpdateSystem, Event)
        assert isinstance(self.failedUpdateSystem, MainClass)
        assert isinstance(self.failedUpdateSystem, Exception)

        assert self.failedUpdateSystem.id == 1
        assert self.failedUpdateSystem.targetSystemName == "office-computer"
        assert self.failedUpdateSystem.targetSystemMachine == "AMD64"
        assert self.failedUpdateSystem.targetSystemComponentCount == 4
        assert self.failedUpdateSystem.targetId == 42
        assert self.failedUpdateSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystem.targetClassName == "TestTarget"
        assert self.failedUpdateSystem.targetClassId == 10
        assert self.failedUpdateSystem.targetClassCode == 256
        assert self.failedUpdateSystem.eventType == "failedUpdateSystem"
        assert self.failedUpdateSystem.event == "failed update system"
        assert self.failedUpdateSystem.classType == "FailedUpdateSystem"
        assert self.failedUpdateSystem.className == "FailedUpdateSystem"
        assert self.failedUpdateSystem.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystem = FailedUpdateSystem()
        assert defaultFailedUpdateSystem.id == 0
        assert defaultFailedUpdateSystem.readOnly == True
        assert defaultFailedUpdateSystem.targetSystemName == ""
        assert defaultFailedUpdateSystem.targetSystemMachine == ""
        assert defaultFailedUpdateSystem.targetSystemComponentCount == 0
        assert defaultFailedUpdateSystem.targetId == 0
        assert defaultFailedUpdateSystem.targetClassUuid == ""
        assert defaultFailedUpdateSystem.targetClassName == ""
        assert defaultFailedUpdateSystem.targetClassId == 0
        assert defaultFailedUpdateSystem.targetClassCode == 0
        assert defaultFailedUpdateSystem.eventType == "systemLifeCycleError"
        assert defaultFailedUpdateSystem.event == "failed update system"
        assert defaultFailedUpdateSystem.eventCode == 500
        assert defaultFailedUpdateSystem.eventLevel == 2
        assert defaultFailedUpdateSystem.classType == "FailedUpdateSystem"
        assert defaultFailedUpdateSystem.className == "FailedUpdateSystem"
        assert defaultFailedUpdateSystem.isConform == True

        with self.assertRaises(FailedUpdateSystem):
            raise defaultFailedUpdateSystem
        with self.assertRaises(SystemLifeCycleError):
            raise defaultFailedUpdateSystem
        with self.assertRaises(SystemError):
            raise defaultFailedUpdateSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedUpdateSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateSystem
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystem
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystem
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystem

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
                FailedUpdateSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystem.to_dict()
        createdFailedUpdateSystem = FailedUpdateSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystem, FailedUpdateSystem)
        assert createdFailedUpdateSystem == self.failedUpdateSystem
        assert createdFailedUpdateSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystem = FailedUpdateSystem.__init_from_json__(self.failedUpdateSystem.to_json())
        assert isinstance(createdFailedUpdateSystem, FailedUpdateSystem)
        assert createdFailedUpdateSystem == self.failedUpdateSystem

        with self.assertRaises(TypeError):
            FailedUpdateSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystem = FailedUpdateSystem.__init_from_bytes__(self.failedUpdateSystem.to_bytes())
        assert isinstance(createdFailedUpdateSystem, FailedUpdateSystem)
        assert createdFailedUpdateSystem == self.failedUpdateSystem

        with self.assertRaises(TypeError):
            FailedUpdateSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystem, attributeName, newValue)
            assert getattr(self.failedUpdateSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystem, attributeName, badValue)
            assert getattr(self.failedUpdateSystem, attributeName) == newValue

            self.failedUpdateSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystem, attributeName, newValue)
            self.failedUpdateSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystem, attributeName)
            setattr(self.failedUpdateSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystem.check_attributes_conformity() == False
            assert self.failedUpdateSystem.isConform == False
            assert str(self.failedUpdateSystem) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystem, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystem.set_target_from_instance(source) == True
        assert self.failedUpdateSystem.targetId == 55
        assert self.failedUpdateSystem.targetClassUuid == source.uuid
        assert self.failedUpdateSystem.targetClassName == source.className
        assert self.failedUpdateSystem.targetClassId == 12
        assert self.failedUpdateSystem.targetClassCode == 0x120
        assert self.failedUpdateSystem.targetSystemName == source.systemName
        assert self.failedUpdateSystem.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystem.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystem.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystem.set_target_from_instance(source) == False

        self.failedUpdateSystem.lock()
        assert self.failedUpdateSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUpdateSystem.set_target_from_system(source) == True
        assert self.failedUpdateSystem.targetId == 55
        assert self.failedUpdateSystem.targetClassUuid == source.uuid
        assert self.failedUpdateSystem.targetClassName == source.className
        assert self.failedUpdateSystem.targetClassId == 12
        assert self.failedUpdateSystem.targetClassCode == 0x120
        assert self.failedUpdateSystem.targetSystemName == source.systemName
        assert self.failedUpdateSystem.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystem.set_target_from_system(badSource) == False
        assert self.failedUpdateSystem.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystem.set_target_from_system(source) == False

        self.failedUpdateSystem.lock()
        assert self.failedUpdateSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystem.update({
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
        assert self.failedUpdateSystem.targetSystemName == "new-computer"
        assert self.failedUpdateSystem.targetSystemMachine == "arm64"
        assert self.failedUpdateSystem.targetSystemComponentCount == 5
        assert self.failedUpdateSystem.targetId == 43
        assert self.failedUpdateSystem.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystem.targetClassName == "NewTarget"
        assert self.failedUpdateSystem.targetClassId == 11
        assert self.failedUpdateSystem.targetClassCode == 257
        assert self.failedUpdateSystem.description == "updated"

        assert self.failedUpdateSystem.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystem.update("not_a_dict") == False
        assert self.failedUpdateSystem.update({"readOnly": True}) == True
        assert self.failedUpdateSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystem.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateSystem.checksum
        assert "checksum" not in self.failedUpdateSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystem(readOnly=False)
        assert target.from_dict(self.failedUpdateSystem.to_dict()) == True
        assert target == self.failedUpdateSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystem)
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
        assert self.failedUpdateSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystem.uuid == "restored-uuid"
        assert self.failedUpdateSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystem.checksum
        assert self.failedUpdateSystem.restore_identity({}) == False
        assert self.failedUpdateSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystem.clone()
            assert clone.uuid != self.failedUpdateSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystem = self.build_failedUpdateSystem(readOnly=True)
        assert lockedFailedUpdateSystem.unlock() == True
        assert lockedFailedUpdateSystem.instanceVersion == 2
        assert lockedFailedUpdateSystem.unlock() == False
        assert lockedFailedUpdateSystem.instanceVersion == 2
