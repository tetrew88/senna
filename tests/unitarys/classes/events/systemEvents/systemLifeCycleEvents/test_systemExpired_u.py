"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemExpired import *

class Test_systemExpired_u(unittest.TestCase):
    """
        testing class of the SystemExpired

            attribute:
                systemExpired: class to test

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

    def build_systemExpired(self, readOnly: bool = False):
        return SystemExpired(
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
            eventType="systemExpired",
            event="system expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemExpired",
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
            self.systemExpired = self.build_systemExpired()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemExpired, SystemExpired)
        assert isinstance(self.systemExpired, SystemLifeCycleEvent)
        assert isinstance(self.systemExpired, SystemEvent)
        assert isinstance(self.systemExpired, ClassLifeCycleEvent)
        assert isinstance(self.systemExpired, ClassEvent)
        assert isinstance(self.systemExpired, Event)
        assert isinstance(self.systemExpired, MainClass)
        assert isinstance(self.systemExpired, Exception)

        assert self.systemExpired.id == 1
        assert self.systemExpired.targetSystemName == "office-computer"
        assert self.systemExpired.targetSystemMachine == "AMD64"
        assert self.systemExpired.targetSystemComponentCount == 4
        assert self.systemExpired.targetId == 42
        assert self.systemExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.systemExpired.targetClassName == "TestTarget"
        assert self.systemExpired.targetClassId == 10
        assert self.systemExpired.targetClassCode == 256
        assert self.systemExpired.eventType == "systemExpired"
        assert self.systemExpired.event == "system expired"
        assert self.systemExpired.classType == "SystemExpired"
        assert self.systemExpired.className == "SystemExpired"
        assert self.systemExpired.isConform == True

    def test_creation(self):
        defaultSystemExpired = SystemExpired()
        assert defaultSystemExpired.id == 0
        assert defaultSystemExpired.readOnly == True
        assert defaultSystemExpired.targetSystemName == ""
        assert defaultSystemExpired.targetSystemMachine == ""
        assert defaultSystemExpired.targetSystemComponentCount == 0
        assert defaultSystemExpired.targetId == 0
        assert defaultSystemExpired.targetClassUuid == ""
        assert defaultSystemExpired.targetClassName == ""
        assert defaultSystemExpired.targetClassId == 0
        assert defaultSystemExpired.targetClassCode == 0
        assert defaultSystemExpired.eventType == "systemLifeCycleEvent"
        assert defaultSystemExpired.event == "system expired"
        assert defaultSystemExpired.eventCode == 0
        assert defaultSystemExpired.eventLevel == 0
        assert defaultSystemExpired.classType == "SystemExpired"
        assert defaultSystemExpired.className == "SystemExpired"
        assert defaultSystemExpired.isConform == True

        with self.assertRaises(SystemExpired):
            raise defaultSystemExpired
        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemExpired
        with self.assertRaises(SystemEvent):
            raise defaultSystemExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemExpired
        with self.assertRaises(ClassEvent):
            raise defaultSystemExpired
        with self.assertRaises(Event):
            raise defaultSystemExpired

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
                SystemExpired(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemExpired.to_dict()
        createdSystemExpired = SystemExpired.__init_from_dict__(validDict)
        assert isinstance(createdSystemExpired, SystemExpired)
        assert createdSystemExpired == self.systemExpired
        assert createdSystemExpired.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemExpired.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemExpired = SystemExpired.__init_from_json__(self.systemExpired.to_json())
        assert isinstance(createdSystemExpired, SystemExpired)
        assert createdSystemExpired == self.systemExpired

        with self.assertRaises(TypeError):
            SystemExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemExpired.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemExpired = SystemExpired.__init_from_bytes__(self.systemExpired.to_bytes())
        assert isinstance(createdSystemExpired, SystemExpired)
        assert createdSystemExpired == self.systemExpired

        with self.assertRaises(TypeError):
            SystemExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemExpired.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemExpired, attributeName, newValue)
            assert getattr(self.systemExpired, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemExpired, attributeName, badValue)
            assert getattr(self.systemExpired, attributeName) == newValue

            self.systemExpired.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemExpired, attributeName, newValue)
            self.systemExpired.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemExpired.check_attributes_conformity() == True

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
            value = getattr(self.systemExpired, attributeName)
            setattr(self.systemExpired, f"_{attributeName}", badValue)
            assert getattr(self.systemExpired, f"check_{attributeName}_conformity")() == False
            assert self.systemExpired.check_attributes_conformity() == False
            assert self.systemExpired.isConform == False
            assert str(self.systemExpired) == NOT_CONFORM_TEXT

            setattr(self.systemExpired, f"_{attributeName}", value)
            assert getattr(self.systemExpired, f"check_{attributeName}_conformity")() == True
            assert self.systemExpired.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemExpired.set_target_from_instance(source) == True
        assert self.systemExpired.targetId == 55
        assert self.systemExpired.targetClassUuid == source.uuid
        assert self.systemExpired.targetClassName == source.className
        assert self.systemExpired.targetClassId == 12
        assert self.systemExpired.targetClassCode == 0x120
        assert self.systemExpired.targetSystemName == source.systemName
        assert self.systemExpired.targetSystemMachine == source.systemMachine
        assert self.systemExpired.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemExpired.set_target_from_instance(badSource) == False
        assert self.systemExpired.targetId == 55

        source._systemName = 123
        assert self.systemExpired.set_target_from_instance(source) == False

        self.systemExpired.lock()
        assert self.systemExpired.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemExpired.set_target_from_system(source) == True
        assert self.systemExpired.targetId == 55
        assert self.systemExpired.targetClassUuid == source.uuid
        assert self.systemExpired.targetClassName == source.className
        assert self.systemExpired.targetClassId == 12
        assert self.systemExpired.targetClassCode == 0x120
        assert self.systemExpired.targetSystemName == source.systemName
        assert self.systemExpired.targetSystemMachine == source.systemMachine
        assert self.systemExpired.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemExpired.set_target_from_system(badSource) == False
        assert self.systemExpired.targetId == 55

        source._systemName = 123
        assert self.systemExpired.set_target_from_system(source) == False

        self.systemExpired.lock()
        assert self.systemExpired.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemExpired.update({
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
        assert self.systemExpired.targetSystemName == "new-computer"
        assert self.systemExpired.targetSystemMachine == "arm64"
        assert self.systemExpired.targetSystemComponentCount == 5
        assert self.systemExpired.targetId == 43
        assert self.systemExpired.targetClassUuid == "new-target-uuid"
        assert self.systemExpired.targetClassName == "NewTarget"
        assert self.systemExpired.targetClassId == 11
        assert self.systemExpired.targetClassCode == 257
        assert self.systemExpired.description == "updated"

        assert self.systemExpired.update({"unknownKey": 1}) == False
        assert self.systemExpired.update("not_a_dict") == False
        assert self.systemExpired.update({"readOnly": True}) == True
        assert self.systemExpired.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemExpired.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemExpired.checksum
        assert "checksum" not in self.systemExpired.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemExpired(readOnly=False)
        assert target.from_dict(self.systemExpired.to_dict()) == True
        assert target == self.systemExpired

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemExpired.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemExpired.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemExpired)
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
        assert self.systemExpired.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemExpired.uuid == "restored-uuid"
        assert self.systemExpired.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemExpired.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemExpired.checksum
        assert self.systemExpired.restore_identity({}) == False
        assert self.systemExpired.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemExpired.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemExpired.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemExpired.clone()
            assert clone.uuid != self.systemExpired.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemExpired.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemExpired = self.build_systemExpired(readOnly=True)
        assert lockedSystemExpired.unlock() == True
        assert lockedSystemExpired.instanceVersion == 2
        assert lockedSystemExpired.unlock() == False
        assert lockedSystemExpired.instanceVersion == 2
