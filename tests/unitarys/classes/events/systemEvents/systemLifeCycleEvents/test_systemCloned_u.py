"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCloned import *

class Test_systemCloned_u(unittest.TestCase):
    """
        testing class of the SystemCloned

            attribute:
                systemCloned: class to test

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
                set_clone_from_instance
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemCloned(self, readOnly: bool = False):
        return SystemCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemCloned",
            event="system cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemCloned",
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
            self.systemCloned = self.build_systemCloned()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemCloned, SystemCloned)
        assert isinstance(self.systemCloned, SystemLifeCycleEvent)
        assert isinstance(self.systemCloned, SystemEvent)
        assert isinstance(self.systemCloned, ClassLifeCycleEvent)
        assert isinstance(self.systemCloned, ClassEvent)
        assert isinstance(self.systemCloned, Event)
        assert isinstance(self.systemCloned, MainClass)
        assert isinstance(self.systemCloned, Exception)

        assert self.systemCloned.id == 1
        assert self.systemCloned.cloneId == 60
        assert self.systemCloned.cloneUuid == "test-clone-uuid"
        assert self.systemCloned.targetSystemName == "office-computer"
        assert self.systemCloned.targetSystemMachine == "AMD64"
        assert self.systemCloned.targetSystemComponentCount == 4
        assert self.systemCloned.targetId == 42
        assert self.systemCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.systemCloned.targetClassName == "TestTarget"
        assert self.systemCloned.targetClassId == 10
        assert self.systemCloned.targetClassCode == 256
        assert self.systemCloned.eventType == "systemCloned"
        assert self.systemCloned.event == "system cloned"
        assert self.systemCloned.classType == "SystemCloned"
        assert self.systemCloned.className == "SystemCloned"
        assert self.systemCloned.isConform == True

    def test_creation(self):
        defaultSystemCloned = SystemCloned()
        assert defaultSystemCloned.id == 0
        assert defaultSystemCloned.readOnly == True
        assert defaultSystemCloned.cloneId == 0
        assert defaultSystemCloned.cloneUuid == ""
        assert defaultSystemCloned.targetSystemName == ""
        assert defaultSystemCloned.targetSystemMachine == ""
        assert defaultSystemCloned.targetSystemComponentCount == 0
        assert defaultSystemCloned.targetId == 0
        assert defaultSystemCloned.targetClassUuid == ""
        assert defaultSystemCloned.targetClassName == ""
        assert defaultSystemCloned.targetClassId == 0
        assert defaultSystemCloned.targetClassCode == 0
        assert defaultSystemCloned.eventType == "systemLifeCycleEvent"
        assert defaultSystemCloned.event == "system cloned"
        assert defaultSystemCloned.eventCode == 0
        assert defaultSystemCloned.eventLevel == 0
        assert defaultSystemCloned.classType == "SystemCloned"
        assert defaultSystemCloned.className == "SystemCloned"
        assert defaultSystemCloned.isConform == True

        with self.assertRaises(SystemCloned):
            raise defaultSystemCloned
        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemCloned
        with self.assertRaises(SystemEvent):
            raise defaultSystemCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemCloned
        with self.assertRaises(ClassEvent):
            raise defaultSystemCloned
        with self.assertRaises(Event):
            raise defaultSystemCloned

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
                SystemCloned(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemCloned.to_dict()
        createdSystemCloned = SystemCloned.__init_from_dict__(validDict)
        assert isinstance(createdSystemCloned, SystemCloned)
        assert createdSystemCloned == self.systemCloned
        assert createdSystemCloned.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemCloned.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemCloned = SystemCloned.__init_from_json__(self.systemCloned.to_json())
        assert isinstance(createdSystemCloned, SystemCloned)
        assert createdSystemCloned == self.systemCloned

        with self.assertRaises(TypeError):
            SystemCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemCloned.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemCloned = SystemCloned.__init_from_bytes__(self.systemCloned.to_bytes())
        assert isinstance(createdSystemCloned, SystemCloned)
        assert createdSystemCloned == self.systemCloned

        with self.assertRaises(TypeError):
            SystemCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemCloned.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("cloneId", 61, "bad_int"),
            ("cloneUuid", "new-clone-uuid", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemCloned, attributeName, newValue)
            assert getattr(self.systemCloned, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemCloned, attributeName, badValue)
            assert getattr(self.systemCloned, attributeName) == newValue

            self.systemCloned.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemCloned, attributeName, newValue)
            self.systemCloned.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemCloned.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemCloned, attributeName)
            setattr(self.systemCloned, f"_{attributeName}", badValue)
            assert getattr(self.systemCloned, f"check_{attributeName}_conformity")() == False
            assert self.systemCloned.check_attributes_conformity() == False
            assert self.systemCloned.isConform == False
            assert str(self.systemCloned) == NOT_CONFORM_TEXT

            setattr(self.systemCloned, f"_{attributeName}", value)
            assert getattr(self.systemCloned, f"check_{attributeName}_conformity")() == True
            assert self.systemCloned.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemCloned.set_target_from_instance(source) == True
        assert self.systemCloned.targetId == 55
        assert self.systemCloned.targetClassUuid == source.uuid
        assert self.systemCloned.targetClassName == source.className
        assert self.systemCloned.targetClassId == 12
        assert self.systemCloned.targetClassCode == 0x120
        assert self.systemCloned.targetSystemName == source.systemName
        assert self.systemCloned.targetSystemMachine == source.systemMachine
        assert self.systemCloned.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemCloned.set_target_from_instance(badSource) == False
        assert self.systemCloned.targetId == 55

        source._systemName = 123
        assert self.systemCloned.set_target_from_instance(source) == False

        self.systemCloned.lock()
        assert self.systemCloned.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemCloned.set_target_from_system(source) == True
        assert self.systemCloned.targetId == 55
        assert self.systemCloned.targetClassUuid == source.uuid
        assert self.systemCloned.targetClassName == source.className
        assert self.systemCloned.targetClassId == 12
        assert self.systemCloned.targetClassCode == 0x120
        assert self.systemCloned.targetSystemName == source.systemName
        assert self.systemCloned.targetSystemMachine == source.systemMachine
        assert self.systemCloned.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemCloned.set_target_from_system(badSource) == False
        assert self.systemCloned.targetId == 55

        source._systemName = 123
        assert self.systemCloned.set_target_from_system(source) == False

        self.systemCloned.lock()
        assert self.systemCloned.set_target_from_system(self.build_source()) == False

    def test_set_clone_from_instance(self):
        source = self.build_source()
        assert self.systemCloned.set_clone_from_instance(source) == True
        assert self.systemCloned.cloneId == 55
        assert self.systemCloned.cloneUuid == source.uuid
        assert self.systemCloned.set_clone_from_instance(SystemComponent()) == False

        source._systemName = 123
        assert self.systemCloned.set_clone_from_instance(source) == False

        self.systemCloned.lock()
        assert self.systemCloned.set_clone_from_instance(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemCloned.update({
            "cloneId": 61,
            "cloneUuid": "new-clone-uuid",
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
        assert self.systemCloned.cloneId == 61
        assert self.systemCloned.cloneUuid == "new-clone-uuid"
        assert self.systemCloned.targetSystemName == "new-computer"
        assert self.systemCloned.targetSystemMachine == "arm64"
        assert self.systemCloned.targetSystemComponentCount == 5
        assert self.systemCloned.targetId == 43
        assert self.systemCloned.targetClassUuid == "new-target-uuid"
        assert self.systemCloned.targetClassName == "NewTarget"
        assert self.systemCloned.targetClassId == 11
        assert self.systemCloned.targetClassCode == 257
        assert self.systemCloned.description == "updated"

        assert self.systemCloned.update({"unknownKey": 1}) == False
        assert self.systemCloned.update("not_a_dict") == False
        assert self.systemCloned.update({"readOnly": True}) == True
        assert self.systemCloned.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemCloned.to_dict()
        assert data["cloneId"] == 60
        assert data["cloneUuid"] == "test-clone-uuid"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemCloned.checksum
        assert "checksum" not in self.systemCloned.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemCloned(readOnly=False)
        assert target.from_dict(self.systemCloned.to_dict()) == True
        assert target == self.systemCloned

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemCloned.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemCloned.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemCloned)
        assert "cloneId: 60" in text
        assert "cloneUuid: test-clone-uuid" in text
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
        assert self.systemCloned.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemCloned.uuid == "restored-uuid"
        assert self.systemCloned.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemCloned.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemCloned.checksum
        assert self.systemCloned.restore_identity({}) == False
        assert self.systemCloned.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemCloned.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemCloned.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemCloned.clone()
            assert clone.uuid != self.systemCloned.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemCloned.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemCloned = self.build_systemCloned(readOnly=True)
        assert lockedSystemCloned.unlock() == True
        assert lockedSystemCloned.instanceVersion == 2
        assert lockedSystemCloned.unlock() == False
        assert lockedSystemCloned.instanceVersion == 2
