"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedCreateSystem import *

class Test_failedCreateSystem_u(unittest.TestCase):
    """
        testing class of the FailedCreateSystem

            attribute:
                failedCreateSystem: class to test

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

    def build_failedCreateSystem(self, readOnly: bool = False):
        return FailedCreateSystem(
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
            eventType="failedCreateSystem",
            event="failed create system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCreateSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCreateSystem",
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
            self.failedCreateSystem = self.build_failedCreateSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCreateSystem, FailedCreateSystem)
        assert isinstance(self.failedCreateSystem, SystemLifeCycleError)
        assert isinstance(self.failedCreateSystem, SystemError)
        assert isinstance(self.failedCreateSystem, SystemEvent)
        assert isinstance(self.failedCreateSystem, ClassLifeCycleError)
        assert isinstance(self.failedCreateSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedCreateSystem, ClassError)
        assert isinstance(self.failedCreateSystem, ClassEvent)
        assert isinstance(self.failedCreateSystem, Error)
        assert isinstance(self.failedCreateSystem, Event)
        assert isinstance(self.failedCreateSystem, MainClass)
        assert isinstance(self.failedCreateSystem, Exception)

        assert self.failedCreateSystem.id == 1
        assert self.failedCreateSystem.targetSystemName == "office-computer"
        assert self.failedCreateSystem.targetSystemMachine == "AMD64"
        assert self.failedCreateSystem.targetSystemComponentCount == 4
        assert self.failedCreateSystem.targetId == 42
        assert self.failedCreateSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCreateSystem.targetClassName == "TestTarget"
        assert self.failedCreateSystem.targetClassId == 10
        assert self.failedCreateSystem.targetClassCode == 256
        assert self.failedCreateSystem.eventType == "failedCreateSystem"
        assert self.failedCreateSystem.event == "failed create system"
        assert self.failedCreateSystem.classType == "FailedCreateSystem"
        assert self.failedCreateSystem.className == "FailedCreateSystem"
        assert self.failedCreateSystem.isConform == True

    def test_creation(self):
        defaultFailedCreateSystem = FailedCreateSystem()
        assert defaultFailedCreateSystem.id == 0
        assert defaultFailedCreateSystem.readOnly == True
        assert defaultFailedCreateSystem.targetSystemName == ""
        assert defaultFailedCreateSystem.targetSystemMachine == ""
        assert defaultFailedCreateSystem.targetSystemComponentCount == 0
        assert defaultFailedCreateSystem.targetId == 0
        assert defaultFailedCreateSystem.targetClassUuid == ""
        assert defaultFailedCreateSystem.targetClassName == ""
        assert defaultFailedCreateSystem.targetClassId == 0
        assert defaultFailedCreateSystem.targetClassCode == 0
        assert defaultFailedCreateSystem.eventType == "systemLifeCycleError"
        assert defaultFailedCreateSystem.event == "failed create system"
        assert defaultFailedCreateSystem.eventCode == 500
        assert defaultFailedCreateSystem.eventLevel == 2
        assert defaultFailedCreateSystem.classType == "FailedCreateSystem"
        assert defaultFailedCreateSystem.className == "FailedCreateSystem"
        assert defaultFailedCreateSystem.isConform == True

        with self.assertRaises(FailedCreateSystem):
            raise defaultFailedCreateSystem
        with self.assertRaises(SystemLifeCycleError):
            raise defaultFailedCreateSystem
        with self.assertRaises(SystemError):
            raise defaultFailedCreateSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedCreateSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCreateSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCreateSystem
        with self.assertRaises(ClassError):
            raise defaultFailedCreateSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedCreateSystem
        with self.assertRaises(Error):
            raise defaultFailedCreateSystem
        with self.assertRaises(Event):
            raise defaultFailedCreateSystem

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
                FailedCreateSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCreateSystem.to_dict()
        createdFailedCreateSystem = FailedCreateSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedCreateSystem, FailedCreateSystem)
        assert createdFailedCreateSystem == self.failedCreateSystem
        assert createdFailedCreateSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCreateSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCreateSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCreateSystem = FailedCreateSystem.__init_from_json__(self.failedCreateSystem.to_json())
        assert isinstance(createdFailedCreateSystem, FailedCreateSystem)
        assert createdFailedCreateSystem == self.failedCreateSystem

        with self.assertRaises(TypeError):
            FailedCreateSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCreateSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCreateSystem = FailedCreateSystem.__init_from_bytes__(self.failedCreateSystem.to_bytes())
        assert isinstance(createdFailedCreateSystem, FailedCreateSystem)
        assert createdFailedCreateSystem == self.failedCreateSystem

        with self.assertRaises(TypeError):
            FailedCreateSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCreateSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCreateSystem, attributeName, newValue)
            assert getattr(self.failedCreateSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCreateSystem, attributeName, badValue)
            assert getattr(self.failedCreateSystem, attributeName) == newValue

            self.failedCreateSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCreateSystem, attributeName, newValue)
            self.failedCreateSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCreateSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedCreateSystem, attributeName)
            setattr(self.failedCreateSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedCreateSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedCreateSystem.check_attributes_conformity() == False
            assert self.failedCreateSystem.isConform == False
            assert str(self.failedCreateSystem) == NOT_CONFORM_TEXT

            setattr(self.failedCreateSystem, f"_{attributeName}", value)
            assert getattr(self.failedCreateSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedCreateSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCreateSystem.set_target_from_instance(source) == True
        assert self.failedCreateSystem.targetId == 55
        assert self.failedCreateSystem.targetClassUuid == source.uuid
        assert self.failedCreateSystem.targetClassName == source.className
        assert self.failedCreateSystem.targetClassId == 12
        assert self.failedCreateSystem.targetClassCode == 0x120
        assert self.failedCreateSystem.targetSystemName == source.systemName
        assert self.failedCreateSystem.targetSystemMachine == source.systemMachine
        assert self.failedCreateSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCreateSystem.set_target_from_instance(badSource) == False
        assert self.failedCreateSystem.targetId == 55

        source._systemName = 123
        assert self.failedCreateSystem.set_target_from_instance(source) == False

        self.failedCreateSystem.lock()
        assert self.failedCreateSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedCreateSystem.set_target_from_system(source) == True
        assert self.failedCreateSystem.targetId == 55
        assert self.failedCreateSystem.targetClassUuid == source.uuid
        assert self.failedCreateSystem.targetClassName == source.className
        assert self.failedCreateSystem.targetClassId == 12
        assert self.failedCreateSystem.targetClassCode == 0x120
        assert self.failedCreateSystem.targetSystemName == source.systemName
        assert self.failedCreateSystem.targetSystemMachine == source.systemMachine
        assert self.failedCreateSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCreateSystem.set_target_from_system(badSource) == False
        assert self.failedCreateSystem.targetId == 55

        source._systemName = 123
        assert self.failedCreateSystem.set_target_from_system(source) == False

        self.failedCreateSystem.lock()
        assert self.failedCreateSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCreateSystem.update({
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
        assert self.failedCreateSystem.targetSystemName == "new-computer"
        assert self.failedCreateSystem.targetSystemMachine == "arm64"
        assert self.failedCreateSystem.targetSystemComponentCount == 5
        assert self.failedCreateSystem.targetId == 43
        assert self.failedCreateSystem.targetClassUuid == "new-target-uuid"
        assert self.failedCreateSystem.targetClassName == "NewTarget"
        assert self.failedCreateSystem.targetClassId == 11
        assert self.failedCreateSystem.targetClassCode == 257
        assert self.failedCreateSystem.description == "updated"

        assert self.failedCreateSystem.update({"unknownKey": 1}) == False
        assert self.failedCreateSystem.update("not_a_dict") == False
        assert self.failedCreateSystem.update({"readOnly": True}) == True
        assert self.failedCreateSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCreateSystem.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedCreateSystem.checksum
        assert "checksum" not in self.failedCreateSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCreateSystem(readOnly=False)
        assert target.from_dict(self.failedCreateSystem.to_dict()) == True
        assert target == self.failedCreateSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCreateSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCreateSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCreateSystem)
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
        assert self.failedCreateSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCreateSystem.uuid == "restored-uuid"
        assert self.failedCreateSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCreateSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCreateSystem.checksum
        assert self.failedCreateSystem.restore_identity({}) == False
        assert self.failedCreateSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCreateSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCreateSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCreateSystem.clone()
            assert clone.uuid != self.failedCreateSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCreateSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCreateSystem = self.build_failedCreateSystem(readOnly=True)
        assert lockedFailedCreateSystem.unlock() == True
        assert lockedFailedCreateSystem.instanceVersion == 2
        assert lockedFailedCreateSystem.unlock() == False
        assert lockedFailedCreateSystem.instanceVersion == 2
