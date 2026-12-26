"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemActivated import *

class Test_systemActivated_u(unittest.TestCase):
    """
        testing class of the SystemActivated

            attribute:
                systemActivated: class to test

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

    def build_systemActivated(self, readOnly: bool = False):
        return SystemActivated(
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
            eventType="systemActivated",
            event="system activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemActivated",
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
            self.systemActivated = self.build_systemActivated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemActivated, SystemActivated)
        assert isinstance(self.systemActivated, SystemStateChanged)
        assert isinstance(self.systemActivated, SystemStateEvent)
        assert isinstance(self.systemActivated, SystemEvent)
        assert isinstance(self.systemActivated, ClassStateEvent)
        assert isinstance(self.systemActivated, ClassEvent)
        assert isinstance(self.systemActivated, Event)
        assert isinstance(self.systemActivated, MainClass)
        assert isinstance(self.systemActivated, Exception)

        assert self.systemActivated.id == 1
        assert self.systemActivated.stateName == "readOnly"
        assert self.systemActivated.oldState == "False"
        assert self.systemActivated.newState == "True"
        assert self.systemActivated.targetSystemName == "office-computer"
        assert self.systemActivated.targetSystemMachine == "AMD64"
        assert self.systemActivated.targetSystemComponentCount == 4
        assert self.systemActivated.targetId == 42
        assert self.systemActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemActivated.targetClassName == "TestTarget"
        assert self.systemActivated.targetClassId == 10
        assert self.systemActivated.targetClassCode == 256
        assert self.systemActivated.eventType == "systemActivated"
        assert self.systemActivated.event == "system activated"
        assert self.systemActivated.classType == "SystemActivated"
        assert self.systemActivated.className == "SystemActivated"
        assert self.systemActivated.isConform == True

    def test_creation(self):
        defaultSystemActivated = SystemActivated()
        assert defaultSystemActivated.id == 0
        assert defaultSystemActivated.readOnly == True
        assert defaultSystemActivated.stateName == "isActive"
        assert defaultSystemActivated.oldState == "False"
        assert defaultSystemActivated.newState == "True"
        assert defaultSystemActivated.targetSystemName == ""
        assert defaultSystemActivated.targetSystemMachine == ""
        assert defaultSystemActivated.targetSystemComponentCount == 0
        assert defaultSystemActivated.targetId == 0
        assert defaultSystemActivated.targetClassUuid == ""
        assert defaultSystemActivated.targetClassName == ""
        assert defaultSystemActivated.targetClassId == 0
        assert defaultSystemActivated.targetClassCode == 0
        assert defaultSystemActivated.eventType == "systemStateEvent"
        assert defaultSystemActivated.event == "system activated"
        assert defaultSystemActivated.eventCode == 0
        assert defaultSystemActivated.eventLevel == 0
        assert defaultSystemActivated.classType == "SystemActivated"
        assert defaultSystemActivated.className == "SystemActivated"
        assert defaultSystemActivated.isConform == True

        with self.assertRaises(SystemActivated):
            raise defaultSystemActivated
        with self.assertRaises(SystemStateChanged):
            raise defaultSystemActivated
        with self.assertRaises(SystemStateEvent):
            raise defaultSystemActivated
        with self.assertRaises(SystemEvent):
            raise defaultSystemActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemActivated
        with self.assertRaises(ClassEvent):
            raise defaultSystemActivated
        with self.assertRaises(Event):
            raise defaultSystemActivated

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
                SystemActivated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemActivated.to_dict()
        createdSystemActivated = SystemActivated.__init_from_dict__(validDict)
        assert isinstance(createdSystemActivated, SystemActivated)
        assert createdSystemActivated == self.systemActivated
        assert createdSystemActivated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemActivated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemActivated = SystemActivated.__init_from_json__(self.systemActivated.to_json())
        assert isinstance(createdSystemActivated, SystemActivated)
        assert createdSystemActivated == self.systemActivated

        with self.assertRaises(TypeError):
            SystemActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemActivated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemActivated = SystemActivated.__init_from_bytes__(self.systemActivated.to_bytes())
        assert isinstance(createdSystemActivated, SystemActivated)
        assert createdSystemActivated == self.systemActivated

        with self.assertRaises(TypeError):
            SystemActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemActivated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemActivated, attributeName, newValue)
            assert getattr(self.systemActivated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemActivated, attributeName, badValue)
            assert getattr(self.systemActivated, attributeName) == newValue

            self.systemActivated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemActivated, attributeName, newValue)
            self.systemActivated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemActivated.check_attributes_conformity() == True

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
            value = getattr(self.systemActivated, attributeName)
            setattr(self.systemActivated, f"_{attributeName}", badValue)
            assert getattr(self.systemActivated, f"check_{attributeName}_conformity")() == False
            assert self.systemActivated.check_attributes_conformity() == False
            assert self.systemActivated.isConform == False
            assert str(self.systemActivated) == NOT_CONFORM_TEXT

            setattr(self.systemActivated, f"_{attributeName}", value)
            assert getattr(self.systemActivated, f"check_{attributeName}_conformity")() == True
            assert self.systemActivated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemActivated.set_target_from_instance(source) == True
        assert self.systemActivated.targetId == 55
        assert self.systemActivated.targetClassUuid == source.uuid
        assert self.systemActivated.targetClassName == source.className
        assert self.systemActivated.targetClassId == 12
        assert self.systemActivated.targetClassCode == 0x120
        assert self.systemActivated.targetSystemName == source.systemName
        assert self.systemActivated.targetSystemMachine == source.systemMachine
        assert self.systemActivated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemActivated.set_target_from_instance(badSource) == False
        assert self.systemActivated.targetId == 55

        source._systemName = 123
        assert self.systemActivated.set_target_from_instance(source) == False

        self.systemActivated.lock()
        assert self.systemActivated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemActivated.set_target_from_system(source) == True
        assert self.systemActivated.targetId == 55
        assert self.systemActivated.targetClassUuid == source.uuid
        assert self.systemActivated.targetClassName == source.className
        assert self.systemActivated.targetClassId == 12
        assert self.systemActivated.targetClassCode == 0x120
        assert self.systemActivated.targetSystemName == source.systemName
        assert self.systemActivated.targetSystemMachine == source.systemMachine
        assert self.systemActivated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemActivated.set_target_from_system(badSource) == False
        assert self.systemActivated.targetId == 55

        source._systemName = 123
        assert self.systemActivated.set_target_from_system(source) == False

        self.systemActivated.lock()
        assert self.systemActivated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemActivated.update({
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
        assert self.systemActivated.stateName == "isActive"
        assert self.systemActivated.oldState == "old"
        assert self.systemActivated.newState == "new"
        assert self.systemActivated.targetSystemName == "new-computer"
        assert self.systemActivated.targetSystemMachine == "arm64"
        assert self.systemActivated.targetSystemComponentCount == 5
        assert self.systemActivated.targetId == 43
        assert self.systemActivated.targetClassUuid == "new-target-uuid"
        assert self.systemActivated.targetClassName == "NewTarget"
        assert self.systemActivated.targetClassId == 11
        assert self.systemActivated.targetClassCode == 257
        assert self.systemActivated.description == "updated"

        assert self.systemActivated.update({"unknownKey": 1}) == False
        assert self.systemActivated.update("not_a_dict") == False
        assert self.systemActivated.update({"readOnly": True}) == True
        assert self.systemActivated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemActivated.to_dict()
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
        assert data["checksum"] == self.systemActivated.checksum
        assert "checksum" not in self.systemActivated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemActivated(readOnly=False)
        assert target.from_dict(self.systemActivated.to_dict()) == True
        assert target == self.systemActivated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemActivated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemActivated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemActivated)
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
        assert self.systemActivated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemActivated.uuid == "restored-uuid"
        assert self.systemActivated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemActivated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemActivated.checksum
        assert self.systemActivated.restore_identity({}) == False
        assert self.systemActivated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemActivated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemActivated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemActivated.clone()
            assert clone.uuid != self.systemActivated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemActivated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemActivated = self.build_systemActivated(readOnly=True)
        assert lockedSystemActivated.unlock() == True
        assert lockedSystemActivated.instanceVersion == 2
        assert lockedSystemActivated.unlock() == False
        assert lockedSystemActivated.instanceVersion == 2
