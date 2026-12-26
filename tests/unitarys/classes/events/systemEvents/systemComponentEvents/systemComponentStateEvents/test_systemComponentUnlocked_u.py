"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentUnlocked import *

class Test_systemComponentUnlocked_u(unittest.TestCase):
    """
        testing class of the SystemComponentUnlocked

            attribute:
                systemComponentUnlocked: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemComponentUnlocked(self, readOnly: bool = False):
        return SystemComponentUnlocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentUnlocked",
            event="system component unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentUnlocked",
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
            self.systemComponentUnlocked = self.build_systemComponentUnlocked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentUnlocked, SystemComponentUnlocked)
        assert isinstance(self.systemComponentUnlocked, SystemComponentStateChanged)
        assert isinstance(self.systemComponentUnlocked, SystemComponentStateEvent)
        assert isinstance(self.systemComponentUnlocked, SystemComponentEvent)
        assert isinstance(self.systemComponentUnlocked, ClassStateEvent)
        assert isinstance(self.systemComponentUnlocked, ClassEvent)
        assert isinstance(self.systemComponentUnlocked, Event)
        assert isinstance(self.systemComponentUnlocked, MainClass)
        assert isinstance(self.systemComponentUnlocked, Exception)

        assert self.systemComponentUnlocked.id == 1
        assert self.systemComponentUnlocked.stateName == "readOnly"
        assert self.systemComponentUnlocked.oldState == "False"
        assert self.systemComponentUnlocked.newState == "True"
        assert self.systemComponentUnlocked.targetComponentName == "test component"
        assert self.systemComponentUnlocked.targetComponentType == "graphicCard"
        assert self.systemComponentUnlocked.targetSystemId == 7
        assert self.systemComponentUnlocked.targetId == 42
        assert self.systemComponentUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentUnlocked.targetClassName == "TestTarget"
        assert self.systemComponentUnlocked.targetClassId == 10
        assert self.systemComponentUnlocked.targetClassCode == 256
        assert self.systemComponentUnlocked.eventType == "systemComponentUnlocked"
        assert self.systemComponentUnlocked.event == "system component unlocked"
        assert self.systemComponentUnlocked.classType == "SystemComponentUnlocked"
        assert self.systemComponentUnlocked.className == "SystemComponentUnlocked"
        assert self.systemComponentUnlocked.isConform == True

    def test_creation(self):
        defaultSystemComponentUnlocked = SystemComponentUnlocked()
        assert defaultSystemComponentUnlocked.id == 0
        assert defaultSystemComponentUnlocked.readOnly == True
        assert defaultSystemComponentUnlocked.stateName == "readOnly"
        assert defaultSystemComponentUnlocked.oldState == "True"
        assert defaultSystemComponentUnlocked.newState == "False"
        assert defaultSystemComponentUnlocked.targetComponentName == ""
        assert defaultSystemComponentUnlocked.targetComponentType == ""
        assert defaultSystemComponentUnlocked.targetSystemId == 0
        assert defaultSystemComponentUnlocked.targetId == 0
        assert defaultSystemComponentUnlocked.targetClassUuid == ""
        assert defaultSystemComponentUnlocked.targetClassName == ""
        assert defaultSystemComponentUnlocked.targetClassId == 0
        assert defaultSystemComponentUnlocked.targetClassCode == 0
        assert defaultSystemComponentUnlocked.eventType == "systemComponentStateEvent"
        assert defaultSystemComponentUnlocked.event == "system component unlocked"
        assert defaultSystemComponentUnlocked.eventCode == 0
        assert defaultSystemComponentUnlocked.eventLevel == 0
        assert defaultSystemComponentUnlocked.classType == "SystemComponentUnlocked"
        assert defaultSystemComponentUnlocked.className == "SystemComponentUnlocked"
        assert defaultSystemComponentUnlocked.isConform == True

        with self.assertRaises(SystemComponentUnlocked):
            raise defaultSystemComponentUnlocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemComponentUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemComponentUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentUnlocked
        with self.assertRaises(Event):
            raise defaultSystemComponentUnlocked

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                SystemComponentUnlocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentUnlocked.to_dict()
        createdSystemComponentUnlocked = SystemComponentUnlocked.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentUnlocked, SystemComponentUnlocked)
        assert createdSystemComponentUnlocked == self.systemComponentUnlocked
        assert createdSystemComponentUnlocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnlocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentUnlocked = SystemComponentUnlocked.__init_from_json__(self.systemComponentUnlocked.to_json())
        assert isinstance(createdSystemComponentUnlocked, SystemComponentUnlocked)
        assert createdSystemComponentUnlocked == self.systemComponentUnlocked

        with self.assertRaises(TypeError):
            SystemComponentUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnlocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentUnlocked = SystemComponentUnlocked.__init_from_bytes__(self.systemComponentUnlocked.to_bytes())
        assert isinstance(createdSystemComponentUnlocked, SystemComponentUnlocked)
        assert createdSystemComponentUnlocked == self.systemComponentUnlocked

        with self.assertRaises(TypeError):
            SystemComponentUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnlocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentUnlocked, attributeName, newValue)
            assert getattr(self.systemComponentUnlocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentUnlocked, attributeName, badValue)
            assert getattr(self.systemComponentUnlocked, attributeName) == newValue

            self.systemComponentUnlocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentUnlocked, attributeName, newValue)
            self.systemComponentUnlocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentUnlocked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentUnlocked, attributeName)
            setattr(self.systemComponentUnlocked, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentUnlocked, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentUnlocked.check_attributes_conformity() == False
            assert self.systemComponentUnlocked.isConform == False
            assert str(self.systemComponentUnlocked) == NOT_CONFORM_TEXT

            setattr(self.systemComponentUnlocked, f"_{attributeName}", value)
            assert getattr(self.systemComponentUnlocked, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentUnlocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentUnlocked.set_target_from_instance(source) == True
        assert self.systemComponentUnlocked.targetId == 55
        assert self.systemComponentUnlocked.targetClassUuid == source.uuid
        assert self.systemComponentUnlocked.targetClassName == source.className
        assert self.systemComponentUnlocked.targetClassId == 12
        assert self.systemComponentUnlocked.targetClassCode == 0x120
        assert self.systemComponentUnlocked.targetComponentName == source.componentName
        assert self.systemComponentUnlocked.targetComponentType == source.componentType
        assert self.systemComponentUnlocked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentUnlocked.set_target_from_instance(badSource) == False
        assert self.systemComponentUnlocked.targetId == 55

        source._componentName = 123
        assert self.systemComponentUnlocked.set_target_from_instance(source) == False

        self.systemComponentUnlocked.lock()
        assert self.systemComponentUnlocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentUnlocked.set_target_from_component(source) == True
        assert self.systemComponentUnlocked.targetId == 55
        assert self.systemComponentUnlocked.targetClassUuid == source.uuid
        assert self.systemComponentUnlocked.targetClassName == source.className
        assert self.systemComponentUnlocked.targetClassId == 12
        assert self.systemComponentUnlocked.targetClassCode == 0x120
        assert self.systemComponentUnlocked.targetComponentName == source.componentName
        assert self.systemComponentUnlocked.targetComponentType == source.componentType
        assert self.systemComponentUnlocked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentUnlocked.set_target_from_component(badSource) == False
        assert self.systemComponentUnlocked.targetId == 55

        source._componentName = 123
        assert self.systemComponentUnlocked.set_target_from_component(source) == False

        self.systemComponentUnlocked.lock()
        assert self.systemComponentUnlocked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentUnlocked.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.systemComponentUnlocked.stateName == "isActive"
        assert self.systemComponentUnlocked.oldState == "old"
        assert self.systemComponentUnlocked.newState == "new"
        assert self.systemComponentUnlocked.targetComponentName == "new component"
        assert self.systemComponentUnlocked.targetComponentType == "soundCard"
        assert self.systemComponentUnlocked.targetSystemId == 8
        assert self.systemComponentUnlocked.targetId == 43
        assert self.systemComponentUnlocked.targetClassUuid == "new-target-uuid"
        assert self.systemComponentUnlocked.targetClassName == "NewTarget"
        assert self.systemComponentUnlocked.targetClassId == 11
        assert self.systemComponentUnlocked.targetClassCode == 257
        assert self.systemComponentUnlocked.description == "updated"

        assert self.systemComponentUnlocked.update({"unknownKey": 1}) == False
        assert self.systemComponentUnlocked.update("not_a_dict") == False
        assert self.systemComponentUnlocked.update({"readOnly": True}) == True
        assert self.systemComponentUnlocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentUnlocked.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentUnlocked.checksum
        assert "checksum" not in self.systemComponentUnlocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentUnlocked(readOnly=False)
        assert target.from_dict(self.systemComponentUnlocked.to_dict()) == True
        assert target == self.systemComponentUnlocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentUnlocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentUnlocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentUnlocked)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.systemComponentUnlocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentUnlocked.uuid == "restored-uuid"
        assert self.systemComponentUnlocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentUnlocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentUnlocked.checksum
        assert self.systemComponentUnlocked.restore_identity({}) == False
        assert self.systemComponentUnlocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentUnlocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentUnlocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentUnlocked.clone()
            assert clone.uuid != self.systemComponentUnlocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentUnlocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentUnlocked = self.build_systemComponentUnlocked(readOnly=True)
        assert lockedSystemComponentUnlocked.unlock() == True
        assert lockedSystemComponentUnlocked.instanceVersion == 2
        assert lockedSystemComponentUnlocked.unlock() == False
        assert lockedSystemComponentUnlocked.instanceVersion == 2
