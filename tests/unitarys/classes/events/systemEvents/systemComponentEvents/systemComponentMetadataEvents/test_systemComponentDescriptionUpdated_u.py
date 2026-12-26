"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentDescriptionUpdated import *

class Test_systemComponentDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the SystemComponentDescriptionUpdated

            attribute:
                systemComponentDescriptionUpdated: class to test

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

    def build_systemComponentDescriptionUpdated(self, readOnly: bool = False):
        return SystemComponentDescriptionUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentDescriptionUpdated",
            event="system component description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentDescriptionUpdated",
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
            self.systemComponentDescriptionUpdated = self.build_systemComponentDescriptionUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentDescriptionUpdated, SystemComponentDescriptionUpdated)
        assert isinstance(self.systemComponentDescriptionUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.systemComponentDescriptionUpdated, SystemComponentEvent)
        assert isinstance(self.systemComponentDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.systemComponentDescriptionUpdated, ClassEvent)
        assert isinstance(self.systemComponentDescriptionUpdated, Event)
        assert isinstance(self.systemComponentDescriptionUpdated, MainClass)
        assert isinstance(self.systemComponentDescriptionUpdated, Exception)

        assert self.systemComponentDescriptionUpdated.id == 1
        assert self.systemComponentDescriptionUpdated.modifiedKeys == ["description"]
        assert self.systemComponentDescriptionUpdated.metadataField == "description"
        assert self.systemComponentDescriptionUpdated.targetComponentName == "test component"
        assert self.systemComponentDescriptionUpdated.targetComponentType == "graphicCard"
        assert self.systemComponentDescriptionUpdated.targetSystemId == 7
        assert self.systemComponentDescriptionUpdated.targetId == 42
        assert self.systemComponentDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentDescriptionUpdated.targetClassName == "TestTarget"
        assert self.systemComponentDescriptionUpdated.targetClassId == 10
        assert self.systemComponentDescriptionUpdated.targetClassCode == 256
        assert self.systemComponentDescriptionUpdated.eventType == "systemComponentDescriptionUpdated"
        assert self.systemComponentDescriptionUpdated.event == "system component description updated"
        assert self.systemComponentDescriptionUpdated.classType == "SystemComponentDescriptionUpdated"
        assert self.systemComponentDescriptionUpdated.className == "SystemComponentDescriptionUpdated"
        assert self.systemComponentDescriptionUpdated.isConform == True

    def test_creation(self):
        defaultSystemComponentDescriptionUpdated = SystemComponentDescriptionUpdated()
        assert defaultSystemComponentDescriptionUpdated.id == 0
        assert defaultSystemComponentDescriptionUpdated.readOnly == True
        assert defaultSystemComponentDescriptionUpdated.modifiedKeys == []
        assert defaultSystemComponentDescriptionUpdated.metadataField == "description"
        assert defaultSystemComponentDescriptionUpdated.targetComponentName == ""
        assert defaultSystemComponentDescriptionUpdated.targetComponentType == ""
        assert defaultSystemComponentDescriptionUpdated.targetSystemId == 0
        assert defaultSystemComponentDescriptionUpdated.targetId == 0
        assert defaultSystemComponentDescriptionUpdated.targetClassUuid == ""
        assert defaultSystemComponentDescriptionUpdated.targetClassName == ""
        assert defaultSystemComponentDescriptionUpdated.targetClassId == 0
        assert defaultSystemComponentDescriptionUpdated.targetClassCode == 0
        assert defaultSystemComponentDescriptionUpdated.eventType == "systemComponentMetadataEvent"
        assert defaultSystemComponentDescriptionUpdated.event == "system component description updated"
        assert defaultSystemComponentDescriptionUpdated.eventCode == 0
        assert defaultSystemComponentDescriptionUpdated.eventLevel == 0
        assert defaultSystemComponentDescriptionUpdated.classType == "SystemComponentDescriptionUpdated"
        assert defaultSystemComponentDescriptionUpdated.className == "SystemComponentDescriptionUpdated"
        assert defaultSystemComponentDescriptionUpdated.isConform == True

        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise defaultSystemComponentDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemComponentDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentDescriptionUpdated
        with self.assertRaises(Event):
            raise defaultSystemComponentDescriptionUpdated

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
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
                SystemComponentDescriptionUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentDescriptionUpdated.to_dict()
        createdSystemComponentDescriptionUpdated = SystemComponentDescriptionUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentDescriptionUpdated, SystemComponentDescriptionUpdated)
        assert createdSystemComponentDescriptionUpdated == self.systemComponentDescriptionUpdated
        assert createdSystemComponentDescriptionUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentDescriptionUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentDescriptionUpdated = SystemComponentDescriptionUpdated.__init_from_json__(self.systemComponentDescriptionUpdated.to_json())
        assert isinstance(createdSystemComponentDescriptionUpdated, SystemComponentDescriptionUpdated)
        assert createdSystemComponentDescriptionUpdated == self.systemComponentDescriptionUpdated

        with self.assertRaises(TypeError):
            SystemComponentDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentDescriptionUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentDescriptionUpdated = SystemComponentDescriptionUpdated.__init_from_bytes__(self.systemComponentDescriptionUpdated.to_bytes())
        assert isinstance(createdSystemComponentDescriptionUpdated, SystemComponentDescriptionUpdated)
        assert createdSystemComponentDescriptionUpdated == self.systemComponentDescriptionUpdated

        with self.assertRaises(TypeError):
            SystemComponentDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentDescriptionUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("modifiedKeys", ["tags"], "bad_list"),
            ("metadataField", "tags", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentDescriptionUpdated, attributeName, newValue)
            assert getattr(self.systemComponentDescriptionUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentDescriptionUpdated, attributeName, badValue)
            assert getattr(self.systemComponentDescriptionUpdated, attributeName) == newValue

            self.systemComponentDescriptionUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentDescriptionUpdated, attributeName, newValue)
            self.systemComponentDescriptionUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentDescriptionUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentDescriptionUpdated, attributeName)
            setattr(self.systemComponentDescriptionUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentDescriptionUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentDescriptionUpdated.check_attributes_conformity() == False
            assert self.systemComponentDescriptionUpdated.isConform == False
            assert str(self.systemComponentDescriptionUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemComponentDescriptionUpdated, f"_{attributeName}", value)
            assert getattr(self.systemComponentDescriptionUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentDescriptionUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentDescriptionUpdated.set_target_from_instance(source) == True
        assert self.systemComponentDescriptionUpdated.targetId == 55
        assert self.systemComponentDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemComponentDescriptionUpdated.targetClassName == source.className
        assert self.systemComponentDescriptionUpdated.targetClassId == 12
        assert self.systemComponentDescriptionUpdated.targetClassCode == 0x120
        assert self.systemComponentDescriptionUpdated.targetComponentName == source.componentName
        assert self.systemComponentDescriptionUpdated.targetComponentType == source.componentType
        assert self.systemComponentDescriptionUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentDescriptionUpdated.set_target_from_instance(badSource) == False
        assert self.systemComponentDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentDescriptionUpdated.set_target_from_instance(source) == False

        self.systemComponentDescriptionUpdated.lock()
        assert self.systemComponentDescriptionUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentDescriptionUpdated.set_target_from_component(source) == True
        assert self.systemComponentDescriptionUpdated.targetId == 55
        assert self.systemComponentDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemComponentDescriptionUpdated.targetClassName == source.className
        assert self.systemComponentDescriptionUpdated.targetClassId == 12
        assert self.systemComponentDescriptionUpdated.targetClassCode == 0x120
        assert self.systemComponentDescriptionUpdated.targetComponentName == source.componentName
        assert self.systemComponentDescriptionUpdated.targetComponentType == source.componentType
        assert self.systemComponentDescriptionUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentDescriptionUpdated.set_target_from_component(badSource) == False
        assert self.systemComponentDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentDescriptionUpdated.set_target_from_component(source) == False

        self.systemComponentDescriptionUpdated.lock()
        assert self.systemComponentDescriptionUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentDescriptionUpdated.update({
            "modifiedKeys": ["tags"],
            "metadataField": "tags",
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
        assert self.systemComponentDescriptionUpdated.modifiedKeys == ["tags"]
        assert self.systemComponentDescriptionUpdated.metadataField == "tags"
        assert self.systemComponentDescriptionUpdated.targetComponentName == "new component"
        assert self.systemComponentDescriptionUpdated.targetComponentType == "soundCard"
        assert self.systemComponentDescriptionUpdated.targetSystemId == 8
        assert self.systemComponentDescriptionUpdated.targetId == 43
        assert self.systemComponentDescriptionUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemComponentDescriptionUpdated.targetClassName == "NewTarget"
        assert self.systemComponentDescriptionUpdated.targetClassId == 11
        assert self.systemComponentDescriptionUpdated.targetClassCode == 257
        assert self.systemComponentDescriptionUpdated.description == "updated"

        assert self.systemComponentDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.systemComponentDescriptionUpdated.update("not_a_dict") == False
        assert self.systemComponentDescriptionUpdated.update({"readOnly": True}) == True
        assert self.systemComponentDescriptionUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentDescriptionUpdated.to_dict()
        assert data["modifiedKeys"] == ["description"]
        assert data["metadataField"] == "description"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentDescriptionUpdated.checksum
        assert "checksum" not in self.systemComponentDescriptionUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentDescriptionUpdated(readOnly=False)
        assert target.from_dict(self.systemComponentDescriptionUpdated.to_dict()) == True
        assert target == self.systemComponentDescriptionUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentDescriptionUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentDescriptionUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentDescriptionUpdated)
        assert "metadataField: description" in text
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
        assert self.systemComponentDescriptionUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentDescriptionUpdated.uuid == "restored-uuid"
        assert self.systemComponentDescriptionUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentDescriptionUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentDescriptionUpdated.checksum
        assert self.systemComponentDescriptionUpdated.restore_identity({}) == False
        assert self.systemComponentDescriptionUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentDescriptionUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentDescriptionUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentDescriptionUpdated.clone()
            assert clone.uuid != self.systemComponentDescriptionUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentDescriptionUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentDescriptionUpdated = self.build_systemComponentDescriptionUpdated(readOnly=True)
        assert lockedSystemComponentDescriptionUpdated.unlock() == True
        assert lockedSystemComponentDescriptionUpdated.instanceVersion == 2
        assert lockedSystemComponentDescriptionUpdated.unlock() == False
        assert lockedSystemComponentDescriptionUpdated.instanceVersion == 2
