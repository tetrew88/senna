"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemPriorityChanged import *

class Test_systemPriorityChanged_u(unittest.TestCase):
    """
        testing class of the SystemPriorityChanged

            attribute:
                systemPriorityChanged: class to test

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

    def build_systemPriorityChanged(self, readOnly: bool = False):
        return SystemPriorityChanged(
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
            eventType="systemPriorityChanged",
            event="system priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemPriorityChanged",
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
            self.systemPriorityChanged = self.build_systemPriorityChanged()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemPriorityChanged, SystemPriorityChanged)
        assert isinstance(self.systemPriorityChanged, SystemStateChanged)
        assert isinstance(self.systemPriorityChanged, SystemStateEvent)
        assert isinstance(self.systemPriorityChanged, SystemEvent)
        assert isinstance(self.systemPriorityChanged, ClassStateEvent)
        assert isinstance(self.systemPriorityChanged, ClassEvent)
        assert isinstance(self.systemPriorityChanged, Event)
        assert isinstance(self.systemPriorityChanged, MainClass)
        assert isinstance(self.systemPriorityChanged, Exception)

        assert self.systemPriorityChanged.id == 1
        assert self.systemPriorityChanged.stateName == "readOnly"
        assert self.systemPriorityChanged.oldState == "False"
        assert self.systemPriorityChanged.newState == "True"
        assert self.systemPriorityChanged.targetSystemName == "office-computer"
        assert self.systemPriorityChanged.targetSystemMachine == "AMD64"
        assert self.systemPriorityChanged.targetSystemComponentCount == 4
        assert self.systemPriorityChanged.targetId == 42
        assert self.systemPriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.systemPriorityChanged.targetClassName == "TestTarget"
        assert self.systemPriorityChanged.targetClassId == 10
        assert self.systemPriorityChanged.targetClassCode == 256
        assert self.systemPriorityChanged.eventType == "systemPriorityChanged"
        assert self.systemPriorityChanged.event == "system priority changed"
        assert self.systemPriorityChanged.classType == "SystemPriorityChanged"
        assert self.systemPriorityChanged.className == "SystemPriorityChanged"
        assert self.systemPriorityChanged.isConform == True

    def test_creation(self):
        defaultSystemPriorityChanged = SystemPriorityChanged()
        assert defaultSystemPriorityChanged.id == 0
        assert defaultSystemPriorityChanged.readOnly == True
        assert defaultSystemPriorityChanged.stateName == "priority"
        assert defaultSystemPriorityChanged.oldState == "0"
        assert defaultSystemPriorityChanged.newState == "1"
        assert defaultSystemPriorityChanged.targetSystemName == ""
        assert defaultSystemPriorityChanged.targetSystemMachine == ""
        assert defaultSystemPriorityChanged.targetSystemComponentCount == 0
        assert defaultSystemPriorityChanged.targetId == 0
        assert defaultSystemPriorityChanged.targetClassUuid == ""
        assert defaultSystemPriorityChanged.targetClassName == ""
        assert defaultSystemPriorityChanged.targetClassId == 0
        assert defaultSystemPriorityChanged.targetClassCode == 0
        assert defaultSystemPriorityChanged.eventType == "systemStateEvent"
        assert defaultSystemPriorityChanged.event == "system priority changed"
        assert defaultSystemPriorityChanged.eventCode == 0
        assert defaultSystemPriorityChanged.eventLevel == 0
        assert defaultSystemPriorityChanged.classType == "SystemPriorityChanged"
        assert defaultSystemPriorityChanged.className == "SystemPriorityChanged"
        assert defaultSystemPriorityChanged.isConform == True

        with self.assertRaises(SystemPriorityChanged):
            raise defaultSystemPriorityChanged
        with self.assertRaises(SystemStateChanged):
            raise defaultSystemPriorityChanged
        with self.assertRaises(SystemStateEvent):
            raise defaultSystemPriorityChanged
        with self.assertRaises(SystemEvent):
            raise defaultSystemPriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemPriorityChanged
        with self.assertRaises(ClassEvent):
            raise defaultSystemPriorityChanged
        with self.assertRaises(Event):
            raise defaultSystemPriorityChanged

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
                SystemPriorityChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemPriorityChanged.to_dict()
        createdSystemPriorityChanged = SystemPriorityChanged.__init_from_dict__(validDict)
        assert isinstance(createdSystemPriorityChanged, SystemPriorityChanged)
        assert createdSystemPriorityChanged == self.systemPriorityChanged
        assert createdSystemPriorityChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemPriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemPriorityChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemPriorityChanged = SystemPriorityChanged.__init_from_json__(self.systemPriorityChanged.to_json())
        assert isinstance(createdSystemPriorityChanged, SystemPriorityChanged)
        assert createdSystemPriorityChanged == self.systemPriorityChanged

        with self.assertRaises(TypeError):
            SystemPriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemPriorityChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemPriorityChanged = SystemPriorityChanged.__init_from_bytes__(self.systemPriorityChanged.to_bytes())
        assert isinstance(createdSystemPriorityChanged, SystemPriorityChanged)
        assert createdSystemPriorityChanged == self.systemPriorityChanged

        with self.assertRaises(TypeError):
            SystemPriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemPriorityChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemPriorityChanged, attributeName, newValue)
            assert getattr(self.systemPriorityChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemPriorityChanged, attributeName, badValue)
            assert getattr(self.systemPriorityChanged, attributeName) == newValue

            self.systemPriorityChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemPriorityChanged, attributeName, newValue)
            self.systemPriorityChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemPriorityChanged.check_attributes_conformity() == True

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
            value = getattr(self.systemPriorityChanged, attributeName)
            setattr(self.systemPriorityChanged, f"_{attributeName}", badValue)
            assert getattr(self.systemPriorityChanged, f"check_{attributeName}_conformity")() == False
            assert self.systemPriorityChanged.check_attributes_conformity() == False
            assert self.systemPriorityChanged.isConform == False
            assert str(self.systemPriorityChanged) == NOT_CONFORM_TEXT

            setattr(self.systemPriorityChanged, f"_{attributeName}", value)
            assert getattr(self.systemPriorityChanged, f"check_{attributeName}_conformity")() == True
            assert self.systemPriorityChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemPriorityChanged.set_target_from_instance(source) == True
        assert self.systemPriorityChanged.targetId == 55
        assert self.systemPriorityChanged.targetClassUuid == source.uuid
        assert self.systemPriorityChanged.targetClassName == source.className
        assert self.systemPriorityChanged.targetClassId == 12
        assert self.systemPriorityChanged.targetClassCode == 0x120
        assert self.systemPriorityChanged.targetSystemName == source.systemName
        assert self.systemPriorityChanged.targetSystemMachine == source.systemMachine
        assert self.systemPriorityChanged.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemPriorityChanged.set_target_from_instance(badSource) == False
        assert self.systemPriorityChanged.targetId == 55

        source._systemName = 123
        assert self.systemPriorityChanged.set_target_from_instance(source) == False

        self.systemPriorityChanged.lock()
        assert self.systemPriorityChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemPriorityChanged.set_target_from_system(source) == True
        assert self.systemPriorityChanged.targetId == 55
        assert self.systemPriorityChanged.targetClassUuid == source.uuid
        assert self.systemPriorityChanged.targetClassName == source.className
        assert self.systemPriorityChanged.targetClassId == 12
        assert self.systemPriorityChanged.targetClassCode == 0x120
        assert self.systemPriorityChanged.targetSystemName == source.systemName
        assert self.systemPriorityChanged.targetSystemMachine == source.systemMachine
        assert self.systemPriorityChanged.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemPriorityChanged.set_target_from_system(badSource) == False
        assert self.systemPriorityChanged.targetId == 55

        source._systemName = 123
        assert self.systemPriorityChanged.set_target_from_system(source) == False

        self.systemPriorityChanged.lock()
        assert self.systemPriorityChanged.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemPriorityChanged.update({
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
        assert self.systemPriorityChanged.stateName == "isActive"
        assert self.systemPriorityChanged.oldState == "old"
        assert self.systemPriorityChanged.newState == "new"
        assert self.systemPriorityChanged.targetSystemName == "new-computer"
        assert self.systemPriorityChanged.targetSystemMachine == "arm64"
        assert self.systemPriorityChanged.targetSystemComponentCount == 5
        assert self.systemPriorityChanged.targetId == 43
        assert self.systemPriorityChanged.targetClassUuid == "new-target-uuid"
        assert self.systemPriorityChanged.targetClassName == "NewTarget"
        assert self.systemPriorityChanged.targetClassId == 11
        assert self.systemPriorityChanged.targetClassCode == 257
        assert self.systemPriorityChanged.description == "updated"

        assert self.systemPriorityChanged.update({"unknownKey": 1}) == False
        assert self.systemPriorityChanged.update("not_a_dict") == False
        assert self.systemPriorityChanged.update({"readOnly": True}) == True
        assert self.systemPriorityChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemPriorityChanged.to_dict()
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
        assert data["checksum"] == self.systemPriorityChanged.checksum
        assert "checksum" not in self.systemPriorityChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemPriorityChanged(readOnly=False)
        assert target.from_dict(self.systemPriorityChanged.to_dict()) == True
        assert target == self.systemPriorityChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemPriorityChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemPriorityChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemPriorityChanged)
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
        assert self.systemPriorityChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemPriorityChanged.uuid == "restored-uuid"
        assert self.systemPriorityChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemPriorityChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemPriorityChanged.checksum
        assert self.systemPriorityChanged.restore_identity({}) == False
        assert self.systemPriorityChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemPriorityChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemPriorityChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemPriorityChanged.clone()
            assert clone.uuid != self.systemPriorityChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemPriorityChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemPriorityChanged = self.build_systemPriorityChanged(readOnly=True)
        assert lockedSystemPriorityChanged.unlock() == True
        assert lockedSystemPriorityChanged.instanceVersion == 2
        assert lockedSystemPriorityChanged.unlock() == False
        assert lockedSystemPriorityChanged.instanceVersion == 2
