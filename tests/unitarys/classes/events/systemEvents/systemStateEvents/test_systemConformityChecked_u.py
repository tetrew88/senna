"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemConformityChecked import *

class Test_systemConformityChecked_u(unittest.TestCase):
    """
        testing class of the SystemConformityChecked

            attribute:
                systemConformityChecked: class to test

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

    def build_systemConformityChecked(self, readOnly: bool = False):
        return SystemConformityChecked(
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
            eventType="systemConformityChecked",
            event="system conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemConformityChecked",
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
            self.systemConformityChecked = self.build_systemConformityChecked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemConformityChecked, SystemConformityChecked)
        assert isinstance(self.systemConformityChecked, SystemStateChanged)
        assert isinstance(self.systemConformityChecked, SystemStateEvent)
        assert isinstance(self.systemConformityChecked, SystemEvent)
        assert isinstance(self.systemConformityChecked, ClassStateEvent)
        assert isinstance(self.systemConformityChecked, ClassEvent)
        assert isinstance(self.systemConformityChecked, Event)
        assert isinstance(self.systemConformityChecked, MainClass)
        assert isinstance(self.systemConformityChecked, Exception)

        assert self.systemConformityChecked.id == 1
        assert self.systemConformityChecked.stateName == "readOnly"
        assert self.systemConformityChecked.oldState == "False"
        assert self.systemConformityChecked.newState == "True"
        assert self.systemConformityChecked.targetSystemName == "office-computer"
        assert self.systemConformityChecked.targetSystemMachine == "AMD64"
        assert self.systemConformityChecked.targetSystemComponentCount == 4
        assert self.systemConformityChecked.targetId == 42
        assert self.systemConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemConformityChecked.targetClassName == "TestTarget"
        assert self.systemConformityChecked.targetClassId == 10
        assert self.systemConformityChecked.targetClassCode == 256
        assert self.systemConformityChecked.eventType == "systemConformityChecked"
        assert self.systemConformityChecked.event == "system conformity checked"
        assert self.systemConformityChecked.classType == "SystemConformityChecked"
        assert self.systemConformityChecked.className == "SystemConformityChecked"
        assert self.systemConformityChecked.isConform == True

    def test_creation(self):
        defaultSystemConformityChecked = SystemConformityChecked()
        assert defaultSystemConformityChecked.id == 0
        assert defaultSystemConformityChecked.readOnly == True
        assert defaultSystemConformityChecked.stateName == "isConform"
        assert defaultSystemConformityChecked.oldState == "False"
        assert defaultSystemConformityChecked.newState == "True"
        assert defaultSystemConformityChecked.targetSystemName == ""
        assert defaultSystemConformityChecked.targetSystemMachine == ""
        assert defaultSystemConformityChecked.targetSystemComponentCount == 0
        assert defaultSystemConformityChecked.targetId == 0
        assert defaultSystemConformityChecked.targetClassUuid == ""
        assert defaultSystemConformityChecked.targetClassName == ""
        assert defaultSystemConformityChecked.targetClassId == 0
        assert defaultSystemConformityChecked.targetClassCode == 0
        assert defaultSystemConformityChecked.eventType == "systemStateEvent"
        assert defaultSystemConformityChecked.event == "system conformity checked"
        assert defaultSystemConformityChecked.eventCode == 0
        assert defaultSystemConformityChecked.eventLevel == 0
        assert defaultSystemConformityChecked.classType == "SystemConformityChecked"
        assert defaultSystemConformityChecked.className == "SystemConformityChecked"
        assert defaultSystemConformityChecked.isConform == True

        with self.assertRaises(SystemConformityChecked):
            raise defaultSystemConformityChecked
        with self.assertRaises(SystemStateChanged):
            raise defaultSystemConformityChecked
        with self.assertRaises(SystemStateEvent):
            raise defaultSystemConformityChecked
        with self.assertRaises(SystemEvent):
            raise defaultSystemConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemConformityChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemConformityChecked
        with self.assertRaises(Event):
            raise defaultSystemConformityChecked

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
                SystemConformityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemConformityChecked.to_dict()
        createdSystemConformityChecked = SystemConformityChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemConformityChecked, SystemConformityChecked)
        assert createdSystemConformityChecked == self.systemConformityChecked
        assert createdSystemConformityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemConformityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemConformityChecked = SystemConformityChecked.__init_from_json__(self.systemConformityChecked.to_json())
        assert isinstance(createdSystemConformityChecked, SystemConformityChecked)
        assert createdSystemConformityChecked == self.systemConformityChecked

        with self.assertRaises(TypeError):
            SystemConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemConformityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemConformityChecked = SystemConformityChecked.__init_from_bytes__(self.systemConformityChecked.to_bytes())
        assert isinstance(createdSystemConformityChecked, SystemConformityChecked)
        assert createdSystemConformityChecked == self.systemConformityChecked

        with self.assertRaises(TypeError):
            SystemConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemConformityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemConformityChecked, attributeName, newValue)
            assert getattr(self.systemConformityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemConformityChecked, attributeName, badValue)
            assert getattr(self.systemConformityChecked, attributeName) == newValue

            self.systemConformityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemConformityChecked, attributeName, newValue)
            self.systemConformityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemConformityChecked.check_attributes_conformity() == True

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
            value = getattr(self.systemConformityChecked, attributeName)
            setattr(self.systemConformityChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemConformityChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemConformityChecked.check_attributes_conformity() == False
            assert self.systemConformityChecked.isConform == False
            assert str(self.systemConformityChecked) == NOT_CONFORM_TEXT

            setattr(self.systemConformityChecked, f"_{attributeName}", value)
            assert getattr(self.systemConformityChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemConformityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemConformityChecked.set_target_from_instance(source) == True
        assert self.systemConformityChecked.targetId == 55
        assert self.systemConformityChecked.targetClassUuid == source.uuid
        assert self.systemConformityChecked.targetClassName == source.className
        assert self.systemConformityChecked.targetClassId == 12
        assert self.systemConformityChecked.targetClassCode == 0x120
        assert self.systemConformityChecked.targetSystemName == source.systemName
        assert self.systemConformityChecked.targetSystemMachine == source.systemMachine
        assert self.systemConformityChecked.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemConformityChecked.set_target_from_instance(badSource) == False
        assert self.systemConformityChecked.targetId == 55

        source._systemName = 123
        assert self.systemConformityChecked.set_target_from_instance(source) == False

        self.systemConformityChecked.lock()
        assert self.systemConformityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemConformityChecked.set_target_from_system(source) == True
        assert self.systemConformityChecked.targetId == 55
        assert self.systemConformityChecked.targetClassUuid == source.uuid
        assert self.systemConformityChecked.targetClassName == source.className
        assert self.systemConformityChecked.targetClassId == 12
        assert self.systemConformityChecked.targetClassCode == 0x120
        assert self.systemConformityChecked.targetSystemName == source.systemName
        assert self.systemConformityChecked.targetSystemMachine == source.systemMachine
        assert self.systemConformityChecked.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemConformityChecked.set_target_from_system(badSource) == False
        assert self.systemConformityChecked.targetId == 55

        source._systemName = 123
        assert self.systemConformityChecked.set_target_from_system(source) == False

        self.systemConformityChecked.lock()
        assert self.systemConformityChecked.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemConformityChecked.update({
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
        assert self.systemConformityChecked.stateName == "isActive"
        assert self.systemConformityChecked.oldState == "old"
        assert self.systemConformityChecked.newState == "new"
        assert self.systemConformityChecked.targetSystemName == "new-computer"
        assert self.systemConformityChecked.targetSystemMachine == "arm64"
        assert self.systemConformityChecked.targetSystemComponentCount == 5
        assert self.systemConformityChecked.targetId == 43
        assert self.systemConformityChecked.targetClassUuid == "new-target-uuid"
        assert self.systemConformityChecked.targetClassName == "NewTarget"
        assert self.systemConformityChecked.targetClassId == 11
        assert self.systemConformityChecked.targetClassCode == 257
        assert self.systemConformityChecked.description == "updated"

        assert self.systemConformityChecked.update({"unknownKey": 1}) == False
        assert self.systemConformityChecked.update("not_a_dict") == False
        assert self.systemConformityChecked.update({"readOnly": True}) == True
        assert self.systemConformityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemConformityChecked.to_dict()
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
        assert data["checksum"] == self.systemConformityChecked.checksum
        assert "checksum" not in self.systemConformityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemConformityChecked(readOnly=False)
        assert target.from_dict(self.systemConformityChecked.to_dict()) == True
        assert target == self.systemConformityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemConformityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemConformityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemConformityChecked)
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
        assert self.systemConformityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemConformityChecked.uuid == "restored-uuid"
        assert self.systemConformityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemConformityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemConformityChecked.checksum
        assert self.systemConformityChecked.restore_identity({}) == False
        assert self.systemConformityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemConformityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemConformityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemConformityChecked.clone()
            assert clone.uuid != self.systemConformityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemConformityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemConformityChecked = self.build_systemConformityChecked(readOnly=True)
        assert lockedSystemConformityChecked.unlock() == True
        assert lockedSystemConformityChecked.instanceVersion == 2
        assert lockedSystemConformityChecked.unlock() == False
        assert lockedSystemConformityChecked.instanceVersion == 2
