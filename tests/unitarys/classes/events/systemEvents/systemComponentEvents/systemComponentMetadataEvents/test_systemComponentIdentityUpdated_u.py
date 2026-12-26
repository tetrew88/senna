"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentIdentityUpdated import *

class Test_systemComponentIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the SystemComponentIdentityUpdated

            attribute:
                systemComponentIdentityUpdated: class to test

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

    def build_systemComponentIdentityUpdated(self, readOnly: bool = False):
        return SystemComponentIdentityUpdated(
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
            eventType="systemComponentIdentityUpdated",
            event="system component identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentIdentityUpdated",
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
            self.systemComponentIdentityUpdated = self.build_systemComponentIdentityUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentIdentityUpdated, SystemComponentIdentityUpdated)
        assert isinstance(self.systemComponentIdentityUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.systemComponentIdentityUpdated, SystemComponentEvent)
        assert isinstance(self.systemComponentIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.systemComponentIdentityUpdated, ClassEvent)
        assert isinstance(self.systemComponentIdentityUpdated, Event)
        assert isinstance(self.systemComponentIdentityUpdated, MainClass)
        assert isinstance(self.systemComponentIdentityUpdated, Exception)

        assert self.systemComponentIdentityUpdated.id == 1
        assert self.systemComponentIdentityUpdated.modifiedKeys == ["description"]
        assert self.systemComponentIdentityUpdated.metadataField == "description"
        assert self.systemComponentIdentityUpdated.targetComponentName == "test component"
        assert self.systemComponentIdentityUpdated.targetComponentType == "graphicCard"
        assert self.systemComponentIdentityUpdated.targetSystemId == 7
        assert self.systemComponentIdentityUpdated.targetId == 42
        assert self.systemComponentIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentIdentityUpdated.targetClassName == "TestTarget"
        assert self.systemComponentIdentityUpdated.targetClassId == 10
        assert self.systemComponentIdentityUpdated.targetClassCode == 256
        assert self.systemComponentIdentityUpdated.eventType == "systemComponentIdentityUpdated"
        assert self.systemComponentIdentityUpdated.event == "system component identity updated"
        assert self.systemComponentIdentityUpdated.classType == "SystemComponentIdentityUpdated"
        assert self.systemComponentIdentityUpdated.className == "SystemComponentIdentityUpdated"
        assert self.systemComponentIdentityUpdated.isConform == True

    def test_creation(self):
        defaultSystemComponentIdentityUpdated = SystemComponentIdentityUpdated()
        assert defaultSystemComponentIdentityUpdated.id == 0
        assert defaultSystemComponentIdentityUpdated.readOnly == True
        assert defaultSystemComponentIdentityUpdated.modifiedKeys == []
        assert defaultSystemComponentIdentityUpdated.metadataField == "identity"
        assert defaultSystemComponentIdentityUpdated.targetComponentName == ""
        assert defaultSystemComponentIdentityUpdated.targetComponentType == ""
        assert defaultSystemComponentIdentityUpdated.targetSystemId == 0
        assert defaultSystemComponentIdentityUpdated.targetId == 0
        assert defaultSystemComponentIdentityUpdated.targetClassUuid == ""
        assert defaultSystemComponentIdentityUpdated.targetClassName == ""
        assert defaultSystemComponentIdentityUpdated.targetClassId == 0
        assert defaultSystemComponentIdentityUpdated.targetClassCode == 0
        assert defaultSystemComponentIdentityUpdated.eventType == "systemComponentMetadataEvent"
        assert defaultSystemComponentIdentityUpdated.event == "system component identity updated"
        assert defaultSystemComponentIdentityUpdated.eventCode == 0
        assert defaultSystemComponentIdentityUpdated.eventLevel == 0
        assert defaultSystemComponentIdentityUpdated.classType == "SystemComponentIdentityUpdated"
        assert defaultSystemComponentIdentityUpdated.className == "SystemComponentIdentityUpdated"
        assert defaultSystemComponentIdentityUpdated.isConform == True

        with self.assertRaises(SystemComponentIdentityUpdated):
            raise defaultSystemComponentIdentityUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemComponentIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentIdentityUpdated
        with self.assertRaises(Event):
            raise defaultSystemComponentIdentityUpdated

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
                SystemComponentIdentityUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentIdentityUpdated.to_dict()
        createdSystemComponentIdentityUpdated = SystemComponentIdentityUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentIdentityUpdated, SystemComponentIdentityUpdated)
        assert createdSystemComponentIdentityUpdated == self.systemComponentIdentityUpdated
        assert createdSystemComponentIdentityUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentIdentityUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentIdentityUpdated = SystemComponentIdentityUpdated.__init_from_json__(self.systemComponentIdentityUpdated.to_json())
        assert isinstance(createdSystemComponentIdentityUpdated, SystemComponentIdentityUpdated)
        assert createdSystemComponentIdentityUpdated == self.systemComponentIdentityUpdated

        with self.assertRaises(TypeError):
            SystemComponentIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentIdentityUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentIdentityUpdated = SystemComponentIdentityUpdated.__init_from_bytes__(self.systemComponentIdentityUpdated.to_bytes())
        assert isinstance(createdSystemComponentIdentityUpdated, SystemComponentIdentityUpdated)
        assert createdSystemComponentIdentityUpdated == self.systemComponentIdentityUpdated

        with self.assertRaises(TypeError):
            SystemComponentIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentIdentityUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentIdentityUpdated, attributeName, newValue)
            assert getattr(self.systemComponentIdentityUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentIdentityUpdated, attributeName, badValue)
            assert getattr(self.systemComponentIdentityUpdated, attributeName) == newValue

            self.systemComponentIdentityUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentIdentityUpdated, attributeName, newValue)
            self.systemComponentIdentityUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentIdentityUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentIdentityUpdated, attributeName)
            setattr(self.systemComponentIdentityUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentIdentityUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentIdentityUpdated.check_attributes_conformity() == False
            assert self.systemComponentIdentityUpdated.isConform == False
            assert str(self.systemComponentIdentityUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemComponentIdentityUpdated, f"_{attributeName}", value)
            assert getattr(self.systemComponentIdentityUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentIdentityUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentIdentityUpdated.set_target_from_instance(source) == True
        assert self.systemComponentIdentityUpdated.targetId == 55
        assert self.systemComponentIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemComponentIdentityUpdated.targetClassName == source.className
        assert self.systemComponentIdentityUpdated.targetClassId == 12
        assert self.systemComponentIdentityUpdated.targetClassCode == 0x120
        assert self.systemComponentIdentityUpdated.targetComponentName == source.componentName
        assert self.systemComponentIdentityUpdated.targetComponentType == source.componentType
        assert self.systemComponentIdentityUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentIdentityUpdated.set_target_from_instance(badSource) == False
        assert self.systemComponentIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentIdentityUpdated.set_target_from_instance(source) == False

        self.systemComponentIdentityUpdated.lock()
        assert self.systemComponentIdentityUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentIdentityUpdated.set_target_from_component(source) == True
        assert self.systemComponentIdentityUpdated.targetId == 55
        assert self.systemComponentIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemComponentIdentityUpdated.targetClassName == source.className
        assert self.systemComponentIdentityUpdated.targetClassId == 12
        assert self.systemComponentIdentityUpdated.targetClassCode == 0x120
        assert self.systemComponentIdentityUpdated.targetComponentName == source.componentName
        assert self.systemComponentIdentityUpdated.targetComponentType == source.componentType
        assert self.systemComponentIdentityUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentIdentityUpdated.set_target_from_component(badSource) == False
        assert self.systemComponentIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentIdentityUpdated.set_target_from_component(source) == False

        self.systemComponentIdentityUpdated.lock()
        assert self.systemComponentIdentityUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentIdentityUpdated.update({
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
        assert self.systemComponentIdentityUpdated.modifiedKeys == ["tags"]
        assert self.systemComponentIdentityUpdated.metadataField == "tags"
        assert self.systemComponentIdentityUpdated.targetComponentName == "new component"
        assert self.systemComponentIdentityUpdated.targetComponentType == "soundCard"
        assert self.systemComponentIdentityUpdated.targetSystemId == 8
        assert self.systemComponentIdentityUpdated.targetId == 43
        assert self.systemComponentIdentityUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemComponentIdentityUpdated.targetClassName == "NewTarget"
        assert self.systemComponentIdentityUpdated.targetClassId == 11
        assert self.systemComponentIdentityUpdated.targetClassCode == 257
        assert self.systemComponentIdentityUpdated.description == "updated"

        assert self.systemComponentIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.systemComponentIdentityUpdated.update("not_a_dict") == False
        assert self.systemComponentIdentityUpdated.update({"readOnly": True}) == True
        assert self.systemComponentIdentityUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentIdentityUpdated.to_dict()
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
        assert data["checksum"] == self.systemComponentIdentityUpdated.checksum
        assert "checksum" not in self.systemComponentIdentityUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentIdentityUpdated(readOnly=False)
        assert target.from_dict(self.systemComponentIdentityUpdated.to_dict()) == True
        assert target == self.systemComponentIdentityUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentIdentityUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentIdentityUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentIdentityUpdated)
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
        assert self.systemComponentIdentityUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentIdentityUpdated.uuid == "restored-uuid"
        assert self.systemComponentIdentityUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentIdentityUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentIdentityUpdated.checksum
        assert self.systemComponentIdentityUpdated.restore_identity({}) == False
        assert self.systemComponentIdentityUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentIdentityUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentIdentityUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentIdentityUpdated.clone()
            assert clone.uuid != self.systemComponentIdentityUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentIdentityUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentIdentityUpdated = self.build_systemComponentIdentityUpdated(readOnly=True)
        assert lockedSystemComponentIdentityUpdated.unlock() == True
        assert lockedSystemComponentIdentityUpdated.instanceVersion == 2
        assert lockedSystemComponentIdentityUpdated.unlock() == False
        assert lockedSystemComponentIdentityUpdated.instanceVersion == 2
