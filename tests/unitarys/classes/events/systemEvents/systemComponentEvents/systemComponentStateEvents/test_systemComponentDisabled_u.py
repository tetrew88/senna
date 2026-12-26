"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentDisabled import *

class Test_systemComponentDisabled_u(unittest.TestCase):
    """
        testing class of the SystemComponentDisabled

            attribute:
                systemComponentDisabled: class to test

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

    def build_systemComponentDisabled(self, readOnly: bool = False):
        return SystemComponentDisabled(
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
            eventType="systemComponentDisabled",
            event="system component disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentDisabled",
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
            self.systemComponentDisabled = self.build_systemComponentDisabled()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentDisabled, SystemComponentDisabled)
        assert isinstance(self.systemComponentDisabled, SystemComponentStateChanged)
        assert isinstance(self.systemComponentDisabled, SystemComponentStateEvent)
        assert isinstance(self.systemComponentDisabled, SystemComponentEvent)
        assert isinstance(self.systemComponentDisabled, ClassStateEvent)
        assert isinstance(self.systemComponentDisabled, ClassEvent)
        assert isinstance(self.systemComponentDisabled, Event)
        assert isinstance(self.systemComponentDisabled, MainClass)
        assert isinstance(self.systemComponentDisabled, Exception)

        assert self.systemComponentDisabled.id == 1
        assert self.systemComponentDisabled.stateName == "readOnly"
        assert self.systemComponentDisabled.oldState == "False"
        assert self.systemComponentDisabled.newState == "True"
        assert self.systemComponentDisabled.targetComponentName == "test component"
        assert self.systemComponentDisabled.targetComponentType == "graphicCard"
        assert self.systemComponentDisabled.targetSystemId == 7
        assert self.systemComponentDisabled.targetId == 42
        assert self.systemComponentDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentDisabled.targetClassName == "TestTarget"
        assert self.systemComponentDisabled.targetClassId == 10
        assert self.systemComponentDisabled.targetClassCode == 256
        assert self.systemComponentDisabled.eventType == "systemComponentDisabled"
        assert self.systemComponentDisabled.event == "system component disabled"
        assert self.systemComponentDisabled.classType == "SystemComponentDisabled"
        assert self.systemComponentDisabled.className == "SystemComponentDisabled"
        assert self.systemComponentDisabled.isConform == True

    def test_creation(self):
        defaultSystemComponentDisabled = SystemComponentDisabled()
        assert defaultSystemComponentDisabled.id == 0
        assert defaultSystemComponentDisabled.readOnly == True
        assert defaultSystemComponentDisabled.stateName == "isActive"
        assert defaultSystemComponentDisabled.oldState == "True"
        assert defaultSystemComponentDisabled.newState == "False"
        assert defaultSystemComponentDisabled.targetComponentName == ""
        assert defaultSystemComponentDisabled.targetComponentType == ""
        assert defaultSystemComponentDisabled.targetSystemId == 0
        assert defaultSystemComponentDisabled.targetId == 0
        assert defaultSystemComponentDisabled.targetClassUuid == ""
        assert defaultSystemComponentDisabled.targetClassName == ""
        assert defaultSystemComponentDisabled.targetClassId == 0
        assert defaultSystemComponentDisabled.targetClassCode == 0
        assert defaultSystemComponentDisabled.eventType == "systemComponentStateEvent"
        assert defaultSystemComponentDisabled.event == "system component disabled"
        assert defaultSystemComponentDisabled.eventCode == 0
        assert defaultSystemComponentDisabled.eventLevel == 0
        assert defaultSystemComponentDisabled.classType == "SystemComponentDisabled"
        assert defaultSystemComponentDisabled.className == "SystemComponentDisabled"
        assert defaultSystemComponentDisabled.isConform == True

        with self.assertRaises(SystemComponentDisabled):
            raise defaultSystemComponentDisabled
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemComponentDisabled
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemComponentDisabled
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentDisabled
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentDisabled
        with self.assertRaises(Event):
            raise defaultSystemComponentDisabled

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
                SystemComponentDisabled(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentDisabled.to_dict()
        createdSystemComponentDisabled = SystemComponentDisabled.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentDisabled, SystemComponentDisabled)
        assert createdSystemComponentDisabled == self.systemComponentDisabled
        assert createdSystemComponentDisabled.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentDisabled.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentDisabled = SystemComponentDisabled.__init_from_json__(self.systemComponentDisabled.to_json())
        assert isinstance(createdSystemComponentDisabled, SystemComponentDisabled)
        assert createdSystemComponentDisabled == self.systemComponentDisabled

        with self.assertRaises(TypeError):
            SystemComponentDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentDisabled.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentDisabled = SystemComponentDisabled.__init_from_bytes__(self.systemComponentDisabled.to_bytes())
        assert isinstance(createdSystemComponentDisabled, SystemComponentDisabled)
        assert createdSystemComponentDisabled == self.systemComponentDisabled

        with self.assertRaises(TypeError):
            SystemComponentDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentDisabled.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentDisabled, attributeName, newValue)
            assert getattr(self.systemComponentDisabled, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentDisabled, attributeName, badValue)
            assert getattr(self.systemComponentDisabled, attributeName) == newValue

            self.systemComponentDisabled.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentDisabled, attributeName, newValue)
            self.systemComponentDisabled.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentDisabled.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentDisabled, attributeName)
            setattr(self.systemComponentDisabled, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentDisabled, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentDisabled.check_attributes_conformity() == False
            assert self.systemComponentDisabled.isConform == False
            assert str(self.systemComponentDisabled) == NOT_CONFORM_TEXT

            setattr(self.systemComponentDisabled, f"_{attributeName}", value)
            assert getattr(self.systemComponentDisabled, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentDisabled.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentDisabled.set_target_from_instance(source) == True
        assert self.systemComponentDisabled.targetId == 55
        assert self.systemComponentDisabled.targetClassUuid == source.uuid
        assert self.systemComponentDisabled.targetClassName == source.className
        assert self.systemComponentDisabled.targetClassId == 12
        assert self.systemComponentDisabled.targetClassCode == 0x120
        assert self.systemComponentDisabled.targetComponentName == source.componentName
        assert self.systemComponentDisabled.targetComponentType == source.componentType
        assert self.systemComponentDisabled.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentDisabled.set_target_from_instance(badSource) == False
        assert self.systemComponentDisabled.targetId == 55

        source._componentName = 123
        assert self.systemComponentDisabled.set_target_from_instance(source) == False

        self.systemComponentDisabled.lock()
        assert self.systemComponentDisabled.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentDisabled.set_target_from_component(source) == True
        assert self.systemComponentDisabled.targetId == 55
        assert self.systemComponentDisabled.targetClassUuid == source.uuid
        assert self.systemComponentDisabled.targetClassName == source.className
        assert self.systemComponentDisabled.targetClassId == 12
        assert self.systemComponentDisabled.targetClassCode == 0x120
        assert self.systemComponentDisabled.targetComponentName == source.componentName
        assert self.systemComponentDisabled.targetComponentType == source.componentType
        assert self.systemComponentDisabled.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentDisabled.set_target_from_component(badSource) == False
        assert self.systemComponentDisabled.targetId == 55

        source._componentName = 123
        assert self.systemComponentDisabled.set_target_from_component(source) == False

        self.systemComponentDisabled.lock()
        assert self.systemComponentDisabled.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentDisabled.update({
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
        assert self.systemComponentDisabled.stateName == "isActive"
        assert self.systemComponentDisabled.oldState == "old"
        assert self.systemComponentDisabled.newState == "new"
        assert self.systemComponentDisabled.targetComponentName == "new component"
        assert self.systemComponentDisabled.targetComponentType == "soundCard"
        assert self.systemComponentDisabled.targetSystemId == 8
        assert self.systemComponentDisabled.targetId == 43
        assert self.systemComponentDisabled.targetClassUuid == "new-target-uuid"
        assert self.systemComponentDisabled.targetClassName == "NewTarget"
        assert self.systemComponentDisabled.targetClassId == 11
        assert self.systemComponentDisabled.targetClassCode == 257
        assert self.systemComponentDisabled.description == "updated"

        assert self.systemComponentDisabled.update({"unknownKey": 1}) == False
        assert self.systemComponentDisabled.update("not_a_dict") == False
        assert self.systemComponentDisabled.update({"readOnly": True}) == True
        assert self.systemComponentDisabled.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentDisabled.to_dict()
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
        assert data["checksum"] == self.systemComponentDisabled.checksum
        assert "checksum" not in self.systemComponentDisabled.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentDisabled(readOnly=False)
        assert target.from_dict(self.systemComponentDisabled.to_dict()) == True
        assert target == self.systemComponentDisabled

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentDisabled.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentDisabled.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentDisabled)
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
        assert self.systemComponentDisabled.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentDisabled.uuid == "restored-uuid"
        assert self.systemComponentDisabled.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentDisabled.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentDisabled.checksum
        assert self.systemComponentDisabled.restore_identity({}) == False
        assert self.systemComponentDisabled.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentDisabled.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentDisabled.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentDisabled.clone()
            assert clone.uuid != self.systemComponentDisabled.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentDisabled.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentDisabled = self.build_systemComponentDisabled(readOnly=True)
        assert lockedSystemComponentDisabled.unlock() == True
        assert lockedSystemComponentDisabled.instanceVersion == 2
        assert lockedSystemComponentDisabled.unlock() == False
        assert lockedSystemComponentDisabled.instanceVersion == 2
