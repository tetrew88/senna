"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsUpdated import *

class Test_systemComponentTagsUpdated_u(unittest.TestCase):
    """
        testing class of the SystemComponentTagsUpdated

            attribute:
                systemComponentTagsUpdated: class to test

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

    def build_systemComponentTagsUpdated(self, readOnly: bool = False):
        return SystemComponentTagsUpdated(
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
            eventType="systemComponentTagsUpdated",
            event="system component tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagsUpdated",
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
            self.systemComponentTagsUpdated = self.build_systemComponentTagsUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentTagsUpdated, SystemComponentTagsUpdated)
        assert isinstance(self.systemComponentTagsUpdated, SystemComponentTagsEvent)
        assert isinstance(self.systemComponentTagsUpdated, SystemComponentEvent)
        assert isinstance(self.systemComponentTagsUpdated, ClassTagsEvent)
        assert isinstance(self.systemComponentTagsUpdated, ClassEvent)
        assert isinstance(self.systemComponentTagsUpdated, Event)
        assert isinstance(self.systemComponentTagsUpdated, MainClass)
        assert isinstance(self.systemComponentTagsUpdated, Exception)

        assert self.systemComponentTagsUpdated.id == 1
        assert self.systemComponentTagsUpdated.targetTag == "office"
        assert self.systemComponentTagsUpdated.tagAction == "added"
        assert self.systemComponentTagsUpdated.targetComponentName == "test component"
        assert self.systemComponentTagsUpdated.targetComponentType == "graphicCard"
        assert self.systemComponentTagsUpdated.targetSystemId == 7
        assert self.systemComponentTagsUpdated.targetId == 42
        assert self.systemComponentTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentTagsUpdated.targetClassName == "TestTarget"
        assert self.systemComponentTagsUpdated.targetClassId == 10
        assert self.systemComponentTagsUpdated.targetClassCode == 256
        assert self.systemComponentTagsUpdated.eventType == "systemComponentTagsUpdated"
        assert self.systemComponentTagsUpdated.event == "system component tags updated"
        assert self.systemComponentTagsUpdated.classType == "SystemComponentTagsUpdated"
        assert self.systemComponentTagsUpdated.className == "SystemComponentTagsUpdated"
        assert self.systemComponentTagsUpdated.isConform == True

    def test_creation(self):
        defaultSystemComponentTagsUpdated = SystemComponentTagsUpdated()
        assert defaultSystemComponentTagsUpdated.id == 0
        assert defaultSystemComponentTagsUpdated.readOnly == True
        assert defaultSystemComponentTagsUpdated.targetTag == ""
        assert defaultSystemComponentTagsUpdated.tagAction == "updated"
        assert defaultSystemComponentTagsUpdated.targetComponentName == ""
        assert defaultSystemComponentTagsUpdated.targetComponentType == ""
        assert defaultSystemComponentTagsUpdated.targetSystemId == 0
        assert defaultSystemComponentTagsUpdated.targetId == 0
        assert defaultSystemComponentTagsUpdated.targetClassUuid == ""
        assert defaultSystemComponentTagsUpdated.targetClassName == ""
        assert defaultSystemComponentTagsUpdated.targetClassId == 0
        assert defaultSystemComponentTagsUpdated.targetClassCode == 0
        assert defaultSystemComponentTagsUpdated.eventType == "systemComponentTagsEvent"
        assert defaultSystemComponentTagsUpdated.event == "system component tags updated"
        assert defaultSystemComponentTagsUpdated.eventCode == 0
        assert defaultSystemComponentTagsUpdated.eventLevel == 0
        assert defaultSystemComponentTagsUpdated.classType == "SystemComponentTagsUpdated"
        assert defaultSystemComponentTagsUpdated.className == "SystemComponentTagsUpdated"
        assert defaultSystemComponentTagsUpdated.isConform == True

        with self.assertRaises(SystemComponentTagsUpdated):
            raise defaultSystemComponentTagsUpdated
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultSystemComponentTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemComponentTagsUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentTagsUpdated
        with self.assertRaises(Event):
            raise defaultSystemComponentTagsUpdated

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
                SystemComponentTagsUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentTagsUpdated.to_dict()
        createdSystemComponentTagsUpdated = SystemComponentTagsUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentTagsUpdated, SystemComponentTagsUpdated)
        assert createdSystemComponentTagsUpdated == self.systemComponentTagsUpdated
        assert createdSystemComponentTagsUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentTagsUpdated = SystemComponentTagsUpdated.__init_from_json__(self.systemComponentTagsUpdated.to_json())
        assert isinstance(createdSystemComponentTagsUpdated, SystemComponentTagsUpdated)
        assert createdSystemComponentTagsUpdated == self.systemComponentTagsUpdated

        with self.assertRaises(TypeError):
            SystemComponentTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentTagsUpdated = SystemComponentTagsUpdated.__init_from_bytes__(self.systemComponentTagsUpdated.to_bytes())
        assert isinstance(createdSystemComponentTagsUpdated, SystemComponentTagsUpdated)
        assert createdSystemComponentTagsUpdated == self.systemComponentTagsUpdated

        with self.assertRaises(TypeError):
            SystemComponentTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentTagsUpdated, attributeName, newValue)
            assert getattr(self.systemComponentTagsUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentTagsUpdated, attributeName, badValue)
            assert getattr(self.systemComponentTagsUpdated, attributeName) == newValue

            self.systemComponentTagsUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentTagsUpdated, attributeName, newValue)
            self.systemComponentTagsUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentTagsUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentTagsUpdated, attributeName)
            setattr(self.systemComponentTagsUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentTagsUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentTagsUpdated.check_attributes_conformity() == False
            assert self.systemComponentTagsUpdated.isConform == False
            assert str(self.systemComponentTagsUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemComponentTagsUpdated, f"_{attributeName}", value)
            assert getattr(self.systemComponentTagsUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentTagsUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentTagsUpdated.set_target_from_instance(source) == True
        assert self.systemComponentTagsUpdated.targetId == 55
        assert self.systemComponentTagsUpdated.targetClassUuid == source.uuid
        assert self.systemComponentTagsUpdated.targetClassName == source.className
        assert self.systemComponentTagsUpdated.targetClassId == 12
        assert self.systemComponentTagsUpdated.targetClassCode == 0x120
        assert self.systemComponentTagsUpdated.targetComponentName == source.componentName
        assert self.systemComponentTagsUpdated.targetComponentType == source.componentType
        assert self.systemComponentTagsUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagsUpdated.set_target_from_instance(badSource) == False
        assert self.systemComponentTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagsUpdated.set_target_from_instance(source) == False

        self.systemComponentTagsUpdated.lock()
        assert self.systemComponentTagsUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentTagsUpdated.set_target_from_component(source) == True
        assert self.systemComponentTagsUpdated.targetId == 55
        assert self.systemComponentTagsUpdated.targetClassUuid == source.uuid
        assert self.systemComponentTagsUpdated.targetClassName == source.className
        assert self.systemComponentTagsUpdated.targetClassId == 12
        assert self.systemComponentTagsUpdated.targetClassCode == 0x120
        assert self.systemComponentTagsUpdated.targetComponentName == source.componentName
        assert self.systemComponentTagsUpdated.targetComponentType == source.componentType
        assert self.systemComponentTagsUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagsUpdated.set_target_from_component(badSource) == False
        assert self.systemComponentTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagsUpdated.set_target_from_component(source) == False

        self.systemComponentTagsUpdated.lock()
        assert self.systemComponentTagsUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentTagsUpdated.update({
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
        assert self.systemComponentTagsUpdated.targetTag == "home"
        assert self.systemComponentTagsUpdated.tagAction == "removed"
        assert self.systemComponentTagsUpdated.targetComponentName == "new component"
        assert self.systemComponentTagsUpdated.targetComponentType == "soundCard"
        assert self.systemComponentTagsUpdated.targetSystemId == 8
        assert self.systemComponentTagsUpdated.targetId == 43
        assert self.systemComponentTagsUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemComponentTagsUpdated.targetClassName == "NewTarget"
        assert self.systemComponentTagsUpdated.targetClassId == 11
        assert self.systemComponentTagsUpdated.targetClassCode == 257
        assert self.systemComponentTagsUpdated.description == "updated"

        assert self.systemComponentTagsUpdated.update({"unknownKey": 1}) == False
        assert self.systemComponentTagsUpdated.update("not_a_dict") == False
        assert self.systemComponentTagsUpdated.update({"readOnly": True}) == True
        assert self.systemComponentTagsUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentTagsUpdated.to_dict()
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
        assert data["checksum"] == self.systemComponentTagsUpdated.checksum
        assert "checksum" not in self.systemComponentTagsUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentTagsUpdated(readOnly=False)
        assert target.from_dict(self.systemComponentTagsUpdated.to_dict()) == True
        assert target == self.systemComponentTagsUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentTagsUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentTagsUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentTagsUpdated)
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
        assert self.systemComponentTagsUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentTagsUpdated.uuid == "restored-uuid"
        assert self.systemComponentTagsUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentTagsUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentTagsUpdated.checksum
        assert self.systemComponentTagsUpdated.restore_identity({}) == False
        assert self.systemComponentTagsUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentTagsUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentTagsUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentTagsUpdated.clone()
            assert clone.uuid != self.systemComponentTagsUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentTagsUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentTagsUpdated = self.build_systemComponentTagsUpdated(readOnly=True)
        assert lockedSystemComponentTagsUpdated.unlock() == True
        assert lockedSystemComponentTagsUpdated.instanceVersion == 2
        assert lockedSystemComponentTagsUpdated.unlock() == False
        assert lockedSystemComponentTagsUpdated.instanceVersion == 2
