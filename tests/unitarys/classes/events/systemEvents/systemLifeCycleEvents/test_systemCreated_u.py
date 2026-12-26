"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCreated import *

class Test_systemCreated_u(unittest.TestCase):
    """
        testing class of the SystemCreated

            attribute:
                systemCreated: class to test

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

    def build_systemCreated(self, readOnly: bool = False):
        return SystemCreated(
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
            eventType="systemCreated",
            event="system created",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemCreated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemCreated",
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
            self.systemCreated = self.build_systemCreated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemCreated, SystemCreated)
        assert isinstance(self.systemCreated, SystemLifeCycleEvent)
        assert isinstance(self.systemCreated, SystemEvent)
        assert isinstance(self.systemCreated, ClassLifeCycleEvent)
        assert isinstance(self.systemCreated, ClassEvent)
        assert isinstance(self.systemCreated, Event)
        assert isinstance(self.systemCreated, MainClass)
        assert isinstance(self.systemCreated, Exception)

        assert self.systemCreated.id == 1
        assert self.systemCreated.targetSystemName == "office-computer"
        assert self.systemCreated.targetSystemMachine == "AMD64"
        assert self.systemCreated.targetSystemComponentCount == 4
        assert self.systemCreated.targetId == 42
        assert self.systemCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemCreated.targetClassName == "TestTarget"
        assert self.systemCreated.targetClassId == 10
        assert self.systemCreated.targetClassCode == 256
        assert self.systemCreated.eventType == "systemCreated"
        assert self.systemCreated.event == "system created"
        assert self.systemCreated.classType == "SystemCreated"
        assert self.systemCreated.className == "SystemCreated"
        assert self.systemCreated.isConform == True

    def test_creation(self):
        defaultSystemCreated = SystemCreated()
        assert defaultSystemCreated.id == 0
        assert defaultSystemCreated.readOnly == True
        assert defaultSystemCreated.targetSystemName == ""
        assert defaultSystemCreated.targetSystemMachine == ""
        assert defaultSystemCreated.targetSystemComponentCount == 0
        assert defaultSystemCreated.targetId == 0
        assert defaultSystemCreated.targetClassUuid == ""
        assert defaultSystemCreated.targetClassName == ""
        assert defaultSystemCreated.targetClassId == 0
        assert defaultSystemCreated.targetClassCode == 0
        assert defaultSystemCreated.eventType == "systemLifeCycleEvent"
        assert defaultSystemCreated.event == "system created"
        assert defaultSystemCreated.eventCode == 0
        assert defaultSystemCreated.eventLevel == 0
        assert defaultSystemCreated.classType == "SystemCreated"
        assert defaultSystemCreated.className == "SystemCreated"
        assert defaultSystemCreated.isConform == True

        with self.assertRaises(SystemCreated):
            raise defaultSystemCreated
        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemCreated
        with self.assertRaises(SystemEvent):
            raise defaultSystemCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemCreated
        with self.assertRaises(ClassEvent):
            raise defaultSystemCreated
        with self.assertRaises(Event):
            raise defaultSystemCreated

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
                SystemCreated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemCreated.to_dict()
        createdSystemCreated = SystemCreated.__init_from_dict__(validDict)
        assert isinstance(createdSystemCreated, SystemCreated)
        assert createdSystemCreated == self.systemCreated
        assert createdSystemCreated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemCreated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemCreated = SystemCreated.__init_from_json__(self.systemCreated.to_json())
        assert isinstance(createdSystemCreated, SystemCreated)
        assert createdSystemCreated == self.systemCreated

        with self.assertRaises(TypeError):
            SystemCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemCreated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemCreated = SystemCreated.__init_from_bytes__(self.systemCreated.to_bytes())
        assert isinstance(createdSystemCreated, SystemCreated)
        assert createdSystemCreated == self.systemCreated

        with self.assertRaises(TypeError):
            SystemCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemCreated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemCreated, attributeName, newValue)
            assert getattr(self.systemCreated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemCreated, attributeName, badValue)
            assert getattr(self.systemCreated, attributeName) == newValue

            self.systemCreated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemCreated, attributeName, newValue)
            self.systemCreated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemCreated.check_attributes_conformity() == True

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
            value = getattr(self.systemCreated, attributeName)
            setattr(self.systemCreated, f"_{attributeName}", badValue)
            assert getattr(self.systemCreated, f"check_{attributeName}_conformity")() == False
            assert self.systemCreated.check_attributes_conformity() == False
            assert self.systemCreated.isConform == False
            assert str(self.systemCreated) == NOT_CONFORM_TEXT

            setattr(self.systemCreated, f"_{attributeName}", value)
            assert getattr(self.systemCreated, f"check_{attributeName}_conformity")() == True
            assert self.systemCreated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemCreated.set_target_from_instance(source) == True
        assert self.systemCreated.targetId == 55
        assert self.systemCreated.targetClassUuid == source.uuid
        assert self.systemCreated.targetClassName == source.className
        assert self.systemCreated.targetClassId == 12
        assert self.systemCreated.targetClassCode == 0x120
        assert self.systemCreated.targetSystemName == source.systemName
        assert self.systemCreated.targetSystemMachine == source.systemMachine
        assert self.systemCreated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemCreated.set_target_from_instance(badSource) == False
        assert self.systemCreated.targetId == 55

        source._systemName = 123
        assert self.systemCreated.set_target_from_instance(source) == False

        self.systemCreated.lock()
        assert self.systemCreated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemCreated.set_target_from_system(source) == True
        assert self.systemCreated.targetId == 55
        assert self.systemCreated.targetClassUuid == source.uuid
        assert self.systemCreated.targetClassName == source.className
        assert self.systemCreated.targetClassId == 12
        assert self.systemCreated.targetClassCode == 0x120
        assert self.systemCreated.targetSystemName == source.systemName
        assert self.systemCreated.targetSystemMachine == source.systemMachine
        assert self.systemCreated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemCreated.set_target_from_system(badSource) == False
        assert self.systemCreated.targetId == 55

        source._systemName = 123
        assert self.systemCreated.set_target_from_system(source) == False

        self.systemCreated.lock()
        assert self.systemCreated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemCreated.update({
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
        assert self.systemCreated.targetSystemName == "new-computer"
        assert self.systemCreated.targetSystemMachine == "arm64"
        assert self.systemCreated.targetSystemComponentCount == 5
        assert self.systemCreated.targetId == 43
        assert self.systemCreated.targetClassUuid == "new-target-uuid"
        assert self.systemCreated.targetClassName == "NewTarget"
        assert self.systemCreated.targetClassId == 11
        assert self.systemCreated.targetClassCode == 257
        assert self.systemCreated.description == "updated"

        assert self.systemCreated.update({"unknownKey": 1}) == False
        assert self.systemCreated.update("not_a_dict") == False
        assert self.systemCreated.update({"readOnly": True}) == True
        assert self.systemCreated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemCreated.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemCreated.checksum
        assert "checksum" not in self.systemCreated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemCreated(readOnly=False)
        assert target.from_dict(self.systemCreated.to_dict()) == True
        assert target == self.systemCreated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemCreated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemCreated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemCreated)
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
        assert self.systemCreated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemCreated.uuid == "restored-uuid"
        assert self.systemCreated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemCreated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemCreated.checksum
        assert self.systemCreated.restore_identity({}) == False
        assert self.systemCreated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemCreated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemCreated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemCreated.clone()
            assert clone.uuid != self.systemCreated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemCreated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemCreated = self.build_systemCreated(readOnly=True)
        assert lockedSystemCreated.unlock() == True
        assert lockedSystemCreated.instanceVersion == 2
        assert lockedSystemCreated.unlock() == False
        assert lockedSystemCreated.instanceVersion == 2
