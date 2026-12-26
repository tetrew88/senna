"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedDeserializeSystem import *

class Test_failedDeserializeSystem_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeSystem

            attribute:
                failedDeserializeSystem: class to test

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

    def build_failedDeserializeSystem(self, readOnly: bool = False):
        return FailedDeserializeSystem(
            id=1,
            serializationFormat="json",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedDeserializeSystem",
            event="failed deserialize system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeSystem",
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
            self.failedDeserializeSystem = self.build_failedDeserializeSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeSystem, FailedDeserializeSystem)
        assert isinstance(self.failedDeserializeSystem, SystemSerializationError)
        assert isinstance(self.failedDeserializeSystem, SystemError)
        assert isinstance(self.failedDeserializeSystem, SystemEvent)
        assert isinstance(self.failedDeserializeSystem, ClassSerializationError)
        assert isinstance(self.failedDeserializeSystem, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeSystem, ClassError)
        assert isinstance(self.failedDeserializeSystem, ClassEvent)
        assert isinstance(self.failedDeserializeSystem, Error)
        assert isinstance(self.failedDeserializeSystem, Event)
        assert isinstance(self.failedDeserializeSystem, MainClass)
        assert isinstance(self.failedDeserializeSystem, Exception)

        assert self.failedDeserializeSystem.id == 1
        assert self.failedDeserializeSystem.serializationFormat == "json"
        assert self.failedDeserializeSystem.targetSystemName == "office-computer"
        assert self.failedDeserializeSystem.targetSystemMachine == "AMD64"
        assert self.failedDeserializeSystem.targetSystemComponentCount == 4
        assert self.failedDeserializeSystem.targetId == 42
        assert self.failedDeserializeSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDeserializeSystem.targetClassName == "TestTarget"
        assert self.failedDeserializeSystem.targetClassId == 10
        assert self.failedDeserializeSystem.targetClassCode == 256
        assert self.failedDeserializeSystem.eventType == "failedDeserializeSystem"
        assert self.failedDeserializeSystem.event == "failed deserialize system"
        assert self.failedDeserializeSystem.classType == "FailedDeserializeSystem"
        assert self.failedDeserializeSystem.className == "FailedDeserializeSystem"
        assert self.failedDeserializeSystem.isConform == True

    def test_creation(self):
        defaultFailedDeserializeSystem = FailedDeserializeSystem()
        assert defaultFailedDeserializeSystem.id == 0
        assert defaultFailedDeserializeSystem.readOnly == True
        assert defaultFailedDeserializeSystem.serializationFormat == "json"
        assert defaultFailedDeserializeSystem.targetSystemName == ""
        assert defaultFailedDeserializeSystem.targetSystemMachine == ""
        assert defaultFailedDeserializeSystem.targetSystemComponentCount == 0
        assert defaultFailedDeserializeSystem.targetId == 0
        assert defaultFailedDeserializeSystem.targetClassUuid == ""
        assert defaultFailedDeserializeSystem.targetClassName == ""
        assert defaultFailedDeserializeSystem.targetClassId == 0
        assert defaultFailedDeserializeSystem.targetClassCode == 0
        assert defaultFailedDeserializeSystem.eventType == "systemSerializationError"
        assert defaultFailedDeserializeSystem.event == "failed deserialize system"
        assert defaultFailedDeserializeSystem.eventCode == 422
        assert defaultFailedDeserializeSystem.eventLevel == 2
        assert defaultFailedDeserializeSystem.classType == "FailedDeserializeSystem"
        assert defaultFailedDeserializeSystem.className == "FailedDeserializeSystem"
        assert defaultFailedDeserializeSystem.isConform == True

        with self.assertRaises(FailedDeserializeSystem):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(SystemSerializationError):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(SystemError):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(ClassError):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(Error):
            raise defaultFailedDeserializeSystem
        with self.assertRaises(Event):
            raise defaultFailedDeserializeSystem

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                FailedDeserializeSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeSystem.to_dict()
        createdFailedDeserializeSystem = FailedDeserializeSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedDeserializeSystem, FailedDeserializeSystem)
        assert createdFailedDeserializeSystem == self.failedDeserializeSystem
        assert createdFailedDeserializeSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDeserializeSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDeserializeSystem = FailedDeserializeSystem.__init_from_json__(self.failedDeserializeSystem.to_json())
        assert isinstance(createdFailedDeserializeSystem, FailedDeserializeSystem)
        assert createdFailedDeserializeSystem == self.failedDeserializeSystem

        with self.assertRaises(TypeError):
            FailedDeserializeSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDeserializeSystem = FailedDeserializeSystem.__init_from_bytes__(self.failedDeserializeSystem.to_bytes())
        assert isinstance(createdFailedDeserializeSystem, FailedDeserializeSystem)
        assert createdFailedDeserializeSystem == self.failedDeserializeSystem

        with self.assertRaises(TypeError):
            FailedDeserializeSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedDeserializeSystem, attributeName, newValue)
            assert getattr(self.failedDeserializeSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeSystem, attributeName, badValue)
            assert getattr(self.failedDeserializeSystem, attributeName) == newValue

            self.failedDeserializeSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDeserializeSystem, attributeName, newValue)
            self.failedDeserializeSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDeserializeSystem.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedDeserializeSystem, attributeName)
            setattr(self.failedDeserializeSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedDeserializeSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedDeserializeSystem.check_attributes_conformity() == False
            assert self.failedDeserializeSystem.isConform == False
            assert str(self.failedDeserializeSystem) == NOT_CONFORM_TEXT

            setattr(self.failedDeserializeSystem, f"_{attributeName}", value)
            assert getattr(self.failedDeserializeSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedDeserializeSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDeserializeSystem.set_target_from_instance(source) == True
        assert self.failedDeserializeSystem.targetId == 55
        assert self.failedDeserializeSystem.targetClassUuid == source.uuid
        assert self.failedDeserializeSystem.targetClassName == source.className
        assert self.failedDeserializeSystem.targetClassId == 12
        assert self.failedDeserializeSystem.targetClassCode == 0x120
        assert self.failedDeserializeSystem.targetSystemName == source.systemName
        assert self.failedDeserializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedDeserializeSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedDeserializeSystem.set_target_from_instance(badSource) == False
        assert self.failedDeserializeSystem.targetId == 55

        source._systemName = 123
        assert self.failedDeserializeSystem.set_target_from_instance(source) == False

        self.failedDeserializeSystem.lock()
        assert self.failedDeserializeSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedDeserializeSystem.set_target_from_system(source) == True
        assert self.failedDeserializeSystem.targetId == 55
        assert self.failedDeserializeSystem.targetClassUuid == source.uuid
        assert self.failedDeserializeSystem.targetClassName == source.className
        assert self.failedDeserializeSystem.targetClassId == 12
        assert self.failedDeserializeSystem.targetClassCode == 0x120
        assert self.failedDeserializeSystem.targetSystemName == source.systemName
        assert self.failedDeserializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedDeserializeSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedDeserializeSystem.set_target_from_system(badSource) == False
        assert self.failedDeserializeSystem.targetId == 55

        source._systemName = 123
        assert self.failedDeserializeSystem.set_target_from_system(source) == False

        self.failedDeserializeSystem.lock()
        assert self.failedDeserializeSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDeserializeSystem.update({
            "serializationFormat": "bytes",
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
        assert self.failedDeserializeSystem.serializationFormat == "bytes"
        assert self.failedDeserializeSystem.targetSystemName == "new-computer"
        assert self.failedDeserializeSystem.targetSystemMachine == "arm64"
        assert self.failedDeserializeSystem.targetSystemComponentCount == 5
        assert self.failedDeserializeSystem.targetId == 43
        assert self.failedDeserializeSystem.targetClassUuid == "new-target-uuid"
        assert self.failedDeserializeSystem.targetClassName == "NewTarget"
        assert self.failedDeserializeSystem.targetClassId == 11
        assert self.failedDeserializeSystem.targetClassCode == 257
        assert self.failedDeserializeSystem.description == "updated"

        assert self.failedDeserializeSystem.update({"unknownKey": 1}) == False
        assert self.failedDeserializeSystem.update("not_a_dict") == False
        assert self.failedDeserializeSystem.update({"readOnly": True}) == True
        assert self.failedDeserializeSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDeserializeSystem.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedDeserializeSystem.checksum
        assert "checksum" not in self.failedDeserializeSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDeserializeSystem(readOnly=False)
        assert target.from_dict(self.failedDeserializeSystem.to_dict()) == True
        assert target == self.failedDeserializeSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDeserializeSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDeserializeSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDeserializeSystem)
        assert "serializationFormat: json" in text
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
        assert self.failedDeserializeSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDeserializeSystem.uuid == "restored-uuid"
        assert self.failedDeserializeSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDeserializeSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDeserializeSystem.checksum
        assert self.failedDeserializeSystem.restore_identity({}) == False
        assert self.failedDeserializeSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDeserializeSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDeserializeSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDeserializeSystem.clone()
            assert clone.uuid != self.failedDeserializeSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDeserializeSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDeserializeSystem = self.build_failedDeserializeSystem(readOnly=True)
        assert lockedFailedDeserializeSystem.unlock() == True
        assert lockedFailedDeserializeSystem.instanceVersion == 2
        assert lockedFailedDeserializeSystem.unlock() == False
        assert lockedFailedDeserializeSystem.instanceVersion == 2
