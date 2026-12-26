"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedRefreshSystem import *

class Test_failedRefreshSystem_u(unittest.TestCase):
    """
        testing class of the FailedRefreshSystem

            attribute:
                failedRefreshSystem: class to test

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

    def build_failedRefreshSystem(self, readOnly: bool = False):
        return FailedRefreshSystem(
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
            eventType="failedRefreshSystem",
            event="failed refresh system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshSystem",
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
            self.failedRefreshSystem = self.build_failedRefreshSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRefreshSystem, FailedRefreshSystem)
        assert isinstance(self.failedRefreshSystem, SystemLifeCycleError)
        assert isinstance(self.failedRefreshSystem, SystemError)
        assert isinstance(self.failedRefreshSystem, SystemEvent)
        assert isinstance(self.failedRefreshSystem, ClassLifeCycleError)
        assert isinstance(self.failedRefreshSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedRefreshSystem, ClassError)
        assert isinstance(self.failedRefreshSystem, ClassEvent)
        assert isinstance(self.failedRefreshSystem, Error)
        assert isinstance(self.failedRefreshSystem, Event)
        assert isinstance(self.failedRefreshSystem, MainClass)
        assert isinstance(self.failedRefreshSystem, Exception)

        assert self.failedRefreshSystem.id == 1
        assert self.failedRefreshSystem.targetSystemName == "office-computer"
        assert self.failedRefreshSystem.targetSystemMachine == "AMD64"
        assert self.failedRefreshSystem.targetSystemComponentCount == 4
        assert self.failedRefreshSystem.targetId == 42
        assert self.failedRefreshSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRefreshSystem.targetClassName == "TestTarget"
        assert self.failedRefreshSystem.targetClassId == 10
        assert self.failedRefreshSystem.targetClassCode == 256
        assert self.failedRefreshSystem.eventType == "failedRefreshSystem"
        assert self.failedRefreshSystem.event == "failed refresh system"
        assert self.failedRefreshSystem.classType == "FailedRefreshSystem"
        assert self.failedRefreshSystem.className == "FailedRefreshSystem"
        assert self.failedRefreshSystem.isConform == True

    def test_creation(self):
        defaultFailedRefreshSystem = FailedRefreshSystem()
        assert defaultFailedRefreshSystem.id == 0
        assert defaultFailedRefreshSystem.readOnly == True
        assert defaultFailedRefreshSystem.targetSystemName == ""
        assert defaultFailedRefreshSystem.targetSystemMachine == ""
        assert defaultFailedRefreshSystem.targetSystemComponentCount == 0
        assert defaultFailedRefreshSystem.targetId == 0
        assert defaultFailedRefreshSystem.targetClassUuid == ""
        assert defaultFailedRefreshSystem.targetClassName == ""
        assert defaultFailedRefreshSystem.targetClassId == 0
        assert defaultFailedRefreshSystem.targetClassCode == 0
        assert defaultFailedRefreshSystem.eventType == "systemLifeCycleError"
        assert defaultFailedRefreshSystem.event == "failed refresh system"
        assert defaultFailedRefreshSystem.eventCode == 500
        assert defaultFailedRefreshSystem.eventLevel == 2
        assert defaultFailedRefreshSystem.classType == "FailedRefreshSystem"
        assert defaultFailedRefreshSystem.className == "FailedRefreshSystem"
        assert defaultFailedRefreshSystem.isConform == True

        with self.assertRaises(FailedRefreshSystem):
            raise defaultFailedRefreshSystem
        with self.assertRaises(SystemLifeCycleError):
            raise defaultFailedRefreshSystem
        with self.assertRaises(SystemError):
            raise defaultFailedRefreshSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedRefreshSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedRefreshSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedRefreshSystem
        with self.assertRaises(ClassError):
            raise defaultFailedRefreshSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedRefreshSystem
        with self.assertRaises(Error):
            raise defaultFailedRefreshSystem
        with self.assertRaises(Event):
            raise defaultFailedRefreshSystem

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
                FailedRefreshSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRefreshSystem.to_dict()
        createdFailedRefreshSystem = FailedRefreshSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedRefreshSystem, FailedRefreshSystem)
        assert createdFailedRefreshSystem == self.failedRefreshSystem
        assert createdFailedRefreshSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRefreshSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRefreshSystem = FailedRefreshSystem.__init_from_json__(self.failedRefreshSystem.to_json())
        assert isinstance(createdFailedRefreshSystem, FailedRefreshSystem)
        assert createdFailedRefreshSystem == self.failedRefreshSystem

        with self.assertRaises(TypeError):
            FailedRefreshSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRefreshSystem = FailedRefreshSystem.__init_from_bytes__(self.failedRefreshSystem.to_bytes())
        assert isinstance(createdFailedRefreshSystem, FailedRefreshSystem)
        assert createdFailedRefreshSystem == self.failedRefreshSystem

        with self.assertRaises(TypeError):
            FailedRefreshSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRefreshSystem, attributeName, newValue)
            assert getattr(self.failedRefreshSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRefreshSystem, attributeName, badValue)
            assert getattr(self.failedRefreshSystem, attributeName) == newValue

            self.failedRefreshSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRefreshSystem, attributeName, newValue)
            self.failedRefreshSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRefreshSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedRefreshSystem, attributeName)
            setattr(self.failedRefreshSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedRefreshSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedRefreshSystem.check_attributes_conformity() == False
            assert self.failedRefreshSystem.isConform == False
            assert str(self.failedRefreshSystem) == NOT_CONFORM_TEXT

            setattr(self.failedRefreshSystem, f"_{attributeName}", value)
            assert getattr(self.failedRefreshSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedRefreshSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRefreshSystem.set_target_from_instance(source) == True
        assert self.failedRefreshSystem.targetId == 55
        assert self.failedRefreshSystem.targetClassUuid == source.uuid
        assert self.failedRefreshSystem.targetClassName == source.className
        assert self.failedRefreshSystem.targetClassId == 12
        assert self.failedRefreshSystem.targetClassCode == 0x120
        assert self.failedRefreshSystem.targetSystemName == source.systemName
        assert self.failedRefreshSystem.targetSystemMachine == source.systemMachine
        assert self.failedRefreshSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedRefreshSystem.set_target_from_instance(badSource) == False
        assert self.failedRefreshSystem.targetId == 55

        source._systemName = 123
        assert self.failedRefreshSystem.set_target_from_instance(source) == False

        self.failedRefreshSystem.lock()
        assert self.failedRefreshSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedRefreshSystem.set_target_from_system(source) == True
        assert self.failedRefreshSystem.targetId == 55
        assert self.failedRefreshSystem.targetClassUuid == source.uuid
        assert self.failedRefreshSystem.targetClassName == source.className
        assert self.failedRefreshSystem.targetClassId == 12
        assert self.failedRefreshSystem.targetClassCode == 0x120
        assert self.failedRefreshSystem.targetSystemName == source.systemName
        assert self.failedRefreshSystem.targetSystemMachine == source.systemMachine
        assert self.failedRefreshSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedRefreshSystem.set_target_from_system(badSource) == False
        assert self.failedRefreshSystem.targetId == 55

        source._systemName = 123
        assert self.failedRefreshSystem.set_target_from_system(source) == False

        self.failedRefreshSystem.lock()
        assert self.failedRefreshSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRefreshSystem.update({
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
        assert self.failedRefreshSystem.targetSystemName == "new-computer"
        assert self.failedRefreshSystem.targetSystemMachine == "arm64"
        assert self.failedRefreshSystem.targetSystemComponentCount == 5
        assert self.failedRefreshSystem.targetId == 43
        assert self.failedRefreshSystem.targetClassUuid == "new-target-uuid"
        assert self.failedRefreshSystem.targetClassName == "NewTarget"
        assert self.failedRefreshSystem.targetClassId == 11
        assert self.failedRefreshSystem.targetClassCode == 257
        assert self.failedRefreshSystem.description == "updated"

        assert self.failedRefreshSystem.update({"unknownKey": 1}) == False
        assert self.failedRefreshSystem.update("not_a_dict") == False
        assert self.failedRefreshSystem.update({"readOnly": True}) == True
        assert self.failedRefreshSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRefreshSystem.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedRefreshSystem.checksum
        assert "checksum" not in self.failedRefreshSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRefreshSystem(readOnly=False)
        assert target.from_dict(self.failedRefreshSystem.to_dict()) == True
        assert target == self.failedRefreshSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRefreshSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRefreshSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRefreshSystem)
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
        assert self.failedRefreshSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRefreshSystem.uuid == "restored-uuid"
        assert self.failedRefreshSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRefreshSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRefreshSystem.checksum
        assert self.failedRefreshSystem.restore_identity({}) == False
        assert self.failedRefreshSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRefreshSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRefreshSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRefreshSystem.clone()
            assert clone.uuid != self.failedRefreshSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRefreshSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRefreshSystem = self.build_failedRefreshSystem(readOnly=True)
        assert lockedFailedRefreshSystem.unlock() == True
        assert lockedFailedRefreshSystem.instanceVersion == 2
        assert lockedFailedRefreshSystem.unlock() == False
        assert lockedFailedRefreshSystem.instanceVersion == 2
