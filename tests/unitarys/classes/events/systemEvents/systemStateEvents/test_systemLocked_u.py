"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemLocked import *

class Test_systemLocked_u(unittest.TestCase):
    """
        testing class of the SystemLocked

            attribute:
                systemLocked: class to test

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

    def build_systemLocked(self, readOnly: bool = False):
        return SystemLocked(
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
            eventType="systemLocked",
            event="system locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLocked",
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
            self.systemLocked = self.build_systemLocked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemLocked, SystemLocked)
        assert isinstance(self.systemLocked, SystemStateChanged)
        assert isinstance(self.systemLocked, SystemStateEvent)
        assert isinstance(self.systemLocked, SystemEvent)
        assert isinstance(self.systemLocked, ClassStateEvent)
        assert isinstance(self.systemLocked, ClassEvent)
        assert isinstance(self.systemLocked, Event)
        assert isinstance(self.systemLocked, MainClass)
        assert isinstance(self.systemLocked, Exception)

        assert self.systemLocked.id == 1
        assert self.systemLocked.stateName == "readOnly"
        assert self.systemLocked.oldState == "False"
        assert self.systemLocked.newState == "True"
        assert self.systemLocked.targetSystemName == "office-computer"
        assert self.systemLocked.targetSystemMachine == "AMD64"
        assert self.systemLocked.targetSystemComponentCount == 4
        assert self.systemLocked.targetId == 42
        assert self.systemLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemLocked.targetClassName == "TestTarget"
        assert self.systemLocked.targetClassId == 10
        assert self.systemLocked.targetClassCode == 256
        assert self.systemLocked.eventType == "systemLocked"
        assert self.systemLocked.event == "system locked"
        assert self.systemLocked.classType == "SystemLocked"
        assert self.systemLocked.className == "SystemLocked"
        assert self.systemLocked.isConform == True

    def test_creation(self):
        defaultSystemLocked = SystemLocked()
        assert defaultSystemLocked.id == 0
        assert defaultSystemLocked.readOnly == True
        assert defaultSystemLocked.stateName == "readOnly"
        assert defaultSystemLocked.oldState == "False"
        assert defaultSystemLocked.newState == "True"
        assert defaultSystemLocked.targetSystemName == ""
        assert defaultSystemLocked.targetSystemMachine == ""
        assert defaultSystemLocked.targetSystemComponentCount == 0
        assert defaultSystemLocked.targetId == 0
        assert defaultSystemLocked.targetClassUuid == ""
        assert defaultSystemLocked.targetClassName == ""
        assert defaultSystemLocked.targetClassId == 0
        assert defaultSystemLocked.targetClassCode == 0
        assert defaultSystemLocked.eventType == "systemStateEvent"
        assert defaultSystemLocked.event == "system locked"
        assert defaultSystemLocked.eventCode == 0
        assert defaultSystemLocked.eventLevel == 0
        assert defaultSystemLocked.classType == "SystemLocked"
        assert defaultSystemLocked.className == "SystemLocked"
        assert defaultSystemLocked.isConform == True

        with self.assertRaises(SystemLocked):
            raise defaultSystemLocked
        with self.assertRaises(SystemStateChanged):
            raise defaultSystemLocked
        with self.assertRaises(SystemStateEvent):
            raise defaultSystemLocked
        with self.assertRaises(SystemEvent):
            raise defaultSystemLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemLocked
        with self.assertRaises(ClassEvent):
            raise defaultSystemLocked
        with self.assertRaises(Event):
            raise defaultSystemLocked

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
                SystemLocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemLocked.to_dict()
        createdSystemLocked = SystemLocked.__init_from_dict__(validDict)
        assert isinstance(createdSystemLocked, SystemLocked)
        assert createdSystemLocked == self.systemLocked
        assert createdSystemLocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemLocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemLocked = SystemLocked.__init_from_json__(self.systemLocked.to_json())
        assert isinstance(createdSystemLocked, SystemLocked)
        assert createdSystemLocked == self.systemLocked

        with self.assertRaises(TypeError):
            SystemLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemLocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemLocked = SystemLocked.__init_from_bytes__(self.systemLocked.to_bytes())
        assert isinstance(createdSystemLocked, SystemLocked)
        assert createdSystemLocked == self.systemLocked

        with self.assertRaises(TypeError):
            SystemLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemLocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemLocked, attributeName, newValue)
            assert getattr(self.systemLocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemLocked, attributeName, badValue)
            assert getattr(self.systemLocked, attributeName) == newValue

            self.systemLocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemLocked, attributeName, newValue)
            self.systemLocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemLocked.check_attributes_conformity() == True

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
            value = getattr(self.systemLocked, attributeName)
            setattr(self.systemLocked, f"_{attributeName}", badValue)
            assert getattr(self.systemLocked, f"check_{attributeName}_conformity")() == False
            assert self.systemLocked.check_attributes_conformity() == False
            assert self.systemLocked.isConform == False
            assert str(self.systemLocked) == NOT_CONFORM_TEXT

            setattr(self.systemLocked, f"_{attributeName}", value)
            assert getattr(self.systemLocked, f"check_{attributeName}_conformity")() == True
            assert self.systemLocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemLocked.set_target_from_instance(source) == True
        assert self.systemLocked.targetId == 55
        assert self.systemLocked.targetClassUuid == source.uuid
        assert self.systemLocked.targetClassName == source.className
        assert self.systemLocked.targetClassId == 12
        assert self.systemLocked.targetClassCode == 0x120
        assert self.systemLocked.targetSystemName == source.systemName
        assert self.systemLocked.targetSystemMachine == source.systemMachine
        assert self.systemLocked.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLocked.set_target_from_instance(badSource) == False
        assert self.systemLocked.targetId == 55

        source._systemName = 123
        assert self.systemLocked.set_target_from_instance(source) == False

        self.systemLocked.lock()
        assert self.systemLocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemLocked.set_target_from_system(source) == True
        assert self.systemLocked.targetId == 55
        assert self.systemLocked.targetClassUuid == source.uuid
        assert self.systemLocked.targetClassName == source.className
        assert self.systemLocked.targetClassId == 12
        assert self.systemLocked.targetClassCode == 0x120
        assert self.systemLocked.targetSystemName == source.systemName
        assert self.systemLocked.targetSystemMachine == source.systemMachine
        assert self.systemLocked.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLocked.set_target_from_system(badSource) == False
        assert self.systemLocked.targetId == 55

        source._systemName = 123
        assert self.systemLocked.set_target_from_system(source) == False

        self.systemLocked.lock()
        assert self.systemLocked.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemLocked.update({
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
        assert self.systemLocked.stateName == "isActive"
        assert self.systemLocked.oldState == "old"
        assert self.systemLocked.newState == "new"
        assert self.systemLocked.targetSystemName == "new-computer"
        assert self.systemLocked.targetSystemMachine == "arm64"
        assert self.systemLocked.targetSystemComponentCount == 5
        assert self.systemLocked.targetId == 43
        assert self.systemLocked.targetClassUuid == "new-target-uuid"
        assert self.systemLocked.targetClassName == "NewTarget"
        assert self.systemLocked.targetClassId == 11
        assert self.systemLocked.targetClassCode == 257
        assert self.systemLocked.description == "updated"

        assert self.systemLocked.update({"unknownKey": 1}) == False
        assert self.systemLocked.update("not_a_dict") == False
        assert self.systemLocked.update({"readOnly": True}) == True
        assert self.systemLocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemLocked.to_dict()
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
        assert data["checksum"] == self.systemLocked.checksum
        assert "checksum" not in self.systemLocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemLocked(readOnly=False)
        assert target.from_dict(self.systemLocked.to_dict()) == True
        assert target == self.systemLocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemLocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemLocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemLocked)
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
        assert self.systemLocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemLocked.uuid == "restored-uuid"
        assert self.systemLocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemLocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemLocked.checksum
        assert self.systemLocked.restore_identity({}) == False
        assert self.systemLocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemLocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemLocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemLocked.clone()
            assert clone.uuid != self.systemLocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemLocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemLocked = self.build_systemLocked(readOnly=True)
        assert lockedSystemLocked.unlock() == True
        assert lockedSystemLocked.instanceVersion == 2
        assert lockedSystemLocked.unlock() == False
        assert lockedSystemLocked.instanceVersion == 2
