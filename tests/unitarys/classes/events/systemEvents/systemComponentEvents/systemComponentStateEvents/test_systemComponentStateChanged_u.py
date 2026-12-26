"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateChanged import *

class Test_systemComponentStateChanged_u(unittest.TestCase):
    """
        testing class of the SystemComponentStateChanged

            attribute:
                systemComponentStateChanged: class to test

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

    def build_systemComponentStateChanged(self, readOnly: bool = False):
        return SystemComponentStateChanged(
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
            eventType="systemComponentStateChanged",
            event="system component state changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentStateChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentStateChanged",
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
            self.systemComponentStateChanged = self.build_systemComponentStateChanged()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentStateChanged, SystemComponentStateChanged)
        assert isinstance(self.systemComponentStateChanged, SystemComponentStateEvent)
        assert isinstance(self.systemComponentStateChanged, SystemComponentEvent)
        assert isinstance(self.systemComponentStateChanged, ClassStateEvent)
        assert isinstance(self.systemComponentStateChanged, ClassEvent)
        assert isinstance(self.systemComponentStateChanged, Event)
        assert isinstance(self.systemComponentStateChanged, MainClass)
        assert isinstance(self.systemComponentStateChanged, Exception)

        assert self.systemComponentStateChanged.id == 1
        assert self.systemComponentStateChanged.stateName == "readOnly"
        assert self.systemComponentStateChanged.oldState == "False"
        assert self.systemComponentStateChanged.newState == "True"
        assert self.systemComponentStateChanged.targetComponentName == "test component"
        assert self.systemComponentStateChanged.targetComponentType == "graphicCard"
        assert self.systemComponentStateChanged.targetSystemId == 7
        assert self.systemComponentStateChanged.targetId == 42
        assert self.systemComponentStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentStateChanged.targetClassName == "TestTarget"
        assert self.systemComponentStateChanged.targetClassId == 10
        assert self.systemComponentStateChanged.targetClassCode == 256
        assert self.systemComponentStateChanged.eventType == "systemComponentStateChanged"
        assert self.systemComponentStateChanged.event == "system component state changed"
        assert self.systemComponentStateChanged.classType == "SystemComponentStateChanged"
        assert self.systemComponentStateChanged.className == "SystemComponentStateChanged"
        assert self.systemComponentStateChanged.isConform == True

    def test_creation(self):
        defaultSystemComponentStateChanged = SystemComponentStateChanged()
        assert defaultSystemComponentStateChanged.id == 0
        assert defaultSystemComponentStateChanged.readOnly == True
        assert defaultSystemComponentStateChanged.stateName == ""
        assert defaultSystemComponentStateChanged.oldState == ""
        assert defaultSystemComponentStateChanged.newState == ""
        assert defaultSystemComponentStateChanged.targetComponentName == ""
        assert defaultSystemComponentStateChanged.targetComponentType == ""
        assert defaultSystemComponentStateChanged.targetSystemId == 0
        assert defaultSystemComponentStateChanged.targetId == 0
        assert defaultSystemComponentStateChanged.targetClassUuid == ""
        assert defaultSystemComponentStateChanged.targetClassName == ""
        assert defaultSystemComponentStateChanged.targetClassId == 0
        assert defaultSystemComponentStateChanged.targetClassCode == 0
        assert defaultSystemComponentStateChanged.eventType == "systemComponentStateEvent"
        assert defaultSystemComponentStateChanged.event == "system component state changed"
        assert defaultSystemComponentStateChanged.eventCode == 0
        assert defaultSystemComponentStateChanged.eventLevel == 0
        assert defaultSystemComponentStateChanged.classType == "SystemComponentStateChanged"
        assert defaultSystemComponentStateChanged.className == "SystemComponentStateChanged"
        assert defaultSystemComponentStateChanged.isConform == True

        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemComponentStateChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemComponentStateChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentStateChanged
        with self.assertRaises(Event):
            raise defaultSystemComponentStateChanged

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
                SystemComponentStateChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentStateChanged.to_dict()
        createdSystemComponentStateChanged = SystemComponentStateChanged.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentStateChanged, SystemComponentStateChanged)
        assert createdSystemComponentStateChanged == self.systemComponentStateChanged
        assert createdSystemComponentStateChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentStateChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentStateChanged = SystemComponentStateChanged.__init_from_json__(self.systemComponentStateChanged.to_json())
        assert isinstance(createdSystemComponentStateChanged, SystemComponentStateChanged)
        assert createdSystemComponentStateChanged == self.systemComponentStateChanged

        with self.assertRaises(TypeError):
            SystemComponentStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentStateChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentStateChanged = SystemComponentStateChanged.__init_from_bytes__(self.systemComponentStateChanged.to_bytes())
        assert isinstance(createdSystemComponentStateChanged, SystemComponentStateChanged)
        assert createdSystemComponentStateChanged == self.systemComponentStateChanged

        with self.assertRaises(TypeError):
            SystemComponentStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentStateChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentStateChanged, attributeName, newValue)
            assert getattr(self.systemComponentStateChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentStateChanged, attributeName, badValue)
            assert getattr(self.systemComponentStateChanged, attributeName) == newValue

            self.systemComponentStateChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentStateChanged, attributeName, newValue)
            self.systemComponentStateChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentStateChanged.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentStateChanged, attributeName)
            setattr(self.systemComponentStateChanged, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentStateChanged, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentStateChanged.check_attributes_conformity() == False
            assert self.systemComponentStateChanged.isConform == False
            assert str(self.systemComponentStateChanged) == NOT_CONFORM_TEXT

            setattr(self.systemComponentStateChanged, f"_{attributeName}", value)
            assert getattr(self.systemComponentStateChanged, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentStateChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentStateChanged.set_target_from_instance(source) == True
        assert self.systemComponentStateChanged.targetId == 55
        assert self.systemComponentStateChanged.targetClassUuid == source.uuid
        assert self.systemComponentStateChanged.targetClassName == source.className
        assert self.systemComponentStateChanged.targetClassId == 12
        assert self.systemComponentStateChanged.targetClassCode == 0x120
        assert self.systemComponentStateChanged.targetComponentName == source.componentName
        assert self.systemComponentStateChanged.targetComponentType == source.componentType
        assert self.systemComponentStateChanged.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentStateChanged.set_target_from_instance(badSource) == False
        assert self.systemComponentStateChanged.targetId == 55

        source._componentName = 123
        assert self.systemComponentStateChanged.set_target_from_instance(source) == False

        self.systemComponentStateChanged.lock()
        assert self.systemComponentStateChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentStateChanged.set_target_from_component(source) == True
        assert self.systemComponentStateChanged.targetId == 55
        assert self.systemComponentStateChanged.targetClassUuid == source.uuid
        assert self.systemComponentStateChanged.targetClassName == source.className
        assert self.systemComponentStateChanged.targetClassId == 12
        assert self.systemComponentStateChanged.targetClassCode == 0x120
        assert self.systemComponentStateChanged.targetComponentName == source.componentName
        assert self.systemComponentStateChanged.targetComponentType == source.componentType
        assert self.systemComponentStateChanged.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentStateChanged.set_target_from_component(badSource) == False
        assert self.systemComponentStateChanged.targetId == 55

        source._componentName = 123
        assert self.systemComponentStateChanged.set_target_from_component(source) == False

        self.systemComponentStateChanged.lock()
        assert self.systemComponentStateChanged.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentStateChanged.update({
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
        assert self.systemComponentStateChanged.stateName == "isActive"
        assert self.systemComponentStateChanged.oldState == "old"
        assert self.systemComponentStateChanged.newState == "new"
        assert self.systemComponentStateChanged.targetComponentName == "new component"
        assert self.systemComponentStateChanged.targetComponentType == "soundCard"
        assert self.systemComponentStateChanged.targetSystemId == 8
        assert self.systemComponentStateChanged.targetId == 43
        assert self.systemComponentStateChanged.targetClassUuid == "new-target-uuid"
        assert self.systemComponentStateChanged.targetClassName == "NewTarget"
        assert self.systemComponentStateChanged.targetClassId == 11
        assert self.systemComponentStateChanged.targetClassCode == 257
        assert self.systemComponentStateChanged.description == "updated"

        assert self.systemComponentStateChanged.update({"unknownKey": 1}) == False
        assert self.systemComponentStateChanged.update("not_a_dict") == False
        assert self.systemComponentStateChanged.update({"readOnly": True}) == True
        assert self.systemComponentStateChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentStateChanged.to_dict()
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
        assert data["checksum"] == self.systemComponentStateChanged.checksum
        assert "checksum" not in self.systemComponentStateChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentStateChanged(readOnly=False)
        assert target.from_dict(self.systemComponentStateChanged.to_dict()) == True
        assert target == self.systemComponentStateChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentStateChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentStateChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentStateChanged)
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
        assert self.systemComponentStateChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentStateChanged.uuid == "restored-uuid"
        assert self.systemComponentStateChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentStateChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentStateChanged.checksum
        assert self.systemComponentStateChanged.restore_identity({}) == False
        assert self.systemComponentStateChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentStateChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentStateChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentStateChanged.clone()
            assert clone.uuid != self.systemComponentStateChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentStateChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentStateChanged = self.build_systemComponentStateChanged(readOnly=True)
        assert lockedSystemComponentStateChanged.unlock() == True
        assert lockedSystemComponentStateChanged.instanceVersion == 2
        assert lockedSystemComponentStateChanged.unlock() == False
        assert lockedSystemComponentStateChanged.instanceVersion == 2
