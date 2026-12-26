"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemDisabled import *

class Test_systemDisabled_u(unittest.TestCase):
    """
        testing class of the SystemDisabled

            attribute:
                systemDisabled: class to test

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

    def build_systemDisabled(self, readOnly: bool = False):
        return SystemDisabled(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemDisabled",
            event="system disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDisabled",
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
            self.systemDisabled = self.build_systemDisabled()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemDisabled, SystemDisabled)
        assert isinstance(self.systemDisabled, SystemStateChanged)
        assert isinstance(self.systemDisabled, SystemStateEvent)
        assert isinstance(self.systemDisabled, SystemEvent)
        assert isinstance(self.systemDisabled, ClassStateEvent)
        assert isinstance(self.systemDisabled, ClassEvent)
        assert isinstance(self.systemDisabled, Event)
        assert isinstance(self.systemDisabled, MainClass)
        assert isinstance(self.systemDisabled, Exception)

        assert self.systemDisabled.id == 1
        assert self.systemDisabled.stateName == "readOnly"
        assert self.systemDisabled.oldState == "False"
        assert self.systemDisabled.newState == "True"
        assert self.systemDisabled.targetSystemName == "office-computer"
        assert self.systemDisabled.targetSystemMachine == "AMD64"
        assert self.systemDisabled.targetSystemComponentCount == 4
        assert self.systemDisabled.targetId == 42
        assert self.systemDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.systemDisabled.targetClassName == "TestTarget"
        assert self.systemDisabled.targetClassId == 10
        assert self.systemDisabled.targetClassCode == 256
        assert self.systemDisabled.eventType == "systemDisabled"
        assert self.systemDisabled.event == "system disabled"
        assert self.systemDisabled.classType == "SystemDisabled"
        assert self.systemDisabled.className == "SystemDisabled"
        assert self.systemDisabled.isConform == True

    def test_creation(self):
        defaultSystemDisabled = SystemDisabled()
        assert defaultSystemDisabled.id == 0
        assert defaultSystemDisabled.readOnly == True
        assert defaultSystemDisabled.stateName == "isActive"
        assert defaultSystemDisabled.oldState == "True"
        assert defaultSystemDisabled.newState == "False"
        assert defaultSystemDisabled.targetSystemName == ""
        assert defaultSystemDisabled.targetSystemMachine == ""
        assert defaultSystemDisabled.targetSystemComponentCount == 0
        assert defaultSystemDisabled.targetId == 0
        assert defaultSystemDisabled.targetClassUuid == ""
        assert defaultSystemDisabled.targetClassName == ""
        assert defaultSystemDisabled.targetClassId == 0
        assert defaultSystemDisabled.targetClassCode == 0
        assert defaultSystemDisabled.eventType == "systemStateEvent"
        assert defaultSystemDisabled.event == "system disabled"
        assert defaultSystemDisabled.eventCode == 0
        assert defaultSystemDisabled.eventLevel == 0
        assert defaultSystemDisabled.classType == "SystemDisabled"
        assert defaultSystemDisabled.className == "SystemDisabled"
        assert defaultSystemDisabled.isConform == True

        with self.assertRaises(SystemDisabled):
            raise defaultSystemDisabled
        with self.assertRaises(SystemStateChanged):
            raise defaultSystemDisabled
        with self.assertRaises(SystemStateEvent):
            raise defaultSystemDisabled
        with self.assertRaises(SystemEvent):
            raise defaultSystemDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemDisabled
        with self.assertRaises(ClassEvent):
            raise defaultSystemDisabled
        with self.assertRaises(Event):
            raise defaultSystemDisabled

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                SystemDisabled(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemDisabled.to_dict()
        createdSystemDisabled = SystemDisabled.__init_from_dict__(validDict)
        assert isinstance(createdSystemDisabled, SystemDisabled)
        assert createdSystemDisabled == self.systemDisabled
        assert createdSystemDisabled.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemDisabled.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemDisabled = SystemDisabled.__init_from_json__(self.systemDisabled.to_json())
        assert isinstance(createdSystemDisabled, SystemDisabled)
        assert createdSystemDisabled == self.systemDisabled

        with self.assertRaises(TypeError):
            SystemDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemDisabled.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemDisabled = SystemDisabled.__init_from_bytes__(self.systemDisabled.to_bytes())
        assert isinstance(createdSystemDisabled, SystemDisabled)
        assert createdSystemDisabled == self.systemDisabled

        with self.assertRaises(TypeError):
            SystemDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemDisabled.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemDisabled, attributeName, newValue)
            assert getattr(self.systemDisabled, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemDisabled, attributeName, badValue)
            assert getattr(self.systemDisabled, attributeName) == newValue

            self.systemDisabled.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemDisabled, attributeName, newValue)
            self.systemDisabled.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemDisabled.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemDisabled, attributeName)
            setattr(self.systemDisabled, f"_{attributeName}", badValue)
            assert getattr(self.systemDisabled, f"check_{attributeName}_conformity")() == False
            assert self.systemDisabled.check_attributes_conformity() == False
            assert self.systemDisabled.isConform == False
            assert str(self.systemDisabled) == NOT_CONFORM_TEXT

            setattr(self.systemDisabled, f"_{attributeName}", value)
            assert getattr(self.systemDisabled, f"check_{attributeName}_conformity")() == True
            assert self.systemDisabled.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemDisabled.set_target_from_instance(source) == True
        assert self.systemDisabled.targetId == 55
        assert self.systemDisabled.targetClassUuid == source.uuid
        assert self.systemDisabled.targetClassName == source.className
        assert self.systemDisabled.targetClassId == 12
        assert self.systemDisabled.targetClassCode == 0x120
        assert self.systemDisabled.targetSystemName == source.systemName
        assert self.systemDisabled.targetSystemMachine == source.systemMachine
        assert self.systemDisabled.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemDisabled.set_target_from_instance(badSource) == False
        assert self.systemDisabled.targetId == 55

        source._systemName = 123
        assert self.systemDisabled.set_target_from_instance(source) == False

        self.systemDisabled.lock()
        assert self.systemDisabled.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemDisabled.set_target_from_system(source) == True
        assert self.systemDisabled.targetId == 55
        assert self.systemDisabled.targetClassUuid == source.uuid
        assert self.systemDisabled.targetClassName == source.className
        assert self.systemDisabled.targetClassId == 12
        assert self.systemDisabled.targetClassCode == 0x120
        assert self.systemDisabled.targetSystemName == source.systemName
        assert self.systemDisabled.targetSystemMachine == source.systemMachine
        assert self.systemDisabled.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemDisabled.set_target_from_system(badSource) == False
        assert self.systemDisabled.targetId == 55

        source._systemName = 123
        assert self.systemDisabled.set_target_from_system(source) == False

        self.systemDisabled.lock()
        assert self.systemDisabled.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemDisabled.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.systemDisabled.stateName == "isActive"
        assert self.systemDisabled.oldState == "old"
        assert self.systemDisabled.newState == "new"
        assert self.systemDisabled.targetSystemName == "new-computer"
        assert self.systemDisabled.targetSystemMachine == "arm64"
        assert self.systemDisabled.targetSystemComponentCount == 5
        assert self.systemDisabled.targetId == 43
        assert self.systemDisabled.targetClassUuid == "new-target-uuid"
        assert self.systemDisabled.targetClassName == "NewTarget"
        assert self.systemDisabled.targetClassId == 11
        assert self.systemDisabled.targetClassCode == 257
        assert self.systemDisabled.description == "updated"

        assert self.systemDisabled.update({"unknownKey": 1}) == False
        assert self.systemDisabled.update("not_a_dict") == False
        assert self.systemDisabled.update({"readOnly": True}) == True
        assert self.systemDisabled.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemDisabled.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemDisabled.checksum
        assert "checksum" not in self.systemDisabled.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemDisabled(readOnly=False)
        assert target.from_dict(self.systemDisabled.to_dict()) == True
        assert target == self.systemDisabled

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemDisabled.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemDisabled.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemDisabled)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.systemDisabled.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemDisabled.uuid == "restored-uuid"
        assert self.systemDisabled.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemDisabled.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemDisabled.checksum
        assert self.systemDisabled.restore_identity({}) == False
        assert self.systemDisabled.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemDisabled.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemDisabled.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemDisabled.clone()
            assert clone.uuid != self.systemDisabled.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemDisabled.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemDisabled = self.build_systemDisabled(readOnly=True)
        assert lockedSystemDisabled.unlock() == True
        assert lockedSystemDisabled.instanceVersion == 2
        assert lockedSystemDisabled.unlock() == False
        assert lockedSystemDisabled.instanceVersion == 2
