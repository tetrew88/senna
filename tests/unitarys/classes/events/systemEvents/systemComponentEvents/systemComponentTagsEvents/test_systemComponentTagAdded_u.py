"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagAdded import *

class Test_systemComponentTagAdded_u(unittest.TestCase):
    """
        testing class of the SystemComponentTagAdded

            attribute:
                systemComponentTagAdded: class to test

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

    def build_systemComponentTagAdded(self, readOnly: bool = False):
        return SystemComponentTagAdded(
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
            eventType="systemComponentTagAdded",
            event="system component tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagAdded",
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
            self.systemComponentTagAdded = self.build_systemComponentTagAdded()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentTagAdded, SystemComponentTagAdded)
        assert isinstance(self.systemComponentTagAdded, SystemComponentTagsEvent)
        assert isinstance(self.systemComponentTagAdded, SystemComponentEvent)
        assert isinstance(self.systemComponentTagAdded, ClassTagsEvent)
        assert isinstance(self.systemComponentTagAdded, ClassEvent)
        assert isinstance(self.systemComponentTagAdded, Event)
        assert isinstance(self.systemComponentTagAdded, MainClass)
        assert isinstance(self.systemComponentTagAdded, Exception)

        assert self.systemComponentTagAdded.id == 1
        assert self.systemComponentTagAdded.targetTag == "office"
        assert self.systemComponentTagAdded.tagAction == "added"
        assert self.systemComponentTagAdded.targetComponentName == "test component"
        assert self.systemComponentTagAdded.targetComponentType == "graphicCard"
        assert self.systemComponentTagAdded.targetSystemId == 7
        assert self.systemComponentTagAdded.targetId == 42
        assert self.systemComponentTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentTagAdded.targetClassName == "TestTarget"
        assert self.systemComponentTagAdded.targetClassId == 10
        assert self.systemComponentTagAdded.targetClassCode == 256
        assert self.systemComponentTagAdded.eventType == "systemComponentTagAdded"
        assert self.systemComponentTagAdded.event == "system component tag added"
        assert self.systemComponentTagAdded.classType == "SystemComponentTagAdded"
        assert self.systemComponentTagAdded.className == "SystemComponentTagAdded"
        assert self.systemComponentTagAdded.isConform == True

    def test_creation(self):
        defaultSystemComponentTagAdded = SystemComponentTagAdded()
        assert defaultSystemComponentTagAdded.id == 0
        assert defaultSystemComponentTagAdded.readOnly == True
        assert defaultSystemComponentTagAdded.targetTag == ""
        assert defaultSystemComponentTagAdded.tagAction == "added"
        assert defaultSystemComponentTagAdded.targetComponentName == ""
        assert defaultSystemComponentTagAdded.targetComponentType == ""
        assert defaultSystemComponentTagAdded.targetSystemId == 0
        assert defaultSystemComponentTagAdded.targetId == 0
        assert defaultSystemComponentTagAdded.targetClassUuid == ""
        assert defaultSystemComponentTagAdded.targetClassName == ""
        assert defaultSystemComponentTagAdded.targetClassId == 0
        assert defaultSystemComponentTagAdded.targetClassCode == 0
        assert defaultSystemComponentTagAdded.eventType == "systemComponentTagsEvent"
        assert defaultSystemComponentTagAdded.event == "system component tag added"
        assert defaultSystemComponentTagAdded.eventCode == 0
        assert defaultSystemComponentTagAdded.eventLevel == 0
        assert defaultSystemComponentTagAdded.classType == "SystemComponentTagAdded"
        assert defaultSystemComponentTagAdded.className == "SystemComponentTagAdded"
        assert defaultSystemComponentTagAdded.isConform == True

        with self.assertRaises(SystemComponentTagAdded):
            raise defaultSystemComponentTagAdded
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultSystemComponentTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemComponentTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentTagAdded
        with self.assertRaises(Event):
            raise defaultSystemComponentTagAdded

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
                SystemComponentTagAdded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentTagAdded.to_dict()
        createdSystemComponentTagAdded = SystemComponentTagAdded.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentTagAdded, SystemComponentTagAdded)
        assert createdSystemComponentTagAdded == self.systemComponentTagAdded
        assert createdSystemComponentTagAdded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentTagAdded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagAdded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentTagAdded = SystemComponentTagAdded.__init_from_json__(self.systemComponentTagAdded.to_json())
        assert isinstance(createdSystemComponentTagAdded, SystemComponentTagAdded)
        assert createdSystemComponentTagAdded == self.systemComponentTagAdded

        with self.assertRaises(TypeError):
            SystemComponentTagAdded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagAdded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentTagAdded = SystemComponentTagAdded.__init_from_bytes__(self.systemComponentTagAdded.to_bytes())
        assert isinstance(createdSystemComponentTagAdded, SystemComponentTagAdded)
        assert createdSystemComponentTagAdded == self.systemComponentTagAdded

        with self.assertRaises(TypeError):
            SystemComponentTagAdded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagAdded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentTagAdded, attributeName, newValue)
            assert getattr(self.systemComponentTagAdded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentTagAdded, attributeName, badValue)
            assert getattr(self.systemComponentTagAdded, attributeName) == newValue

            self.systemComponentTagAdded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentTagAdded, attributeName, newValue)
            self.systemComponentTagAdded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentTagAdded.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentTagAdded, attributeName)
            setattr(self.systemComponentTagAdded, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentTagAdded, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentTagAdded.check_attributes_conformity() == False
            assert self.systemComponentTagAdded.isConform == False
            assert str(self.systemComponentTagAdded) == NOT_CONFORM_TEXT

            setattr(self.systemComponentTagAdded, f"_{attributeName}", value)
            assert getattr(self.systemComponentTagAdded, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentTagAdded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentTagAdded.set_target_from_instance(source) == True
        assert self.systemComponentTagAdded.targetId == 55
        assert self.systemComponentTagAdded.targetClassUuid == source.uuid
        assert self.systemComponentTagAdded.targetClassName == source.className
        assert self.systemComponentTagAdded.targetClassId == 12
        assert self.systemComponentTagAdded.targetClassCode == 0x120
        assert self.systemComponentTagAdded.targetComponentName == source.componentName
        assert self.systemComponentTagAdded.targetComponentType == source.componentType
        assert self.systemComponentTagAdded.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagAdded.set_target_from_instance(badSource) == False
        assert self.systemComponentTagAdded.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagAdded.set_target_from_instance(source) == False

        self.systemComponentTagAdded.lock()
        assert self.systemComponentTagAdded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentTagAdded.set_target_from_component(source) == True
        assert self.systemComponentTagAdded.targetId == 55
        assert self.systemComponentTagAdded.targetClassUuid == source.uuid
        assert self.systemComponentTagAdded.targetClassName == source.className
        assert self.systemComponentTagAdded.targetClassId == 12
        assert self.systemComponentTagAdded.targetClassCode == 0x120
        assert self.systemComponentTagAdded.targetComponentName == source.componentName
        assert self.systemComponentTagAdded.targetComponentType == source.componentType
        assert self.systemComponentTagAdded.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagAdded.set_target_from_component(badSource) == False
        assert self.systemComponentTagAdded.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagAdded.set_target_from_component(source) == False

        self.systemComponentTagAdded.lock()
        assert self.systemComponentTagAdded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentTagAdded.update({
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
        assert self.systemComponentTagAdded.targetTag == "home"
        assert self.systemComponentTagAdded.tagAction == "removed"
        assert self.systemComponentTagAdded.targetComponentName == "new component"
        assert self.systemComponentTagAdded.targetComponentType == "soundCard"
        assert self.systemComponentTagAdded.targetSystemId == 8
        assert self.systemComponentTagAdded.targetId == 43
        assert self.systemComponentTagAdded.targetClassUuid == "new-target-uuid"
        assert self.systemComponentTagAdded.targetClassName == "NewTarget"
        assert self.systemComponentTagAdded.targetClassId == 11
        assert self.systemComponentTagAdded.targetClassCode == 257
        assert self.systemComponentTagAdded.description == "updated"

        assert self.systemComponentTagAdded.update({"unknownKey": 1}) == False
        assert self.systemComponentTagAdded.update("not_a_dict") == False
        assert self.systemComponentTagAdded.update({"readOnly": True}) == True
        assert self.systemComponentTagAdded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentTagAdded.to_dict()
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
        assert data["checksum"] == self.systemComponentTagAdded.checksum
        assert "checksum" not in self.systemComponentTagAdded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentTagAdded(readOnly=False)
        assert target.from_dict(self.systemComponentTagAdded.to_dict()) == True
        assert target == self.systemComponentTagAdded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentTagAdded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentTagAdded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentTagAdded)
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
        assert self.systemComponentTagAdded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentTagAdded.uuid == "restored-uuid"
        assert self.systemComponentTagAdded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentTagAdded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentTagAdded.checksum
        assert self.systemComponentTagAdded.restore_identity({}) == False
        assert self.systemComponentTagAdded.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentTagAdded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentTagAdded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentTagAdded.clone()
            assert clone.uuid != self.systemComponentTagAdded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentTagAdded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentTagAdded = self.build_systemComponentTagAdded(readOnly=True)
        assert lockedSystemComponentTagAdded.unlock() == True
        assert lockedSystemComponentTagAdded.instanceVersion == 2
        assert lockedSystemComponentTagAdded.unlock() == False
        assert lockedSystemComponentTagAdded.instanceVersion == 2
