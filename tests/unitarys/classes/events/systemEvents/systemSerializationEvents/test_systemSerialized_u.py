"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerialized import *

class Test_systemSerialized_u(unittest.TestCase):
    """
        testing class of the SystemSerialized

            attribute:
                systemSerialized: class to test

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

    def build_systemSerialized(self, readOnly: bool = False):
        return SystemSerialized(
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
            eventType="systemSerialized",
            event="system serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSerialized",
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
            self.systemSerialized = self.build_systemSerialized()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemSerialized, SystemSerialized)
        assert isinstance(self.systemSerialized, SystemSerializationEvent)
        assert isinstance(self.systemSerialized, SystemEvent)
        assert isinstance(self.systemSerialized, ClassSerializationEvent)
        assert isinstance(self.systemSerialized, ClassEvent)
        assert isinstance(self.systemSerialized, Event)
        assert isinstance(self.systemSerialized, MainClass)
        assert isinstance(self.systemSerialized, Exception)

        assert self.systemSerialized.id == 1
        assert self.systemSerialized.serializationFormat == "json"
        assert self.systemSerialized.targetSystemName == "office-computer"
        assert self.systemSerialized.targetSystemMachine == "AMD64"
        assert self.systemSerialized.targetSystemComponentCount == 4
        assert self.systemSerialized.targetId == 42
        assert self.systemSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.systemSerialized.targetClassName == "TestTarget"
        assert self.systemSerialized.targetClassId == 10
        assert self.systemSerialized.targetClassCode == 256
        assert self.systemSerialized.eventType == "systemSerialized"
        assert self.systemSerialized.event == "system serialized"
        assert self.systemSerialized.classType == "SystemSerialized"
        assert self.systemSerialized.className == "SystemSerialized"
        assert self.systemSerialized.isConform == True

    def test_creation(self):
        defaultSystemSerialized = SystemSerialized()
        assert defaultSystemSerialized.id == 0
        assert defaultSystemSerialized.readOnly == True
        assert defaultSystemSerialized.serializationFormat == "json"
        assert defaultSystemSerialized.targetSystemName == ""
        assert defaultSystemSerialized.targetSystemMachine == ""
        assert defaultSystemSerialized.targetSystemComponentCount == 0
        assert defaultSystemSerialized.targetId == 0
        assert defaultSystemSerialized.targetClassUuid == ""
        assert defaultSystemSerialized.targetClassName == ""
        assert defaultSystemSerialized.targetClassId == 0
        assert defaultSystemSerialized.targetClassCode == 0
        assert defaultSystemSerialized.eventType == "systemSerializationEvent"
        assert defaultSystemSerialized.event == "system serialized"
        assert defaultSystemSerialized.eventCode == 0
        assert defaultSystemSerialized.eventLevel == 0
        assert defaultSystemSerialized.classType == "SystemSerialized"
        assert defaultSystemSerialized.className == "SystemSerialized"
        assert defaultSystemSerialized.isConform == True

        with self.assertRaises(SystemSerialized):
            raise defaultSystemSerialized
        with self.assertRaises(SystemSerializationEvent):
            raise defaultSystemSerialized
        with self.assertRaises(SystemEvent):
            raise defaultSystemSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemSerialized
        with self.assertRaises(ClassEvent):
            raise defaultSystemSerialized
        with self.assertRaises(Event):
            raise defaultSystemSerialized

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
                SystemSerialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemSerialized.to_dict()
        createdSystemSerialized = SystemSerialized.__init_from_dict__(validDict)
        assert isinstance(createdSystemSerialized, SystemSerialized)
        assert createdSystemSerialized == self.systemSerialized
        assert createdSystemSerialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemSerialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemSerialized = SystemSerialized.__init_from_json__(self.systemSerialized.to_json())
        assert isinstance(createdSystemSerialized, SystemSerialized)
        assert createdSystemSerialized == self.systemSerialized

        with self.assertRaises(TypeError):
            SystemSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemSerialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemSerialized = SystemSerialized.__init_from_bytes__(self.systemSerialized.to_bytes())
        assert isinstance(createdSystemSerialized, SystemSerialized)
        assert createdSystemSerialized == self.systemSerialized

        with self.assertRaises(TypeError):
            SystemSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemSerialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemSerialized, attributeName, newValue)
            assert getattr(self.systemSerialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemSerialized, attributeName, badValue)
            assert getattr(self.systemSerialized, attributeName) == newValue

            self.systemSerialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemSerialized, attributeName, newValue)
            self.systemSerialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemSerialized.check_attributes_conformity() == True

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
            value = getattr(self.systemSerialized, attributeName)
            setattr(self.systemSerialized, f"_{attributeName}", badValue)
            assert getattr(self.systemSerialized, f"check_{attributeName}_conformity")() == False
            assert self.systemSerialized.check_attributes_conformity() == False
            assert self.systemSerialized.isConform == False
            assert str(self.systemSerialized) == NOT_CONFORM_TEXT

            setattr(self.systemSerialized, f"_{attributeName}", value)
            assert getattr(self.systemSerialized, f"check_{attributeName}_conformity")() == True
            assert self.systemSerialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemSerialized.set_target_from_instance(source) == True
        assert self.systemSerialized.targetId == 55
        assert self.systemSerialized.targetClassUuid == source.uuid
        assert self.systemSerialized.targetClassName == source.className
        assert self.systemSerialized.targetClassId == 12
        assert self.systemSerialized.targetClassCode == 0x120
        assert self.systemSerialized.targetSystemName == source.systemName
        assert self.systemSerialized.targetSystemMachine == source.systemMachine
        assert self.systemSerialized.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSerialized.set_target_from_instance(badSource) == False
        assert self.systemSerialized.targetId == 55

        source._systemName = 123
        assert self.systemSerialized.set_target_from_instance(source) == False

        self.systemSerialized.lock()
        assert self.systemSerialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemSerialized.set_target_from_system(source) == True
        assert self.systemSerialized.targetId == 55
        assert self.systemSerialized.targetClassUuid == source.uuid
        assert self.systemSerialized.targetClassName == source.className
        assert self.systemSerialized.targetClassId == 12
        assert self.systemSerialized.targetClassCode == 0x120
        assert self.systemSerialized.targetSystemName == source.systemName
        assert self.systemSerialized.targetSystemMachine == source.systemMachine
        assert self.systemSerialized.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSerialized.set_target_from_system(badSource) == False
        assert self.systemSerialized.targetId == 55

        source._systemName = 123
        assert self.systemSerialized.set_target_from_system(source) == False

        self.systemSerialized.lock()
        assert self.systemSerialized.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemSerialized.update({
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
        assert self.systemSerialized.serializationFormat == "bytes"
        assert self.systemSerialized.targetSystemName == "new-computer"
        assert self.systemSerialized.targetSystemMachine == "arm64"
        assert self.systemSerialized.targetSystemComponentCount == 5
        assert self.systemSerialized.targetId == 43
        assert self.systemSerialized.targetClassUuid == "new-target-uuid"
        assert self.systemSerialized.targetClassName == "NewTarget"
        assert self.systemSerialized.targetClassId == 11
        assert self.systemSerialized.targetClassCode == 257
        assert self.systemSerialized.description == "updated"

        assert self.systemSerialized.update({"unknownKey": 1}) == False
        assert self.systemSerialized.update("not_a_dict") == False
        assert self.systemSerialized.update({"readOnly": True}) == True
        assert self.systemSerialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemSerialized.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemSerialized.checksum
        assert "checksum" not in self.systemSerialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemSerialized(readOnly=False)
        assert target.from_dict(self.systemSerialized.to_dict()) == True
        assert target == self.systemSerialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemSerialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemSerialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemSerialized)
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
        assert self.systemSerialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemSerialized.uuid == "restored-uuid"
        assert self.systemSerialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemSerialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemSerialized.checksum
        assert self.systemSerialized.restore_identity({}) == False
        assert self.systemSerialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemSerialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemSerialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemSerialized.clone()
            assert clone.uuid != self.systemSerialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemSerialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemSerialized = self.build_systemSerialized(readOnly=True)
        assert lockedSystemSerialized.unlock() == True
        assert lockedSystemSerialized.instanceVersion == 2
        assert lockedSystemSerialized.unlock() == False
        assert lockedSystemSerialized.instanceVersion == 2
