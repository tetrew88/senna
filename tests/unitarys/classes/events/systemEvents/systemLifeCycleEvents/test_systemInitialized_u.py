"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemInitialized import *

class Test_systemInitialized_u(unittest.TestCase):
    """
        testing class of the SystemInitialized

            attribute:
                systemInitialized: class to test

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

    def build_systemInitialized(self, readOnly: bool = False):
        return SystemInitialized(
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
            eventType="systemInitialized",
            event="system initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemInitialized",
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
            self.systemInitialized = self.build_systemInitialized()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemInitialized, SystemInitialized)
        assert isinstance(self.systemInitialized, SystemLifeCycleEvent)
        assert isinstance(self.systemInitialized, SystemEvent)
        assert isinstance(self.systemInitialized, ClassLifeCycleEvent)
        assert isinstance(self.systemInitialized, ClassEvent)
        assert isinstance(self.systemInitialized, Event)
        assert isinstance(self.systemInitialized, MainClass)
        assert isinstance(self.systemInitialized, Exception)

        assert self.systemInitialized.id == 1
        assert self.systemInitialized.targetSystemName == "office-computer"
        assert self.systemInitialized.targetSystemMachine == "AMD64"
        assert self.systemInitialized.targetSystemComponentCount == 4
        assert self.systemInitialized.targetId == 42
        assert self.systemInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.systemInitialized.targetClassName == "TestTarget"
        assert self.systemInitialized.targetClassId == 10
        assert self.systemInitialized.targetClassCode == 256
        assert self.systemInitialized.eventType == "systemInitialized"
        assert self.systemInitialized.event == "system initialized"
        assert self.systemInitialized.classType == "SystemInitialized"
        assert self.systemInitialized.className == "SystemInitialized"
        assert self.systemInitialized.isConform == True

    def test_creation(self):
        defaultSystemInitialized = SystemInitialized()
        assert defaultSystemInitialized.id == 0
        assert defaultSystemInitialized.readOnly == True
        assert defaultSystemInitialized.targetSystemName == ""
        assert defaultSystemInitialized.targetSystemMachine == ""
        assert defaultSystemInitialized.targetSystemComponentCount == 0
        assert defaultSystemInitialized.targetId == 0
        assert defaultSystemInitialized.targetClassUuid == ""
        assert defaultSystemInitialized.targetClassName == ""
        assert defaultSystemInitialized.targetClassId == 0
        assert defaultSystemInitialized.targetClassCode == 0
        assert defaultSystemInitialized.eventType == "systemLifeCycleEvent"
        assert defaultSystemInitialized.event == "system initialized"
        assert defaultSystemInitialized.eventCode == 0
        assert defaultSystemInitialized.eventLevel == 0
        assert defaultSystemInitialized.classType == "SystemInitialized"
        assert defaultSystemInitialized.className == "SystemInitialized"
        assert defaultSystemInitialized.isConform == True

        with self.assertRaises(SystemInitialized):
            raise defaultSystemInitialized
        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemInitialized
        with self.assertRaises(SystemEvent):
            raise defaultSystemInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemInitialized
        with self.assertRaises(ClassEvent):
            raise defaultSystemInitialized
        with self.assertRaises(Event):
            raise defaultSystemInitialized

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
                SystemInitialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemInitialized.to_dict()
        createdSystemInitialized = SystemInitialized.__init_from_dict__(validDict)
        assert isinstance(createdSystemInitialized, SystemInitialized)
        assert createdSystemInitialized == self.systemInitialized
        assert createdSystemInitialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemInitialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemInitialized = SystemInitialized.__init_from_json__(self.systemInitialized.to_json())
        assert isinstance(createdSystemInitialized, SystemInitialized)
        assert createdSystemInitialized == self.systemInitialized

        with self.assertRaises(TypeError):
            SystemInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemInitialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemInitialized = SystemInitialized.__init_from_bytes__(self.systemInitialized.to_bytes())
        assert isinstance(createdSystemInitialized, SystemInitialized)
        assert createdSystemInitialized == self.systemInitialized

        with self.assertRaises(TypeError):
            SystemInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemInitialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemInitialized, attributeName, newValue)
            assert getattr(self.systemInitialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemInitialized, attributeName, badValue)
            assert getattr(self.systemInitialized, attributeName) == newValue

            self.systemInitialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemInitialized, attributeName, newValue)
            self.systemInitialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemInitialized.check_attributes_conformity() == True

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
            value = getattr(self.systemInitialized, attributeName)
            setattr(self.systemInitialized, f"_{attributeName}", badValue)
            assert getattr(self.systemInitialized, f"check_{attributeName}_conformity")() == False
            assert self.systemInitialized.check_attributes_conformity() == False
            assert self.systemInitialized.isConform == False
            assert str(self.systemInitialized) == NOT_CONFORM_TEXT

            setattr(self.systemInitialized, f"_{attributeName}", value)
            assert getattr(self.systemInitialized, f"check_{attributeName}_conformity")() == True
            assert self.systemInitialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemInitialized.set_target_from_instance(source) == True
        assert self.systemInitialized.targetId == 55
        assert self.systemInitialized.targetClassUuid == source.uuid
        assert self.systemInitialized.targetClassName == source.className
        assert self.systemInitialized.targetClassId == 12
        assert self.systemInitialized.targetClassCode == 0x120
        assert self.systemInitialized.targetSystemName == source.systemName
        assert self.systemInitialized.targetSystemMachine == source.systemMachine
        assert self.systemInitialized.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemInitialized.set_target_from_instance(badSource) == False
        assert self.systemInitialized.targetId == 55

        source._systemName = 123
        assert self.systemInitialized.set_target_from_instance(source) == False

        self.systemInitialized.lock()
        assert self.systemInitialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemInitialized.set_target_from_system(source) == True
        assert self.systemInitialized.targetId == 55
        assert self.systemInitialized.targetClassUuid == source.uuid
        assert self.systemInitialized.targetClassName == source.className
        assert self.systemInitialized.targetClassId == 12
        assert self.systemInitialized.targetClassCode == 0x120
        assert self.systemInitialized.targetSystemName == source.systemName
        assert self.systemInitialized.targetSystemMachine == source.systemMachine
        assert self.systemInitialized.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemInitialized.set_target_from_system(badSource) == False
        assert self.systemInitialized.targetId == 55

        source._systemName = 123
        assert self.systemInitialized.set_target_from_system(source) == False

        self.systemInitialized.lock()
        assert self.systemInitialized.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemInitialized.update({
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
        assert self.systemInitialized.targetSystemName == "new-computer"
        assert self.systemInitialized.targetSystemMachine == "arm64"
        assert self.systemInitialized.targetSystemComponentCount == 5
        assert self.systemInitialized.targetId == 43
        assert self.systemInitialized.targetClassUuid == "new-target-uuid"
        assert self.systemInitialized.targetClassName == "NewTarget"
        assert self.systemInitialized.targetClassId == 11
        assert self.systemInitialized.targetClassCode == 257
        assert self.systemInitialized.description == "updated"

        assert self.systemInitialized.update({"unknownKey": 1}) == False
        assert self.systemInitialized.update("not_a_dict") == False
        assert self.systemInitialized.update({"readOnly": True}) == True
        assert self.systemInitialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemInitialized.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemInitialized.checksum
        assert "checksum" not in self.systemInitialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemInitialized(readOnly=False)
        assert target.from_dict(self.systemInitialized.to_dict()) == True
        assert target == self.systemInitialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemInitialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemInitialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemInitialized)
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
        assert self.systemInitialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemInitialized.uuid == "restored-uuid"
        assert self.systemInitialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemInitialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemInitialized.checksum
        assert self.systemInitialized.restore_identity({}) == False
        assert self.systemInitialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemInitialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemInitialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemInitialized.clone()
            assert clone.uuid != self.systemInitialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemInitialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemInitialized = self.build_systemInitialized(readOnly=True)
        assert lockedSystemInitialized.unlock() == True
        assert lockedSystemInitialized.instanceVersion == 2
        assert lockedSystemInitialized.unlock() == False
        assert lockedSystemInitialized.instanceVersion == 2
