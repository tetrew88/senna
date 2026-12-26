"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentExtraDataUpdated import *

class Test_systemComponentExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the SystemComponentExtraDataUpdated

            attribute:
                systemComponentExtraDataUpdated: class to test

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

    def build_systemComponentExtraDataUpdated(self, readOnly: bool = False):
        return SystemComponentExtraDataUpdated(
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
            eventType="systemComponentExtraDataUpdated",
            event="system component extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentExtraDataUpdated",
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
            self.systemComponentExtraDataUpdated = self.build_systemComponentExtraDataUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentExtraDataUpdated, SystemComponentExtraDataUpdated)
        assert isinstance(self.systemComponentExtraDataUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.systemComponentExtraDataUpdated, SystemComponentEvent)
        assert isinstance(self.systemComponentExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.systemComponentExtraDataUpdated, ClassEvent)
        assert isinstance(self.systemComponentExtraDataUpdated, Event)
        assert isinstance(self.systemComponentExtraDataUpdated, MainClass)
        assert isinstance(self.systemComponentExtraDataUpdated, Exception)

        assert self.systemComponentExtraDataUpdated.id == 1
        assert self.systemComponentExtraDataUpdated.modifiedKeys == ["description"]
        assert self.systemComponentExtraDataUpdated.metadataField == "description"
        assert self.systemComponentExtraDataUpdated.targetComponentName == "test component"
        assert self.systemComponentExtraDataUpdated.targetComponentType == "graphicCard"
        assert self.systemComponentExtraDataUpdated.targetSystemId == 7
        assert self.systemComponentExtraDataUpdated.targetId == 42
        assert self.systemComponentExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentExtraDataUpdated.targetClassName == "TestTarget"
        assert self.systemComponentExtraDataUpdated.targetClassId == 10
        assert self.systemComponentExtraDataUpdated.targetClassCode == 256
        assert self.systemComponentExtraDataUpdated.eventType == "systemComponentExtraDataUpdated"
        assert self.systemComponentExtraDataUpdated.event == "system component extra data updated"
        assert self.systemComponentExtraDataUpdated.classType == "SystemComponentExtraDataUpdated"
        assert self.systemComponentExtraDataUpdated.className == "SystemComponentExtraDataUpdated"
        assert self.systemComponentExtraDataUpdated.isConform == True

    def test_creation(self):
        defaultSystemComponentExtraDataUpdated = SystemComponentExtraDataUpdated()
        assert defaultSystemComponentExtraDataUpdated.id == 0
        assert defaultSystemComponentExtraDataUpdated.readOnly == True
        assert defaultSystemComponentExtraDataUpdated.modifiedKeys == []
        assert defaultSystemComponentExtraDataUpdated.metadataField == "extraData"
        assert defaultSystemComponentExtraDataUpdated.targetComponentName == ""
        assert defaultSystemComponentExtraDataUpdated.targetComponentType == ""
        assert defaultSystemComponentExtraDataUpdated.targetSystemId == 0
        assert defaultSystemComponentExtraDataUpdated.targetId == 0
        assert defaultSystemComponentExtraDataUpdated.targetClassUuid == ""
        assert defaultSystemComponentExtraDataUpdated.targetClassName == ""
        assert defaultSystemComponentExtraDataUpdated.targetClassId == 0
        assert defaultSystemComponentExtraDataUpdated.targetClassCode == 0
        assert defaultSystemComponentExtraDataUpdated.eventType == "systemComponentMetadataEvent"
        assert defaultSystemComponentExtraDataUpdated.event == "system component extra data updated"
        assert defaultSystemComponentExtraDataUpdated.eventCode == 0
        assert defaultSystemComponentExtraDataUpdated.eventLevel == 0
        assert defaultSystemComponentExtraDataUpdated.classType == "SystemComponentExtraDataUpdated"
        assert defaultSystemComponentExtraDataUpdated.className == "SystemComponentExtraDataUpdated"
        assert defaultSystemComponentExtraDataUpdated.isConform == True

        with self.assertRaises(SystemComponentExtraDataUpdated):
            raise defaultSystemComponentExtraDataUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemComponentExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentExtraDataUpdated
        with self.assertRaises(Event):
            raise defaultSystemComponentExtraDataUpdated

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
                SystemComponentExtraDataUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentExtraDataUpdated.to_dict()
        createdSystemComponentExtraDataUpdated = SystemComponentExtraDataUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentExtraDataUpdated, SystemComponentExtraDataUpdated)
        assert createdSystemComponentExtraDataUpdated == self.systemComponentExtraDataUpdated
        assert createdSystemComponentExtraDataUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentExtraDataUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentExtraDataUpdated = SystemComponentExtraDataUpdated.__init_from_json__(self.systemComponentExtraDataUpdated.to_json())
        assert isinstance(createdSystemComponentExtraDataUpdated, SystemComponentExtraDataUpdated)
        assert createdSystemComponentExtraDataUpdated == self.systemComponentExtraDataUpdated

        with self.assertRaises(TypeError):
            SystemComponentExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentExtraDataUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentExtraDataUpdated = SystemComponentExtraDataUpdated.__init_from_bytes__(self.systemComponentExtraDataUpdated.to_bytes())
        assert isinstance(createdSystemComponentExtraDataUpdated, SystemComponentExtraDataUpdated)
        assert createdSystemComponentExtraDataUpdated == self.systemComponentExtraDataUpdated

        with self.assertRaises(TypeError):
            SystemComponentExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentExtraDataUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentExtraDataUpdated, attributeName, newValue)
            assert getattr(self.systemComponentExtraDataUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentExtraDataUpdated, attributeName, badValue)
            assert getattr(self.systemComponentExtraDataUpdated, attributeName) == newValue

            self.systemComponentExtraDataUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentExtraDataUpdated, attributeName, newValue)
            self.systemComponentExtraDataUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentExtraDataUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentExtraDataUpdated, attributeName)
            setattr(self.systemComponentExtraDataUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentExtraDataUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentExtraDataUpdated.check_attributes_conformity() == False
            assert self.systemComponentExtraDataUpdated.isConform == False
            assert str(self.systemComponentExtraDataUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemComponentExtraDataUpdated, f"_{attributeName}", value)
            assert getattr(self.systemComponentExtraDataUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentExtraDataUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentExtraDataUpdated.set_target_from_instance(source) == True
        assert self.systemComponentExtraDataUpdated.targetId == 55
        assert self.systemComponentExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemComponentExtraDataUpdated.targetClassName == source.className
        assert self.systemComponentExtraDataUpdated.targetClassId == 12
        assert self.systemComponentExtraDataUpdated.targetClassCode == 0x120
        assert self.systemComponentExtraDataUpdated.targetComponentName == source.componentName
        assert self.systemComponentExtraDataUpdated.targetComponentType == source.componentType
        assert self.systemComponentExtraDataUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentExtraDataUpdated.set_target_from_instance(badSource) == False
        assert self.systemComponentExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentExtraDataUpdated.set_target_from_instance(source) == False

        self.systemComponentExtraDataUpdated.lock()
        assert self.systemComponentExtraDataUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentExtraDataUpdated.set_target_from_component(source) == True
        assert self.systemComponentExtraDataUpdated.targetId == 55
        assert self.systemComponentExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemComponentExtraDataUpdated.targetClassName == source.className
        assert self.systemComponentExtraDataUpdated.targetClassId == 12
        assert self.systemComponentExtraDataUpdated.targetClassCode == 0x120
        assert self.systemComponentExtraDataUpdated.targetComponentName == source.componentName
        assert self.systemComponentExtraDataUpdated.targetComponentType == source.componentType
        assert self.systemComponentExtraDataUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentExtraDataUpdated.set_target_from_component(badSource) == False
        assert self.systemComponentExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentExtraDataUpdated.set_target_from_component(source) == False

        self.systemComponentExtraDataUpdated.lock()
        assert self.systemComponentExtraDataUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentExtraDataUpdated.update({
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
        assert self.systemComponentExtraDataUpdated.modifiedKeys == ["tags"]
        assert self.systemComponentExtraDataUpdated.metadataField == "tags"
        assert self.systemComponentExtraDataUpdated.targetComponentName == "new component"
        assert self.systemComponentExtraDataUpdated.targetComponentType == "soundCard"
        assert self.systemComponentExtraDataUpdated.targetSystemId == 8
        assert self.systemComponentExtraDataUpdated.targetId == 43
        assert self.systemComponentExtraDataUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemComponentExtraDataUpdated.targetClassName == "NewTarget"
        assert self.systemComponentExtraDataUpdated.targetClassId == 11
        assert self.systemComponentExtraDataUpdated.targetClassCode == 257
        assert self.systemComponentExtraDataUpdated.description == "updated"

        assert self.systemComponentExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.systemComponentExtraDataUpdated.update("not_a_dict") == False
        assert self.systemComponentExtraDataUpdated.update({"readOnly": True}) == True
        assert self.systemComponentExtraDataUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentExtraDataUpdated.to_dict()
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
        assert data["checksum"] == self.systemComponentExtraDataUpdated.checksum
        assert "checksum" not in self.systemComponentExtraDataUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentExtraDataUpdated(readOnly=False)
        assert target.from_dict(self.systemComponentExtraDataUpdated.to_dict()) == True
        assert target == self.systemComponentExtraDataUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentExtraDataUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentExtraDataUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentExtraDataUpdated)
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
        assert self.systemComponentExtraDataUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentExtraDataUpdated.uuid == "restored-uuid"
        assert self.systemComponentExtraDataUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentExtraDataUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentExtraDataUpdated.checksum
        assert self.systemComponentExtraDataUpdated.restore_identity({}) == False
        assert self.systemComponentExtraDataUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentExtraDataUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentExtraDataUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentExtraDataUpdated.clone()
            assert clone.uuid != self.systemComponentExtraDataUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentExtraDataUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentExtraDataUpdated = self.build_systemComponentExtraDataUpdated(readOnly=True)
        assert lockedSystemComponentExtraDataUpdated.unlock() == True
        assert lockedSystemComponentExtraDataUpdated.instanceVersion == 2
        assert lockedSystemComponentExtraDataUpdated.unlock() == False
        assert lockedSystemComponentExtraDataUpdated.instanceVersion == 2
