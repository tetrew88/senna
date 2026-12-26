"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentLocked import *

class Test_systemComponentLocked_u(unittest.TestCase):
    """
        testing class of the SystemComponentLocked

            attribute:
                systemComponentLocked: class to test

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

    def build_systemComponentLocked(self, readOnly: bool = False):
        return SystemComponentLocked(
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
            eventType="systemComponentLocked",
            event="system component locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentLocked",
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
            self.systemComponentLocked = self.build_systemComponentLocked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentLocked, SystemComponentLocked)
        assert isinstance(self.systemComponentLocked, SystemComponentStateChanged)
        assert isinstance(self.systemComponentLocked, SystemComponentStateEvent)
        assert isinstance(self.systemComponentLocked, SystemComponentEvent)
        assert isinstance(self.systemComponentLocked, ClassStateEvent)
        assert isinstance(self.systemComponentLocked, ClassEvent)
        assert isinstance(self.systemComponentLocked, Event)
        assert isinstance(self.systemComponentLocked, MainClass)
        assert isinstance(self.systemComponentLocked, Exception)

        assert self.systemComponentLocked.id == 1
        assert self.systemComponentLocked.stateName == "readOnly"
        assert self.systemComponentLocked.oldState == "False"
        assert self.systemComponentLocked.newState == "True"
        assert self.systemComponentLocked.targetComponentName == "test component"
        assert self.systemComponentLocked.targetComponentType == "graphicCard"
        assert self.systemComponentLocked.targetSystemId == 7
        assert self.systemComponentLocked.targetId == 42
        assert self.systemComponentLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentLocked.targetClassName == "TestTarget"
        assert self.systemComponentLocked.targetClassId == 10
        assert self.systemComponentLocked.targetClassCode == 256
        assert self.systemComponentLocked.eventType == "systemComponentLocked"
        assert self.systemComponentLocked.event == "system component locked"
        assert self.systemComponentLocked.classType == "SystemComponentLocked"
        assert self.systemComponentLocked.className == "SystemComponentLocked"
        assert self.systemComponentLocked.isConform == True

    def test_creation(self):
        defaultSystemComponentLocked = SystemComponentLocked()
        assert defaultSystemComponentLocked.id == 0
        assert defaultSystemComponentLocked.readOnly == True
        assert defaultSystemComponentLocked.stateName == "readOnly"
        assert defaultSystemComponentLocked.oldState == "False"
        assert defaultSystemComponentLocked.newState == "True"
        assert defaultSystemComponentLocked.targetComponentName == ""
        assert defaultSystemComponentLocked.targetComponentType == ""
        assert defaultSystemComponentLocked.targetSystemId == 0
        assert defaultSystemComponentLocked.targetId == 0
        assert defaultSystemComponentLocked.targetClassUuid == ""
        assert defaultSystemComponentLocked.targetClassName == ""
        assert defaultSystemComponentLocked.targetClassId == 0
        assert defaultSystemComponentLocked.targetClassCode == 0
        assert defaultSystemComponentLocked.eventType == "systemComponentStateEvent"
        assert defaultSystemComponentLocked.event == "system component locked"
        assert defaultSystemComponentLocked.eventCode == 0
        assert defaultSystemComponentLocked.eventLevel == 0
        assert defaultSystemComponentLocked.classType == "SystemComponentLocked"
        assert defaultSystemComponentLocked.className == "SystemComponentLocked"
        assert defaultSystemComponentLocked.isConform == True

        with self.assertRaises(SystemComponentLocked):
            raise defaultSystemComponentLocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemComponentLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemComponentLocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentLocked
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentLocked
        with self.assertRaises(Event):
            raise defaultSystemComponentLocked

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
                SystemComponentLocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentLocked.to_dict()
        createdSystemComponentLocked = SystemComponentLocked.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentLocked, SystemComponentLocked)
        assert createdSystemComponentLocked == self.systemComponentLocked
        assert createdSystemComponentLocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentLocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentLocked = SystemComponentLocked.__init_from_json__(self.systemComponentLocked.to_json())
        assert isinstance(createdSystemComponentLocked, SystemComponentLocked)
        assert createdSystemComponentLocked == self.systemComponentLocked

        with self.assertRaises(TypeError):
            SystemComponentLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentLocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentLocked = SystemComponentLocked.__init_from_bytes__(self.systemComponentLocked.to_bytes())
        assert isinstance(createdSystemComponentLocked, SystemComponentLocked)
        assert createdSystemComponentLocked == self.systemComponentLocked

        with self.assertRaises(TypeError):
            SystemComponentLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentLocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentLocked, attributeName, newValue)
            assert getattr(self.systemComponentLocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentLocked, attributeName, badValue)
            assert getattr(self.systemComponentLocked, attributeName) == newValue

            self.systemComponentLocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentLocked, attributeName, newValue)
            self.systemComponentLocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentLocked.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentLocked, attributeName)
            setattr(self.systemComponentLocked, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentLocked, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentLocked.check_attributes_conformity() == False
            assert self.systemComponentLocked.isConform == False
            assert str(self.systemComponentLocked) == NOT_CONFORM_TEXT

            setattr(self.systemComponentLocked, f"_{attributeName}", value)
            assert getattr(self.systemComponentLocked, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentLocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentLocked.set_target_from_instance(source) == True
        assert self.systemComponentLocked.targetId == 55
        assert self.systemComponentLocked.targetClassUuid == source.uuid
        assert self.systemComponentLocked.targetClassName == source.className
        assert self.systemComponentLocked.targetClassId == 12
        assert self.systemComponentLocked.targetClassCode == 0x120
        assert self.systemComponentLocked.targetComponentName == source.componentName
        assert self.systemComponentLocked.targetComponentType == source.componentType
        assert self.systemComponentLocked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLocked.set_target_from_instance(badSource) == False
        assert self.systemComponentLocked.targetId == 55

        source._componentName = 123
        assert self.systemComponentLocked.set_target_from_instance(source) == False

        self.systemComponentLocked.lock()
        assert self.systemComponentLocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentLocked.set_target_from_component(source) == True
        assert self.systemComponentLocked.targetId == 55
        assert self.systemComponentLocked.targetClassUuid == source.uuid
        assert self.systemComponentLocked.targetClassName == source.className
        assert self.systemComponentLocked.targetClassId == 12
        assert self.systemComponentLocked.targetClassCode == 0x120
        assert self.systemComponentLocked.targetComponentName == source.componentName
        assert self.systemComponentLocked.targetComponentType == source.componentType
        assert self.systemComponentLocked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLocked.set_target_from_component(badSource) == False
        assert self.systemComponentLocked.targetId == 55

        source._componentName = 123
        assert self.systemComponentLocked.set_target_from_component(source) == False

        self.systemComponentLocked.lock()
        assert self.systemComponentLocked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentLocked.update({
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
        assert self.systemComponentLocked.stateName == "isActive"
        assert self.systemComponentLocked.oldState == "old"
        assert self.systemComponentLocked.newState == "new"
        assert self.systemComponentLocked.targetComponentName == "new component"
        assert self.systemComponentLocked.targetComponentType == "soundCard"
        assert self.systemComponentLocked.targetSystemId == 8
        assert self.systemComponentLocked.targetId == 43
        assert self.systemComponentLocked.targetClassUuid == "new-target-uuid"
        assert self.systemComponentLocked.targetClassName == "NewTarget"
        assert self.systemComponentLocked.targetClassId == 11
        assert self.systemComponentLocked.targetClassCode == 257
        assert self.systemComponentLocked.description == "updated"

        assert self.systemComponentLocked.update({"unknownKey": 1}) == False
        assert self.systemComponentLocked.update("not_a_dict") == False
        assert self.systemComponentLocked.update({"readOnly": True}) == True
        assert self.systemComponentLocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentLocked.to_dict()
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
        assert data["checksum"] == self.systemComponentLocked.checksum
        assert "checksum" not in self.systemComponentLocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentLocked(readOnly=False)
        assert target.from_dict(self.systemComponentLocked.to_dict()) == True
        assert target == self.systemComponentLocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentLocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentLocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentLocked)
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
        assert self.systemComponentLocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentLocked.uuid == "restored-uuid"
        assert self.systemComponentLocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentLocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentLocked.checksum
        assert self.systemComponentLocked.restore_identity({}) == False
        assert self.systemComponentLocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentLocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentLocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentLocked.clone()
            assert clone.uuid != self.systemComponentLocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentLocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentLocked = self.build_systemComponentLocked(readOnly=True)
        assert lockedSystemComponentLocked.unlock() == True
        assert lockedSystemComponentLocked.instanceVersion == 2
        assert lockedSystemComponentLocked.unlock() == False
        assert lockedSystemComponentLocked.instanceVersion == 2
