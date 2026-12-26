"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentSourceNameUpdated import *

class Test_systemComponentSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the SystemComponentSourceNameUpdated

            attribute:
                systemComponentSourceNameUpdated: class to test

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

    def build_systemComponentSourceNameUpdated(self, readOnly: bool = False):
        return SystemComponentSourceNameUpdated(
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
            eventType="systemComponentSourceNameUpdated",
            event="system component source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSourceNameUpdated",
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
            self.systemComponentSourceNameUpdated = self.build_systemComponentSourceNameUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentSourceNameUpdated, SystemComponentSourceNameUpdated)
        assert isinstance(self.systemComponentSourceNameUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.systemComponentSourceNameUpdated, SystemComponentEvent)
        assert isinstance(self.systemComponentSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.systemComponentSourceNameUpdated, ClassEvent)
        assert isinstance(self.systemComponentSourceNameUpdated, Event)
        assert isinstance(self.systemComponentSourceNameUpdated, MainClass)
        assert isinstance(self.systemComponentSourceNameUpdated, Exception)

        assert self.systemComponentSourceNameUpdated.id == 1
        assert self.systemComponentSourceNameUpdated.modifiedKeys == ["description"]
        assert self.systemComponentSourceNameUpdated.metadataField == "description"
        assert self.systemComponentSourceNameUpdated.targetComponentName == "test component"
        assert self.systemComponentSourceNameUpdated.targetComponentType == "graphicCard"
        assert self.systemComponentSourceNameUpdated.targetSystemId == 7
        assert self.systemComponentSourceNameUpdated.targetId == 42
        assert self.systemComponentSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentSourceNameUpdated.targetClassName == "TestTarget"
        assert self.systemComponentSourceNameUpdated.targetClassId == 10
        assert self.systemComponentSourceNameUpdated.targetClassCode == 256
        assert self.systemComponentSourceNameUpdated.eventType == "systemComponentSourceNameUpdated"
        assert self.systemComponentSourceNameUpdated.event == "system component source name updated"
        assert self.systemComponentSourceNameUpdated.classType == "SystemComponentSourceNameUpdated"
        assert self.systemComponentSourceNameUpdated.className == "SystemComponentSourceNameUpdated"
        assert self.systemComponentSourceNameUpdated.isConform == True

    def test_creation(self):
        defaultSystemComponentSourceNameUpdated = SystemComponentSourceNameUpdated()
        assert defaultSystemComponentSourceNameUpdated.id == 0
        assert defaultSystemComponentSourceNameUpdated.readOnly == True
        assert defaultSystemComponentSourceNameUpdated.modifiedKeys == []
        assert defaultSystemComponentSourceNameUpdated.metadataField == "sourceName"
        assert defaultSystemComponentSourceNameUpdated.targetComponentName == ""
        assert defaultSystemComponentSourceNameUpdated.targetComponentType == ""
        assert defaultSystemComponentSourceNameUpdated.targetSystemId == 0
        assert defaultSystemComponentSourceNameUpdated.targetId == 0
        assert defaultSystemComponentSourceNameUpdated.targetClassUuid == ""
        assert defaultSystemComponentSourceNameUpdated.targetClassName == ""
        assert defaultSystemComponentSourceNameUpdated.targetClassId == 0
        assert defaultSystemComponentSourceNameUpdated.targetClassCode == 0
        assert defaultSystemComponentSourceNameUpdated.eventType == "systemComponentMetadataEvent"
        assert defaultSystemComponentSourceNameUpdated.event == "system component source name updated"
        assert defaultSystemComponentSourceNameUpdated.eventCode == 0
        assert defaultSystemComponentSourceNameUpdated.eventLevel == 0
        assert defaultSystemComponentSourceNameUpdated.classType == "SystemComponentSourceNameUpdated"
        assert defaultSystemComponentSourceNameUpdated.className == "SystemComponentSourceNameUpdated"
        assert defaultSystemComponentSourceNameUpdated.isConform == True

        with self.assertRaises(SystemComponentSourceNameUpdated):
            raise defaultSystemComponentSourceNameUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemComponentSourceNameUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentSourceNameUpdated
        with self.assertRaises(Event):
            raise defaultSystemComponentSourceNameUpdated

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
                SystemComponentSourceNameUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentSourceNameUpdated.to_dict()
        createdSystemComponentSourceNameUpdated = SystemComponentSourceNameUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentSourceNameUpdated, SystemComponentSourceNameUpdated)
        assert createdSystemComponentSourceNameUpdated == self.systemComponentSourceNameUpdated
        assert createdSystemComponentSourceNameUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentSourceNameUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentSourceNameUpdated = SystemComponentSourceNameUpdated.__init_from_json__(self.systemComponentSourceNameUpdated.to_json())
        assert isinstance(createdSystemComponentSourceNameUpdated, SystemComponentSourceNameUpdated)
        assert createdSystemComponentSourceNameUpdated == self.systemComponentSourceNameUpdated

        with self.assertRaises(TypeError):
            SystemComponentSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentSourceNameUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentSourceNameUpdated = SystemComponentSourceNameUpdated.__init_from_bytes__(self.systemComponentSourceNameUpdated.to_bytes())
        assert isinstance(createdSystemComponentSourceNameUpdated, SystemComponentSourceNameUpdated)
        assert createdSystemComponentSourceNameUpdated == self.systemComponentSourceNameUpdated

        with self.assertRaises(TypeError):
            SystemComponentSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentSourceNameUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentSourceNameUpdated, attributeName, newValue)
            assert getattr(self.systemComponentSourceNameUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentSourceNameUpdated, attributeName, badValue)
            assert getattr(self.systemComponentSourceNameUpdated, attributeName) == newValue

            self.systemComponentSourceNameUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentSourceNameUpdated, attributeName, newValue)
            self.systemComponentSourceNameUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentSourceNameUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentSourceNameUpdated, attributeName)
            setattr(self.systemComponentSourceNameUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentSourceNameUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentSourceNameUpdated.check_attributes_conformity() == False
            assert self.systemComponentSourceNameUpdated.isConform == False
            assert str(self.systemComponentSourceNameUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemComponentSourceNameUpdated, f"_{attributeName}", value)
            assert getattr(self.systemComponentSourceNameUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentSourceNameUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentSourceNameUpdated.set_target_from_instance(source) == True
        assert self.systemComponentSourceNameUpdated.targetId == 55
        assert self.systemComponentSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemComponentSourceNameUpdated.targetClassName == source.className
        assert self.systemComponentSourceNameUpdated.targetClassId == 12
        assert self.systemComponentSourceNameUpdated.targetClassCode == 0x120
        assert self.systemComponentSourceNameUpdated.targetComponentName == source.componentName
        assert self.systemComponentSourceNameUpdated.targetComponentType == source.componentType
        assert self.systemComponentSourceNameUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSourceNameUpdated.set_target_from_instance(badSource) == False
        assert self.systemComponentSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentSourceNameUpdated.set_target_from_instance(source) == False

        self.systemComponentSourceNameUpdated.lock()
        assert self.systemComponentSourceNameUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentSourceNameUpdated.set_target_from_component(source) == True
        assert self.systemComponentSourceNameUpdated.targetId == 55
        assert self.systemComponentSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemComponentSourceNameUpdated.targetClassName == source.className
        assert self.systemComponentSourceNameUpdated.targetClassId == 12
        assert self.systemComponentSourceNameUpdated.targetClassCode == 0x120
        assert self.systemComponentSourceNameUpdated.targetComponentName == source.componentName
        assert self.systemComponentSourceNameUpdated.targetComponentType == source.componentType
        assert self.systemComponentSourceNameUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSourceNameUpdated.set_target_from_component(badSource) == False
        assert self.systemComponentSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentSourceNameUpdated.set_target_from_component(source) == False

        self.systemComponentSourceNameUpdated.lock()
        assert self.systemComponentSourceNameUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentSourceNameUpdated.update({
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
        assert self.systemComponentSourceNameUpdated.modifiedKeys == ["tags"]
        assert self.systemComponentSourceNameUpdated.metadataField == "tags"
        assert self.systemComponentSourceNameUpdated.targetComponentName == "new component"
        assert self.systemComponentSourceNameUpdated.targetComponentType == "soundCard"
        assert self.systemComponentSourceNameUpdated.targetSystemId == 8
        assert self.systemComponentSourceNameUpdated.targetId == 43
        assert self.systemComponentSourceNameUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemComponentSourceNameUpdated.targetClassName == "NewTarget"
        assert self.systemComponentSourceNameUpdated.targetClassId == 11
        assert self.systemComponentSourceNameUpdated.targetClassCode == 257
        assert self.systemComponentSourceNameUpdated.description == "updated"

        assert self.systemComponentSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.systemComponentSourceNameUpdated.update("not_a_dict") == False
        assert self.systemComponentSourceNameUpdated.update({"readOnly": True}) == True
        assert self.systemComponentSourceNameUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentSourceNameUpdated.to_dict()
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
        assert data["checksum"] == self.systemComponentSourceNameUpdated.checksum
        assert "checksum" not in self.systemComponentSourceNameUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentSourceNameUpdated(readOnly=False)
        assert target.from_dict(self.systemComponentSourceNameUpdated.to_dict()) == True
        assert target == self.systemComponentSourceNameUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentSourceNameUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentSourceNameUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentSourceNameUpdated)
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
        assert self.systemComponentSourceNameUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentSourceNameUpdated.uuid == "restored-uuid"
        assert self.systemComponentSourceNameUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentSourceNameUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentSourceNameUpdated.checksum
        assert self.systemComponentSourceNameUpdated.restore_identity({}) == False
        assert self.systemComponentSourceNameUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentSourceNameUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentSourceNameUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentSourceNameUpdated.clone()
            assert clone.uuid != self.systemComponentSourceNameUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentSourceNameUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentSourceNameUpdated = self.build_systemComponentSourceNameUpdated(readOnly=True)
        assert lockedSystemComponentSourceNameUpdated.unlock() == True
        assert lockedSystemComponentSourceNameUpdated.instanceVersion == 2
        assert lockedSystemComponentSourceNameUpdated.unlock() == False
        assert lockedSystemComponentSourceNameUpdated.instanceVersion == 2
