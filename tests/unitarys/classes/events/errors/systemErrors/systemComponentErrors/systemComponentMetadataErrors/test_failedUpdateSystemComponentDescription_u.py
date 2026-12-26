"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentDescription import *

class Test_failedUpdateSystemComponentDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentDescription

            attribute:
                failedUpdateSystemComponentDescription: class to test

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

    def build_failedUpdateSystemComponentDescription(self, readOnly: bool = False):
        return FailedUpdateSystemComponentDescription(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateSystemComponentDescription",
            event="failed update system component description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentDescription",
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
            self.failedUpdateSystemComponentDescription = self.build_failedUpdateSystemComponentDescription()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemComponentDescription, FailedUpdateSystemComponentDescription)
        assert isinstance(self.failedUpdateSystemComponentDescription, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateSystemComponentDescription, SystemComponentError)
        assert isinstance(self.failedUpdateSystemComponentDescription, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemComponentDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemComponentDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemComponentDescription, ClassError)
        assert isinstance(self.failedUpdateSystemComponentDescription, ClassEvent)
        assert isinstance(self.failedUpdateSystemComponentDescription, Error)
        assert isinstance(self.failedUpdateSystemComponentDescription, Event)
        assert isinstance(self.failedUpdateSystemComponentDescription, MainClass)
        assert isinstance(self.failedUpdateSystemComponentDescription, Exception)

        assert self.failedUpdateSystemComponentDescription.id == 1
        assert self.failedUpdateSystemComponentDescription.metadataField == "description"
        assert self.failedUpdateSystemComponentDescription.modifiedKeys == ["description"]
        assert self.failedUpdateSystemComponentDescription.targetComponentName == "test component"
        assert self.failedUpdateSystemComponentDescription.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemComponentDescription.targetSystemId == 7
        assert self.failedUpdateSystemComponentDescription.targetId == 42
        assert self.failedUpdateSystemComponentDescription.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemComponentDescription.targetClassName == "TestTarget"
        assert self.failedUpdateSystemComponentDescription.targetClassId == 10
        assert self.failedUpdateSystemComponentDescription.targetClassCode == 256
        assert self.failedUpdateSystemComponentDescription.eventType == "failedUpdateSystemComponentDescription"
        assert self.failedUpdateSystemComponentDescription.event == "failed update system component description"
        assert self.failedUpdateSystemComponentDescription.classType == "FailedUpdateSystemComponentDescription"
        assert self.failedUpdateSystemComponentDescription.className == "FailedUpdateSystemComponentDescription"
        assert self.failedUpdateSystemComponentDescription.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemComponentDescription = FailedUpdateSystemComponentDescription()
        assert defaultFailedUpdateSystemComponentDescription.id == 0
        assert defaultFailedUpdateSystemComponentDescription.readOnly == True
        assert defaultFailedUpdateSystemComponentDescription.metadataField == "description"
        assert defaultFailedUpdateSystemComponentDescription.modifiedKeys == ["description"]
        assert defaultFailedUpdateSystemComponentDescription.targetComponentName == ""
        assert defaultFailedUpdateSystemComponentDescription.targetComponentType == ""
        assert defaultFailedUpdateSystemComponentDescription.targetSystemId == 0
        assert defaultFailedUpdateSystemComponentDescription.targetId == 0
        assert defaultFailedUpdateSystemComponentDescription.targetClassUuid == ""
        assert defaultFailedUpdateSystemComponentDescription.targetClassName == ""
        assert defaultFailedUpdateSystemComponentDescription.targetClassId == 0
        assert defaultFailedUpdateSystemComponentDescription.targetClassCode == 0
        assert defaultFailedUpdateSystemComponentDescription.eventType == "systemComponentMetadataError"
        assert defaultFailedUpdateSystemComponentDescription.event == "failed update system component description"
        assert defaultFailedUpdateSystemComponentDescription.eventCode == 500
        assert defaultFailedUpdateSystemComponentDescription.eventLevel == 2
        assert defaultFailedUpdateSystemComponentDescription.classType == "FailedUpdateSystemComponentDescription"
        assert defaultFailedUpdateSystemComponentDescription.className == "FailedUpdateSystemComponentDescription"
        assert defaultFailedUpdateSystemComponentDescription.isConform == True

        with self.assertRaises(FailedUpdateSystemComponentDescription):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemComponentDescription
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemComponentDescription

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                FailedUpdateSystemComponentDescription(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemComponentDescription.to_dict()
        createdFailedUpdateSystemComponentDescription = FailedUpdateSystemComponentDescription.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemComponentDescription, FailedUpdateSystemComponentDescription)
        assert createdFailedUpdateSystemComponentDescription == self.failedUpdateSystemComponentDescription
        assert createdFailedUpdateSystemComponentDescription.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentDescription.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemComponentDescription = FailedUpdateSystemComponentDescription.__init_from_json__(self.failedUpdateSystemComponentDescription.to_json())
        assert isinstance(createdFailedUpdateSystemComponentDescription, FailedUpdateSystemComponentDescription)
        assert createdFailedUpdateSystemComponentDescription == self.failedUpdateSystemComponentDescription

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentDescription.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemComponentDescription = FailedUpdateSystemComponentDescription.__init_from_bytes__(self.failedUpdateSystemComponentDescription.to_bytes())
        assert isinstance(createdFailedUpdateSystemComponentDescription, FailedUpdateSystemComponentDescription)
        assert createdFailedUpdateSystemComponentDescription == self.failedUpdateSystemComponentDescription

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentDescription.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedUpdateSystemComponentDescription, attributeName, newValue)
            assert getattr(self.failedUpdateSystemComponentDescription, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemComponentDescription, attributeName, badValue)
            assert getattr(self.failedUpdateSystemComponentDescription, attributeName) == newValue

            self.failedUpdateSystemComponentDescription.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponentDescription, attributeName, newValue)
            self.failedUpdateSystemComponentDescription.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemComponentDescription.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedUpdateSystemComponentDescription, attributeName)
            setattr(self.failedUpdateSystemComponentDescription, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemComponentDescription, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemComponentDescription.check_attributes_conformity() == False
            assert self.failedUpdateSystemComponentDescription.isConform == False
            assert str(self.failedUpdateSystemComponentDescription) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemComponentDescription, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemComponentDescription, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemComponentDescription.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentDescription.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentDescription.targetId == 55
        assert self.failedUpdateSystemComponentDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentDescription.targetClassName == source.className
        assert self.failedUpdateSystemComponentDescription.targetClassId == 12
        assert self.failedUpdateSystemComponentDescription.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentDescription.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentDescription.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentDescription.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentDescription.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemComponentDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentDescription.set_target_from_instance(source) == False

        self.failedUpdateSystemComponentDescription.lock()
        assert self.failedUpdateSystemComponentDescription.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentDescription.set_target_from_component(source) == True
        assert self.failedUpdateSystemComponentDescription.targetId == 55
        assert self.failedUpdateSystemComponentDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentDescription.targetClassName == source.className
        assert self.failedUpdateSystemComponentDescription.targetClassId == 12
        assert self.failedUpdateSystemComponentDescription.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentDescription.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentDescription.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentDescription.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentDescription.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemComponentDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentDescription.set_target_from_component(source) == False

        self.failedUpdateSystemComponentDescription.lock()
        assert self.failedUpdateSystemComponentDescription.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemComponentDescription.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.failedUpdateSystemComponentDescription.metadataField == "tags"
        assert self.failedUpdateSystemComponentDescription.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemComponentDescription.targetComponentName == "new component"
        assert self.failedUpdateSystemComponentDescription.targetComponentType == "soundCard"
        assert self.failedUpdateSystemComponentDescription.targetSystemId == 8
        assert self.failedUpdateSystemComponentDescription.targetId == 43
        assert self.failedUpdateSystemComponentDescription.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemComponentDescription.targetClassName == "NewTarget"
        assert self.failedUpdateSystemComponentDescription.targetClassId == 11
        assert self.failedUpdateSystemComponentDescription.targetClassCode == 257
        assert self.failedUpdateSystemComponentDescription.description == "updated"

        assert self.failedUpdateSystemComponentDescription.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemComponentDescription.update("not_a_dict") == False
        assert self.failedUpdateSystemComponentDescription.update({"readOnly": True}) == True
        assert self.failedUpdateSystemComponentDescription.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemComponentDescription.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateSystemComponentDescription.checksum
        assert "checksum" not in self.failedUpdateSystemComponentDescription.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemComponentDescription(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemComponentDescription.to_dict()) == True
        assert target == self.failedUpdateSystemComponentDescription

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemComponentDescription.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemComponentDescription.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemComponentDescription)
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
        assert self.failedUpdateSystemComponentDescription.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemComponentDescription.uuid == "restored-uuid"
        assert self.failedUpdateSystemComponentDescription.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemComponentDescription.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemComponentDescription.checksum
        assert self.failedUpdateSystemComponentDescription.restore_identity({}) == False
        assert self.failedUpdateSystemComponentDescription.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemComponentDescription.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemComponentDescription.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemComponentDescription.clone()
            assert clone.uuid != self.failedUpdateSystemComponentDescription.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemComponentDescription.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemComponentDescription = self.build_failedUpdateSystemComponentDescription(readOnly=True)
        assert lockedFailedUpdateSystemComponentDescription.unlock() == True
        assert lockedFailedUpdateSystemComponentDescription.instanceVersion == 2
        assert lockedFailedUpdateSystemComponentDescription.unlock() == False
        assert lockedFailedUpdateSystemComponentDescription.instanceVersion == 2
