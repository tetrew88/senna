"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemUpdated import *

class Test_systemUpdated_u(unittest.TestCase):
    """
        testing class of the SystemUpdated

            attribute:
                systemUpdated: class to test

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

    def build_systemUpdated(self, readOnly: bool = False):
        return SystemUpdated(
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
            eventType="systemUpdated",
            event="system updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemUpdated",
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
            self.systemUpdated = self.build_systemUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemUpdated, SystemUpdated)
        assert isinstance(self.systemUpdated, SystemLifeCycleEvent)
        assert isinstance(self.systemUpdated, SystemEvent)
        assert isinstance(self.systemUpdated, ClassLifeCycleEvent)
        assert isinstance(self.systemUpdated, ClassEvent)
        assert isinstance(self.systemUpdated, Event)
        assert isinstance(self.systemUpdated, MainClass)
        assert isinstance(self.systemUpdated, Exception)

        assert self.systemUpdated.id == 1
        assert self.systemUpdated.targetSystemName == "office-computer"
        assert self.systemUpdated.targetSystemMachine == "AMD64"
        assert self.systemUpdated.targetSystemComponentCount == 4
        assert self.systemUpdated.targetId == 42
        assert self.systemUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemUpdated.targetClassName == "TestTarget"
        assert self.systemUpdated.targetClassId == 10
        assert self.systemUpdated.targetClassCode == 256
        assert self.systemUpdated.eventType == "systemUpdated"
        assert self.systemUpdated.event == "system updated"
        assert self.systemUpdated.classType == "SystemUpdated"
        assert self.systemUpdated.className == "SystemUpdated"
        assert self.systemUpdated.isConform == True

    def test_creation(self):
        defaultSystemUpdated = SystemUpdated()
        assert defaultSystemUpdated.id == 0
        assert defaultSystemUpdated.readOnly == True
        assert defaultSystemUpdated.targetSystemName == ""
        assert defaultSystemUpdated.targetSystemMachine == ""
        assert defaultSystemUpdated.targetSystemComponentCount == 0
        assert defaultSystemUpdated.targetId == 0
        assert defaultSystemUpdated.targetClassUuid == ""
        assert defaultSystemUpdated.targetClassName == ""
        assert defaultSystemUpdated.targetClassId == 0
        assert defaultSystemUpdated.targetClassCode == 0
        assert defaultSystemUpdated.eventType == "systemLifeCycleEvent"
        assert defaultSystemUpdated.event == "system updated"
        assert defaultSystemUpdated.eventCode == 0
        assert defaultSystemUpdated.eventLevel == 0
        assert defaultSystemUpdated.classType == "SystemUpdated"
        assert defaultSystemUpdated.className == "SystemUpdated"
        assert defaultSystemUpdated.isConform == True

        with self.assertRaises(SystemUpdated):
            raise defaultSystemUpdated
        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemUpdated
        with self.assertRaises(SystemEvent):
            raise defaultSystemUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemUpdated
        with self.assertRaises(Event):
            raise defaultSystemUpdated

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
                SystemUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemUpdated.to_dict()
        createdSystemUpdated = SystemUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemUpdated, SystemUpdated)
        assert createdSystemUpdated == self.systemUpdated
        assert createdSystemUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemUpdated = SystemUpdated.__init_from_json__(self.systemUpdated.to_json())
        assert isinstance(createdSystemUpdated, SystemUpdated)
        assert createdSystemUpdated == self.systemUpdated

        with self.assertRaises(TypeError):
            SystemUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemUpdated = SystemUpdated.__init_from_bytes__(self.systemUpdated.to_bytes())
        assert isinstance(createdSystemUpdated, SystemUpdated)
        assert createdSystemUpdated == self.systemUpdated

        with self.assertRaises(TypeError):
            SystemUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemUpdated, attributeName, newValue)
            assert getattr(self.systemUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemUpdated, attributeName, badValue)
            assert getattr(self.systemUpdated, attributeName) == newValue

            self.systemUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemUpdated, attributeName, newValue)
            self.systemUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemUpdated, attributeName)
            setattr(self.systemUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemUpdated.check_attributes_conformity() == False
            assert self.systemUpdated.isConform == False
            assert str(self.systemUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemUpdated, f"_{attributeName}", value)
            assert getattr(self.systemUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemUpdated.set_target_from_instance(source) == True
        assert self.systemUpdated.targetId == 55
        assert self.systemUpdated.targetClassUuid == source.uuid
        assert self.systemUpdated.targetClassName == source.className
        assert self.systemUpdated.targetClassId == 12
        assert self.systemUpdated.targetClassCode == 0x120
        assert self.systemUpdated.targetSystemName == source.systemName
        assert self.systemUpdated.targetSystemMachine == source.systemMachine
        assert self.systemUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemUpdated.set_target_from_instance(badSource) == False
        assert self.systemUpdated.targetId == 55

        source._systemName = 123
        assert self.systemUpdated.set_target_from_instance(source) == False

        self.systemUpdated.lock()
        assert self.systemUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemUpdated.set_target_from_system(source) == True
        assert self.systemUpdated.targetId == 55
        assert self.systemUpdated.targetClassUuid == source.uuid
        assert self.systemUpdated.targetClassName == source.className
        assert self.systemUpdated.targetClassId == 12
        assert self.systemUpdated.targetClassCode == 0x120
        assert self.systemUpdated.targetSystemName == source.systemName
        assert self.systemUpdated.targetSystemMachine == source.systemMachine
        assert self.systemUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemUpdated.set_target_from_system(badSource) == False
        assert self.systemUpdated.targetId == 55

        source._systemName = 123
        assert self.systemUpdated.set_target_from_system(source) == False

        self.systemUpdated.lock()
        assert self.systemUpdated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemUpdated.update({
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
        assert self.systemUpdated.targetSystemName == "new-computer"
        assert self.systemUpdated.targetSystemMachine == "arm64"
        assert self.systemUpdated.targetSystemComponentCount == 5
        assert self.systemUpdated.targetId == 43
        assert self.systemUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemUpdated.targetClassName == "NewTarget"
        assert self.systemUpdated.targetClassId == 11
        assert self.systemUpdated.targetClassCode == 257
        assert self.systemUpdated.description == "updated"

        assert self.systemUpdated.update({"unknownKey": 1}) == False
        assert self.systemUpdated.update("not_a_dict") == False
        assert self.systemUpdated.update({"readOnly": True}) == True
        assert self.systemUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemUpdated.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemUpdated.checksum
        assert "checksum" not in self.systemUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemUpdated(readOnly=False)
        assert target.from_dict(self.systemUpdated.to_dict()) == True
        assert target == self.systemUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemUpdated)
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
        assert self.systemUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemUpdated.uuid == "restored-uuid"
        assert self.systemUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemUpdated.checksum
        assert self.systemUpdated.restore_identity({}) == False
        assert self.systemUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemUpdated.clone()
            assert clone.uuid != self.systemUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemUpdated = self.build_systemUpdated(readOnly=True)
        assert lockedSystemUpdated.unlock() == True
        assert lockedSystemUpdated.instanceVersion == 2
        assert lockedSystemUpdated.unlock() == False
        assert lockedSystemUpdated.instanceVersion == 2
