"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateChanged import *

class Test_systemStateChanged_u(unittest.TestCase):
    """
        testing class of the SystemStateChanged

            attribute:
                systemStateChanged: class to test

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

    def build_systemStateChanged(self, readOnly: bool = False):
        return SystemStateChanged(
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
            eventType="systemStateChanged",
            event="system state changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStateChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStateChanged",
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
            self.systemStateChanged = self.build_systemStateChanged()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStateChanged, SystemStateChanged)
        assert isinstance(self.systemStateChanged, SystemStateEvent)
        assert isinstance(self.systemStateChanged, SystemEvent)
        assert isinstance(self.systemStateChanged, ClassStateEvent)
        assert isinstance(self.systemStateChanged, ClassEvent)
        assert isinstance(self.systemStateChanged, Event)
        assert isinstance(self.systemStateChanged, MainClass)
        assert isinstance(self.systemStateChanged, Exception)

        assert self.systemStateChanged.id == 1
        assert self.systemStateChanged.stateName == "readOnly"
        assert self.systemStateChanged.oldState == "False"
        assert self.systemStateChanged.newState == "True"
        assert self.systemStateChanged.targetSystemName == "office-computer"
        assert self.systemStateChanged.targetSystemMachine == "AMD64"
        assert self.systemStateChanged.targetSystemComponentCount == 4
        assert self.systemStateChanged.targetId == 42
        assert self.systemStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStateChanged.targetClassName == "TestTarget"
        assert self.systemStateChanged.targetClassId == 10
        assert self.systemStateChanged.targetClassCode == 256
        assert self.systemStateChanged.eventType == "systemStateChanged"
        assert self.systemStateChanged.event == "system state changed"
        assert self.systemStateChanged.classType == "SystemStateChanged"
        assert self.systemStateChanged.className == "SystemStateChanged"
        assert self.systemStateChanged.isConform == True

    def test_creation(self):
        defaultSystemStateChanged = SystemStateChanged()
        assert defaultSystemStateChanged.id == 0
        assert defaultSystemStateChanged.readOnly == True
        assert defaultSystemStateChanged.stateName == ""
        assert defaultSystemStateChanged.oldState == ""
        assert defaultSystemStateChanged.newState == ""
        assert defaultSystemStateChanged.targetSystemName == ""
        assert defaultSystemStateChanged.targetSystemMachine == ""
        assert defaultSystemStateChanged.targetSystemComponentCount == 0
        assert defaultSystemStateChanged.targetId == 0
        assert defaultSystemStateChanged.targetClassUuid == ""
        assert defaultSystemStateChanged.targetClassName == ""
        assert defaultSystemStateChanged.targetClassId == 0
        assert defaultSystemStateChanged.targetClassCode == 0
        assert defaultSystemStateChanged.eventType == "systemStateEvent"
        assert defaultSystemStateChanged.event == "system state changed"
        assert defaultSystemStateChanged.eventCode == 0
        assert defaultSystemStateChanged.eventLevel == 0
        assert defaultSystemStateChanged.classType == "SystemStateChanged"
        assert defaultSystemStateChanged.className == "SystemStateChanged"
        assert defaultSystemStateChanged.isConform == True

        with self.assertRaises(SystemStateChanged):
            raise defaultSystemStateChanged
        with self.assertRaises(SystemStateEvent):
            raise defaultSystemStateChanged
        with self.assertRaises(SystemEvent):
            raise defaultSystemStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultSystemStateChanged
        with self.assertRaises(Event):
            raise defaultSystemStateChanged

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
                SystemStateChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStateChanged.to_dict()
        createdSystemStateChanged = SystemStateChanged.__init_from_dict__(validDict)
        assert isinstance(createdSystemStateChanged, SystemStateChanged)
        assert createdSystemStateChanged == self.systemStateChanged
        assert createdSystemStateChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStateChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStateChanged = SystemStateChanged.__init_from_json__(self.systemStateChanged.to_json())
        assert isinstance(createdSystemStateChanged, SystemStateChanged)
        assert createdSystemStateChanged == self.systemStateChanged

        with self.assertRaises(TypeError):
            SystemStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStateChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStateChanged = SystemStateChanged.__init_from_bytes__(self.systemStateChanged.to_bytes())
        assert isinstance(createdSystemStateChanged, SystemStateChanged)
        assert createdSystemStateChanged == self.systemStateChanged

        with self.assertRaises(TypeError):
            SystemStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStateChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStateChanged, attributeName, newValue)
            assert getattr(self.systemStateChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStateChanged, attributeName, badValue)
            assert getattr(self.systemStateChanged, attributeName) == newValue

            self.systemStateChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStateChanged, attributeName, newValue)
            self.systemStateChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStateChanged.check_attributes_conformity() == True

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
            value = getattr(self.systemStateChanged, attributeName)
            setattr(self.systemStateChanged, f"_{attributeName}", badValue)
            assert getattr(self.systemStateChanged, f"check_{attributeName}_conformity")() == False
            assert self.systemStateChanged.check_attributes_conformity() == False
            assert self.systemStateChanged.isConform == False
            assert str(self.systemStateChanged) == NOT_CONFORM_TEXT

            setattr(self.systemStateChanged, f"_{attributeName}", value)
            assert getattr(self.systemStateChanged, f"check_{attributeName}_conformity")() == True
            assert self.systemStateChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStateChanged.set_target_from_instance(source) == True
        assert self.systemStateChanged.targetId == 55
        assert self.systemStateChanged.targetClassUuid == source.uuid
        assert self.systemStateChanged.targetClassName == source.className
        assert self.systemStateChanged.targetClassId == 12
        assert self.systemStateChanged.targetClassCode == 0x120
        assert self.systemStateChanged.targetSystemName == source.systemName
        assert self.systemStateChanged.targetSystemMachine == source.systemMachine
        assert self.systemStateChanged.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemStateChanged.set_target_from_instance(badSource) == False
        assert self.systemStateChanged.targetId == 55

        source._systemName = 123
        assert self.systemStateChanged.set_target_from_instance(source) == False

        self.systemStateChanged.lock()
        assert self.systemStateChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemStateChanged.set_target_from_system(source) == True
        assert self.systemStateChanged.targetId == 55
        assert self.systemStateChanged.targetClassUuid == source.uuid
        assert self.systemStateChanged.targetClassName == source.className
        assert self.systemStateChanged.targetClassId == 12
        assert self.systemStateChanged.targetClassCode == 0x120
        assert self.systemStateChanged.targetSystemName == source.systemName
        assert self.systemStateChanged.targetSystemMachine == source.systemMachine
        assert self.systemStateChanged.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemStateChanged.set_target_from_system(badSource) == False
        assert self.systemStateChanged.targetId == 55

        source._systemName = 123
        assert self.systemStateChanged.set_target_from_system(source) == False

        self.systemStateChanged.lock()
        assert self.systemStateChanged.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStateChanged.update({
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
        assert self.systemStateChanged.stateName == "isActive"
        assert self.systemStateChanged.oldState == "old"
        assert self.systemStateChanged.newState == "new"
        assert self.systemStateChanged.targetSystemName == "new-computer"
        assert self.systemStateChanged.targetSystemMachine == "arm64"
        assert self.systemStateChanged.targetSystemComponentCount == 5
        assert self.systemStateChanged.targetId == 43
        assert self.systemStateChanged.targetClassUuid == "new-target-uuid"
        assert self.systemStateChanged.targetClassName == "NewTarget"
        assert self.systemStateChanged.targetClassId == 11
        assert self.systemStateChanged.targetClassCode == 257
        assert self.systemStateChanged.description == "updated"

        assert self.systemStateChanged.update({"unknownKey": 1}) == False
        assert self.systemStateChanged.update("not_a_dict") == False
        assert self.systemStateChanged.update({"readOnly": True}) == True
        assert self.systemStateChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStateChanged.to_dict()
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
        assert data["checksum"] == self.systemStateChanged.checksum
        assert "checksum" not in self.systemStateChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStateChanged(readOnly=False)
        assert target.from_dict(self.systemStateChanged.to_dict()) == True
        assert target == self.systemStateChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStateChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStateChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStateChanged)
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
        assert self.systemStateChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStateChanged.uuid == "restored-uuid"
        assert self.systemStateChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStateChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStateChanged.checksum
        assert self.systemStateChanged.restore_identity({}) == False
        assert self.systemStateChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStateChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStateChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStateChanged.clone()
            assert clone.uuid != self.systemStateChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStateChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStateChanged = self.build_systemStateChanged(readOnly=True)
        assert lockedSystemStateChanged.unlock() == True
        assert lockedSystemStateChanged.instanceVersion == 2
        assert lockedSystemStateChanged.unlock() == False
        assert lockedSystemStateChanged.instanceVersion == 2
