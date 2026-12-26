"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentConformityChecked import *

class Test_systemComponentConformityChecked_u(unittest.TestCase):
    """
        testing class of the SystemComponentConformityChecked

            attribute:
                systemComponentConformityChecked: class to test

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

    def build_systemComponentConformityChecked(self, readOnly: bool = False):
        return SystemComponentConformityChecked(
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
            eventType="systemComponentConformityChecked",
            event="system component conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentConformityChecked",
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
            self.systemComponentConformityChecked = self.build_systemComponentConformityChecked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentConformityChecked, SystemComponentConformityChecked)
        assert isinstance(self.systemComponentConformityChecked, SystemComponentStateChanged)
        assert isinstance(self.systemComponentConformityChecked, SystemComponentStateEvent)
        assert isinstance(self.systemComponentConformityChecked, SystemComponentEvent)
        assert isinstance(self.systemComponentConformityChecked, ClassStateEvent)
        assert isinstance(self.systemComponentConformityChecked, ClassEvent)
        assert isinstance(self.systemComponentConformityChecked, Event)
        assert isinstance(self.systemComponentConformityChecked, MainClass)
        assert isinstance(self.systemComponentConformityChecked, Exception)

        assert self.systemComponentConformityChecked.id == 1
        assert self.systemComponentConformityChecked.stateName == "readOnly"
        assert self.systemComponentConformityChecked.oldState == "False"
        assert self.systemComponentConformityChecked.newState == "True"
        assert self.systemComponentConformityChecked.targetComponentName == "test component"
        assert self.systemComponentConformityChecked.targetComponentType == "graphicCard"
        assert self.systemComponentConformityChecked.targetSystemId == 7
        assert self.systemComponentConformityChecked.targetId == 42
        assert self.systemComponentConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentConformityChecked.targetClassName == "TestTarget"
        assert self.systemComponentConformityChecked.targetClassId == 10
        assert self.systemComponentConformityChecked.targetClassCode == 256
        assert self.systemComponentConformityChecked.eventType == "systemComponentConformityChecked"
        assert self.systemComponentConformityChecked.event == "system component conformity checked"
        assert self.systemComponentConformityChecked.classType == "SystemComponentConformityChecked"
        assert self.systemComponentConformityChecked.className == "SystemComponentConformityChecked"
        assert self.systemComponentConformityChecked.isConform == True

    def test_creation(self):
        defaultSystemComponentConformityChecked = SystemComponentConformityChecked()
        assert defaultSystemComponentConformityChecked.id == 0
        assert defaultSystemComponentConformityChecked.readOnly == True
        assert defaultSystemComponentConformityChecked.stateName == "isConform"
        assert defaultSystemComponentConformityChecked.oldState == "False"
        assert defaultSystemComponentConformityChecked.newState == "True"
        assert defaultSystemComponentConformityChecked.targetComponentName == ""
        assert defaultSystemComponentConformityChecked.targetComponentType == ""
        assert defaultSystemComponentConformityChecked.targetSystemId == 0
        assert defaultSystemComponentConformityChecked.targetId == 0
        assert defaultSystemComponentConformityChecked.targetClassUuid == ""
        assert defaultSystemComponentConformityChecked.targetClassName == ""
        assert defaultSystemComponentConformityChecked.targetClassId == 0
        assert defaultSystemComponentConformityChecked.targetClassCode == 0
        assert defaultSystemComponentConformityChecked.eventType == "systemComponentStateEvent"
        assert defaultSystemComponentConformityChecked.event == "system component conformity checked"
        assert defaultSystemComponentConformityChecked.eventCode == 0
        assert defaultSystemComponentConformityChecked.eventLevel == 0
        assert defaultSystemComponentConformityChecked.classType == "SystemComponentConformityChecked"
        assert defaultSystemComponentConformityChecked.className == "SystemComponentConformityChecked"
        assert defaultSystemComponentConformityChecked.isConform == True

        with self.assertRaises(SystemComponentConformityChecked):
            raise defaultSystemComponentConformityChecked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemComponentConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemComponentConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentConformityChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentConformityChecked
        with self.assertRaises(Event):
            raise defaultSystemComponentConformityChecked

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
                SystemComponentConformityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentConformityChecked.to_dict()
        createdSystemComponentConformityChecked = SystemComponentConformityChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentConformityChecked, SystemComponentConformityChecked)
        assert createdSystemComponentConformityChecked == self.systemComponentConformityChecked
        assert createdSystemComponentConformityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentConformityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentConformityChecked = SystemComponentConformityChecked.__init_from_json__(self.systemComponentConformityChecked.to_json())
        assert isinstance(createdSystemComponentConformityChecked, SystemComponentConformityChecked)
        assert createdSystemComponentConformityChecked == self.systemComponentConformityChecked

        with self.assertRaises(TypeError):
            SystemComponentConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentConformityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentConformityChecked = SystemComponentConformityChecked.__init_from_bytes__(self.systemComponentConformityChecked.to_bytes())
        assert isinstance(createdSystemComponentConformityChecked, SystemComponentConformityChecked)
        assert createdSystemComponentConformityChecked == self.systemComponentConformityChecked

        with self.assertRaises(TypeError):
            SystemComponentConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentConformityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentConformityChecked, attributeName, newValue)
            assert getattr(self.systemComponentConformityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentConformityChecked, attributeName, badValue)
            assert getattr(self.systemComponentConformityChecked, attributeName) == newValue

            self.systemComponentConformityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentConformityChecked, attributeName, newValue)
            self.systemComponentConformityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentConformityChecked.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentConformityChecked, attributeName)
            setattr(self.systemComponentConformityChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentConformityChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentConformityChecked.check_attributes_conformity() == False
            assert self.systemComponentConformityChecked.isConform == False
            assert str(self.systemComponentConformityChecked) == NOT_CONFORM_TEXT

            setattr(self.systemComponentConformityChecked, f"_{attributeName}", value)
            assert getattr(self.systemComponentConformityChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentConformityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentConformityChecked.set_target_from_instance(source) == True
        assert self.systemComponentConformityChecked.targetId == 55
        assert self.systemComponentConformityChecked.targetClassUuid == source.uuid
        assert self.systemComponentConformityChecked.targetClassName == source.className
        assert self.systemComponentConformityChecked.targetClassId == 12
        assert self.systemComponentConformityChecked.targetClassCode == 0x120
        assert self.systemComponentConformityChecked.targetComponentName == source.componentName
        assert self.systemComponentConformityChecked.targetComponentType == source.componentType
        assert self.systemComponentConformityChecked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentConformityChecked.set_target_from_instance(badSource) == False
        assert self.systemComponentConformityChecked.targetId == 55

        source._componentName = 123
        assert self.systemComponentConformityChecked.set_target_from_instance(source) == False

        self.systemComponentConformityChecked.lock()
        assert self.systemComponentConformityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentConformityChecked.set_target_from_component(source) == True
        assert self.systemComponentConformityChecked.targetId == 55
        assert self.systemComponentConformityChecked.targetClassUuid == source.uuid
        assert self.systemComponentConformityChecked.targetClassName == source.className
        assert self.systemComponentConformityChecked.targetClassId == 12
        assert self.systemComponentConformityChecked.targetClassCode == 0x120
        assert self.systemComponentConformityChecked.targetComponentName == source.componentName
        assert self.systemComponentConformityChecked.targetComponentType == source.componentType
        assert self.systemComponentConformityChecked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentConformityChecked.set_target_from_component(badSource) == False
        assert self.systemComponentConformityChecked.targetId == 55

        source._componentName = 123
        assert self.systemComponentConformityChecked.set_target_from_component(source) == False

        self.systemComponentConformityChecked.lock()
        assert self.systemComponentConformityChecked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentConformityChecked.update({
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
        assert self.systemComponentConformityChecked.stateName == "isActive"
        assert self.systemComponentConformityChecked.oldState == "old"
        assert self.systemComponentConformityChecked.newState == "new"
        assert self.systemComponentConformityChecked.targetComponentName == "new component"
        assert self.systemComponentConformityChecked.targetComponentType == "soundCard"
        assert self.systemComponentConformityChecked.targetSystemId == 8
        assert self.systemComponentConformityChecked.targetId == 43
        assert self.systemComponentConformityChecked.targetClassUuid == "new-target-uuid"
        assert self.systemComponentConformityChecked.targetClassName == "NewTarget"
        assert self.systemComponentConformityChecked.targetClassId == 11
        assert self.systemComponentConformityChecked.targetClassCode == 257
        assert self.systemComponentConformityChecked.description == "updated"

        assert self.systemComponentConformityChecked.update({"unknownKey": 1}) == False
        assert self.systemComponentConformityChecked.update("not_a_dict") == False
        assert self.systemComponentConformityChecked.update({"readOnly": True}) == True
        assert self.systemComponentConformityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentConformityChecked.to_dict()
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
        assert data["checksum"] == self.systemComponentConformityChecked.checksum
        assert "checksum" not in self.systemComponentConformityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentConformityChecked(readOnly=False)
        assert target.from_dict(self.systemComponentConformityChecked.to_dict()) == True
        assert target == self.systemComponentConformityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentConformityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentConformityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentConformityChecked)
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
        assert self.systemComponentConformityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentConformityChecked.uuid == "restored-uuid"
        assert self.systemComponentConformityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentConformityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentConformityChecked.checksum
        assert self.systemComponentConformityChecked.restore_identity({}) == False
        assert self.systemComponentConformityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentConformityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentConformityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentConformityChecked.clone()
            assert clone.uuid != self.systemComponentConformityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentConformityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentConformityChecked = self.build_systemComponentConformityChecked(readOnly=True)
        assert lockedSystemComponentConformityChecked.unlock() == True
        assert lockedSystemComponentConformityChecked.instanceVersion == 2
        assert lockedSystemComponentConformityChecked.unlock() == False
        assert lockedSystemComponentConformityChecked.instanceVersion == 2
