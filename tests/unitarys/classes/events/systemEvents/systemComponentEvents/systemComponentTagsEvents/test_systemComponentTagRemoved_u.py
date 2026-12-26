"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagRemoved import *

class Test_systemComponentTagRemoved_u(unittest.TestCase):
    """
        testing class of the SystemComponentTagRemoved

            attribute:
                systemComponentTagRemoved: class to test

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

    def build_systemComponentTagRemoved(self, readOnly: bool = False):
        return SystemComponentTagRemoved(
            id=1,
            targetTag="office",
            tagAction="added",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentTagRemoved",
            event="system component tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagRemoved",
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
            self.systemComponentTagRemoved = self.build_systemComponentTagRemoved()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentTagRemoved, SystemComponentTagRemoved)
        assert isinstance(self.systemComponentTagRemoved, SystemComponentTagsEvent)
        assert isinstance(self.systemComponentTagRemoved, SystemComponentEvent)
        assert isinstance(self.systemComponentTagRemoved, ClassTagsEvent)
        assert isinstance(self.systemComponentTagRemoved, ClassEvent)
        assert isinstance(self.systemComponentTagRemoved, Event)
        assert isinstance(self.systemComponentTagRemoved, MainClass)
        assert isinstance(self.systemComponentTagRemoved, Exception)

        assert self.systemComponentTagRemoved.id == 1
        assert self.systemComponentTagRemoved.targetTag == "office"
        assert self.systemComponentTagRemoved.tagAction == "added"
        assert self.systemComponentTagRemoved.targetComponentName == "test component"
        assert self.systemComponentTagRemoved.targetComponentType == "graphicCard"
        assert self.systemComponentTagRemoved.targetSystemId == 7
        assert self.systemComponentTagRemoved.targetId == 42
        assert self.systemComponentTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentTagRemoved.targetClassName == "TestTarget"
        assert self.systemComponentTagRemoved.targetClassId == 10
        assert self.systemComponentTagRemoved.targetClassCode == 256
        assert self.systemComponentTagRemoved.eventType == "systemComponentTagRemoved"
        assert self.systemComponentTagRemoved.event == "system component tag removed"
        assert self.systemComponentTagRemoved.classType == "SystemComponentTagRemoved"
        assert self.systemComponentTagRemoved.className == "SystemComponentTagRemoved"
        assert self.systemComponentTagRemoved.isConform == True

    def test_creation(self):
        defaultSystemComponentTagRemoved = SystemComponentTagRemoved()
        assert defaultSystemComponentTagRemoved.id == 0
        assert defaultSystemComponentTagRemoved.readOnly == True
        assert defaultSystemComponentTagRemoved.targetTag == ""
        assert defaultSystemComponentTagRemoved.tagAction == "removed"
        assert defaultSystemComponentTagRemoved.targetComponentName == ""
        assert defaultSystemComponentTagRemoved.targetComponentType == ""
        assert defaultSystemComponentTagRemoved.targetSystemId == 0
        assert defaultSystemComponentTagRemoved.targetId == 0
        assert defaultSystemComponentTagRemoved.targetClassUuid == ""
        assert defaultSystemComponentTagRemoved.targetClassName == ""
        assert defaultSystemComponentTagRemoved.targetClassId == 0
        assert defaultSystemComponentTagRemoved.targetClassCode == 0
        assert defaultSystemComponentTagRemoved.eventType == "systemComponentTagsEvent"
        assert defaultSystemComponentTagRemoved.event == "system component tag removed"
        assert defaultSystemComponentTagRemoved.eventCode == 0
        assert defaultSystemComponentTagRemoved.eventLevel == 0
        assert defaultSystemComponentTagRemoved.classType == "SystemComponentTagRemoved"
        assert defaultSystemComponentTagRemoved.className == "SystemComponentTagRemoved"
        assert defaultSystemComponentTagRemoved.isConform == True

        with self.assertRaises(SystemComponentTagRemoved):
            raise defaultSystemComponentTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultSystemComponentTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemComponentTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentTagRemoved
        with self.assertRaises(Event):
            raise defaultSystemComponentTagRemoved

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                SystemComponentTagRemoved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentTagRemoved.to_dict()
        createdSystemComponentTagRemoved = SystemComponentTagRemoved.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentTagRemoved, SystemComponentTagRemoved)
        assert createdSystemComponentTagRemoved == self.systemComponentTagRemoved
        assert createdSystemComponentTagRemoved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentTagRemoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagRemoved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentTagRemoved = SystemComponentTagRemoved.__init_from_json__(self.systemComponentTagRemoved.to_json())
        assert isinstance(createdSystemComponentTagRemoved, SystemComponentTagRemoved)
        assert createdSystemComponentTagRemoved == self.systemComponentTagRemoved

        with self.assertRaises(TypeError):
            SystemComponentTagRemoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagRemoved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentTagRemoved = SystemComponentTagRemoved.__init_from_bytes__(self.systemComponentTagRemoved.to_bytes())
        assert isinstance(createdSystemComponentTagRemoved, SystemComponentTagRemoved)
        assert createdSystemComponentTagRemoved == self.systemComponentTagRemoved

        with self.assertRaises(TypeError):
            SystemComponentTagRemoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagRemoved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentTagRemoved, attributeName, newValue)
            assert getattr(self.systemComponentTagRemoved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentTagRemoved, attributeName, badValue)
            assert getattr(self.systemComponentTagRemoved, attributeName) == newValue

            self.systemComponentTagRemoved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentTagRemoved, attributeName, newValue)
            self.systemComponentTagRemoved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentTagRemoved.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentTagRemoved, attributeName)
            setattr(self.systemComponentTagRemoved, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentTagRemoved, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentTagRemoved.check_attributes_conformity() == False
            assert self.systemComponentTagRemoved.isConform == False
            assert str(self.systemComponentTagRemoved) == NOT_CONFORM_TEXT

            setattr(self.systemComponentTagRemoved, f"_{attributeName}", value)
            assert getattr(self.systemComponentTagRemoved, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentTagRemoved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentTagRemoved.set_target_from_instance(source) == True
        assert self.systemComponentTagRemoved.targetId == 55
        assert self.systemComponentTagRemoved.targetClassUuid == source.uuid
        assert self.systemComponentTagRemoved.targetClassName == source.className
        assert self.systemComponentTagRemoved.targetClassId == 12
        assert self.systemComponentTagRemoved.targetClassCode == 0x120
        assert self.systemComponentTagRemoved.targetComponentName == source.componentName
        assert self.systemComponentTagRemoved.targetComponentType == source.componentType
        assert self.systemComponentTagRemoved.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagRemoved.set_target_from_instance(badSource) == False
        assert self.systemComponentTagRemoved.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagRemoved.set_target_from_instance(source) == False

        self.systemComponentTagRemoved.lock()
        assert self.systemComponentTagRemoved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentTagRemoved.set_target_from_component(source) == True
        assert self.systemComponentTagRemoved.targetId == 55
        assert self.systemComponentTagRemoved.targetClassUuid == source.uuid
        assert self.systemComponentTagRemoved.targetClassName == source.className
        assert self.systemComponentTagRemoved.targetClassId == 12
        assert self.systemComponentTagRemoved.targetClassCode == 0x120
        assert self.systemComponentTagRemoved.targetComponentName == source.componentName
        assert self.systemComponentTagRemoved.targetComponentType == source.componentType
        assert self.systemComponentTagRemoved.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagRemoved.set_target_from_component(badSource) == False
        assert self.systemComponentTagRemoved.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagRemoved.set_target_from_component(source) == False

        self.systemComponentTagRemoved.lock()
        assert self.systemComponentTagRemoved.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentTagRemoved.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.systemComponentTagRemoved.targetTag == "home"
        assert self.systemComponentTagRemoved.tagAction == "removed"
        assert self.systemComponentTagRemoved.targetComponentName == "new component"
        assert self.systemComponentTagRemoved.targetComponentType == "soundCard"
        assert self.systemComponentTagRemoved.targetSystemId == 8
        assert self.systemComponentTagRemoved.targetId == 43
        assert self.systemComponentTagRemoved.targetClassUuid == "new-target-uuid"
        assert self.systemComponentTagRemoved.targetClassName == "NewTarget"
        assert self.systemComponentTagRemoved.targetClassId == 11
        assert self.systemComponentTagRemoved.targetClassCode == 257
        assert self.systemComponentTagRemoved.description == "updated"

        assert self.systemComponentTagRemoved.update({"unknownKey": 1}) == False
        assert self.systemComponentTagRemoved.update("not_a_dict") == False
        assert self.systemComponentTagRemoved.update({"readOnly": True}) == True
        assert self.systemComponentTagRemoved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentTagRemoved.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentTagRemoved.checksum
        assert "checksum" not in self.systemComponentTagRemoved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentTagRemoved(readOnly=False)
        assert target.from_dict(self.systemComponentTagRemoved.to_dict()) == True
        assert target == self.systemComponentTagRemoved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentTagRemoved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentTagRemoved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentTagRemoved)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.systemComponentTagRemoved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentTagRemoved.uuid == "restored-uuid"
        assert self.systemComponentTagRemoved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentTagRemoved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentTagRemoved.checksum
        assert self.systemComponentTagRemoved.restore_identity({}) == False
        assert self.systemComponentTagRemoved.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentTagRemoved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentTagRemoved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentTagRemoved.clone()
            assert clone.uuid != self.systemComponentTagRemoved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentTagRemoved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentTagRemoved = self.build_systemComponentTagRemoved(readOnly=True)
        assert lockedSystemComponentTagRemoved.unlock() == True
        assert lockedSystemComponentTagRemoved.instanceVersion == 2
        assert lockedSystemComponentTagRemoved.unlock() == False
        assert lockedSystemComponentTagRemoved.instanceVersion == 2
