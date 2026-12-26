"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentPriorityChanged import *

class Test_systemComponentPriorityChanged_u(unittest.TestCase):
    """
        testing class of the SystemComponentPriorityChanged

            attribute:
                systemComponentPriorityChanged: class to test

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

    def build_systemComponentPriorityChanged(self, readOnly: bool = False):
        return SystemComponentPriorityChanged(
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
            eventType="systemComponentPriorityChanged",
            event="system component priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentPriorityChanged",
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
            self.systemComponentPriorityChanged = self.build_systemComponentPriorityChanged()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentPriorityChanged, SystemComponentPriorityChanged)
        assert isinstance(self.systemComponentPriorityChanged, SystemComponentStateChanged)
        assert isinstance(self.systemComponentPriorityChanged, SystemComponentStateEvent)
        assert isinstance(self.systemComponentPriorityChanged, SystemComponentEvent)
        assert isinstance(self.systemComponentPriorityChanged, ClassStateEvent)
        assert isinstance(self.systemComponentPriorityChanged, ClassEvent)
        assert isinstance(self.systemComponentPriorityChanged, Event)
        assert isinstance(self.systemComponentPriorityChanged, MainClass)
        assert isinstance(self.systemComponentPriorityChanged, Exception)

        assert self.systemComponentPriorityChanged.id == 1
        assert self.systemComponentPriorityChanged.stateName == "readOnly"
        assert self.systemComponentPriorityChanged.oldState == "False"
        assert self.systemComponentPriorityChanged.newState == "True"
        assert self.systemComponentPriorityChanged.targetComponentName == "test component"
        assert self.systemComponentPriorityChanged.targetComponentType == "graphicCard"
        assert self.systemComponentPriorityChanged.targetSystemId == 7
        assert self.systemComponentPriorityChanged.targetId == 42
        assert self.systemComponentPriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentPriorityChanged.targetClassName == "TestTarget"
        assert self.systemComponentPriorityChanged.targetClassId == 10
        assert self.systemComponentPriorityChanged.targetClassCode == 256
        assert self.systemComponentPriorityChanged.eventType == "systemComponentPriorityChanged"
        assert self.systemComponentPriorityChanged.event == "system component priority changed"
        assert self.systemComponentPriorityChanged.classType == "SystemComponentPriorityChanged"
        assert self.systemComponentPriorityChanged.className == "SystemComponentPriorityChanged"
        assert self.systemComponentPriorityChanged.isConform == True

    def test_creation(self):
        defaultSystemComponentPriorityChanged = SystemComponentPriorityChanged()
        assert defaultSystemComponentPriorityChanged.id == 0
        assert defaultSystemComponentPriorityChanged.readOnly == True
        assert defaultSystemComponentPriorityChanged.stateName == "priority"
        assert defaultSystemComponentPriorityChanged.oldState == "0"
        assert defaultSystemComponentPriorityChanged.newState == "1"
        assert defaultSystemComponentPriorityChanged.targetComponentName == ""
        assert defaultSystemComponentPriorityChanged.targetComponentType == ""
        assert defaultSystemComponentPriorityChanged.targetSystemId == 0
        assert defaultSystemComponentPriorityChanged.targetId == 0
        assert defaultSystemComponentPriorityChanged.targetClassUuid == ""
        assert defaultSystemComponentPriorityChanged.targetClassName == ""
        assert defaultSystemComponentPriorityChanged.targetClassId == 0
        assert defaultSystemComponentPriorityChanged.targetClassCode == 0
        assert defaultSystemComponentPriorityChanged.eventType == "systemComponentStateEvent"
        assert defaultSystemComponentPriorityChanged.event == "system component priority changed"
        assert defaultSystemComponentPriorityChanged.eventCode == 0
        assert defaultSystemComponentPriorityChanged.eventLevel == 0
        assert defaultSystemComponentPriorityChanged.classType == "SystemComponentPriorityChanged"
        assert defaultSystemComponentPriorityChanged.className == "SystemComponentPriorityChanged"
        assert defaultSystemComponentPriorityChanged.isConform == True

        with self.assertRaises(SystemComponentPriorityChanged):
            raise defaultSystemComponentPriorityChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemComponentPriorityChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemComponentPriorityChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentPriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentPriorityChanged
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentPriorityChanged
        with self.assertRaises(Event):
            raise defaultSystemComponentPriorityChanged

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
                SystemComponentPriorityChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentPriorityChanged.to_dict()
        createdSystemComponentPriorityChanged = SystemComponentPriorityChanged.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentPriorityChanged, SystemComponentPriorityChanged)
        assert createdSystemComponentPriorityChanged == self.systemComponentPriorityChanged
        assert createdSystemComponentPriorityChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentPriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentPriorityChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentPriorityChanged = SystemComponentPriorityChanged.__init_from_json__(self.systemComponentPriorityChanged.to_json())
        assert isinstance(createdSystemComponentPriorityChanged, SystemComponentPriorityChanged)
        assert createdSystemComponentPriorityChanged == self.systemComponentPriorityChanged

        with self.assertRaises(TypeError):
            SystemComponentPriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentPriorityChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentPriorityChanged = SystemComponentPriorityChanged.__init_from_bytes__(self.systemComponentPriorityChanged.to_bytes())
        assert isinstance(createdSystemComponentPriorityChanged, SystemComponentPriorityChanged)
        assert createdSystemComponentPriorityChanged == self.systemComponentPriorityChanged

        with self.assertRaises(TypeError):
            SystemComponentPriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentPriorityChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentPriorityChanged, attributeName, newValue)
            assert getattr(self.systemComponentPriorityChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentPriorityChanged, attributeName, badValue)
            assert getattr(self.systemComponentPriorityChanged, attributeName) == newValue

            self.systemComponentPriorityChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentPriorityChanged, attributeName, newValue)
            self.systemComponentPriorityChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentPriorityChanged.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentPriorityChanged, attributeName)
            setattr(self.systemComponentPriorityChanged, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentPriorityChanged, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentPriorityChanged.check_attributes_conformity() == False
            assert self.systemComponentPriorityChanged.isConform == False
            assert str(self.systemComponentPriorityChanged) == NOT_CONFORM_TEXT

            setattr(self.systemComponentPriorityChanged, f"_{attributeName}", value)
            assert getattr(self.systemComponentPriorityChanged, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentPriorityChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentPriorityChanged.set_target_from_instance(source) == True
        assert self.systemComponentPriorityChanged.targetId == 55
        assert self.systemComponentPriorityChanged.targetClassUuid == source.uuid
        assert self.systemComponentPriorityChanged.targetClassName == source.className
        assert self.systemComponentPriorityChanged.targetClassId == 12
        assert self.systemComponentPriorityChanged.targetClassCode == 0x120
        assert self.systemComponentPriorityChanged.targetComponentName == source.componentName
        assert self.systemComponentPriorityChanged.targetComponentType == source.componentType
        assert self.systemComponentPriorityChanged.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentPriorityChanged.set_target_from_instance(badSource) == False
        assert self.systemComponentPriorityChanged.targetId == 55

        source._componentName = 123
        assert self.systemComponentPriorityChanged.set_target_from_instance(source) == False

        self.systemComponentPriorityChanged.lock()
        assert self.systemComponentPriorityChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentPriorityChanged.set_target_from_component(source) == True
        assert self.systemComponentPriorityChanged.targetId == 55
        assert self.systemComponentPriorityChanged.targetClassUuid == source.uuid
        assert self.systemComponentPriorityChanged.targetClassName == source.className
        assert self.systemComponentPriorityChanged.targetClassId == 12
        assert self.systemComponentPriorityChanged.targetClassCode == 0x120
        assert self.systemComponentPriorityChanged.targetComponentName == source.componentName
        assert self.systemComponentPriorityChanged.targetComponentType == source.componentType
        assert self.systemComponentPriorityChanged.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentPriorityChanged.set_target_from_component(badSource) == False
        assert self.systemComponentPriorityChanged.targetId == 55

        source._componentName = 123
        assert self.systemComponentPriorityChanged.set_target_from_component(source) == False

        self.systemComponentPriorityChanged.lock()
        assert self.systemComponentPriorityChanged.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentPriorityChanged.update({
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
        assert self.systemComponentPriorityChanged.stateName == "isActive"
        assert self.systemComponentPriorityChanged.oldState == "old"
        assert self.systemComponentPriorityChanged.newState == "new"
        assert self.systemComponentPriorityChanged.targetComponentName == "new component"
        assert self.systemComponentPriorityChanged.targetComponentType == "soundCard"
        assert self.systemComponentPriorityChanged.targetSystemId == 8
        assert self.systemComponentPriorityChanged.targetId == 43
        assert self.systemComponentPriorityChanged.targetClassUuid == "new-target-uuid"
        assert self.systemComponentPriorityChanged.targetClassName == "NewTarget"
        assert self.systemComponentPriorityChanged.targetClassId == 11
        assert self.systemComponentPriorityChanged.targetClassCode == 257
        assert self.systemComponentPriorityChanged.description == "updated"

        assert self.systemComponentPriorityChanged.update({"unknownKey": 1}) == False
        assert self.systemComponentPriorityChanged.update("not_a_dict") == False
        assert self.systemComponentPriorityChanged.update({"readOnly": True}) == True
        assert self.systemComponentPriorityChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentPriorityChanged.to_dict()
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
        assert data["checksum"] == self.systemComponentPriorityChanged.checksum
        assert "checksum" not in self.systemComponentPriorityChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentPriorityChanged(readOnly=False)
        assert target.from_dict(self.systemComponentPriorityChanged.to_dict()) == True
        assert target == self.systemComponentPriorityChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentPriorityChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentPriorityChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentPriorityChanged)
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
        assert self.systemComponentPriorityChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentPriorityChanged.uuid == "restored-uuid"
        assert self.systemComponentPriorityChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentPriorityChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentPriorityChanged.checksum
        assert self.systemComponentPriorityChanged.restore_identity({}) == False
        assert self.systemComponentPriorityChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentPriorityChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentPriorityChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentPriorityChanged.clone()
            assert clone.uuid != self.systemComponentPriorityChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentPriorityChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentPriorityChanged = self.build_systemComponentPriorityChanged(readOnly=True)
        assert lockedSystemComponentPriorityChanged.unlock() == True
        assert lockedSystemComponentPriorityChanged.instanceVersion == 2
        assert lockedSystemComponentPriorityChanged.unlock() == False
        assert lockedSystemComponentPriorityChanged.instanceVersion == 2
