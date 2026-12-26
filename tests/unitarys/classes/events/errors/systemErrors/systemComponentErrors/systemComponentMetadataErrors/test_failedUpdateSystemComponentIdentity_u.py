"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentIdentity import *

class Test_failedUpdateSystemComponentIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentIdentity

            attribute:
                failedUpdateSystemComponentIdentity: class to test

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

    def build_failedUpdateSystemComponentIdentity(self, readOnly: bool = False):
        return FailedUpdateSystemComponentIdentity(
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
            eventType="failedUpdateSystemComponentIdentity",
            event="failed update system component identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentIdentity",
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
            self.failedUpdateSystemComponentIdentity = self.build_failedUpdateSystemComponentIdentity()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemComponentIdentity, FailedUpdateSystemComponentIdentity)
        assert isinstance(self.failedUpdateSystemComponentIdentity, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateSystemComponentIdentity, SystemComponentError)
        assert isinstance(self.failedUpdateSystemComponentIdentity, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemComponentIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemComponentIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemComponentIdentity, ClassError)
        assert isinstance(self.failedUpdateSystemComponentIdentity, ClassEvent)
        assert isinstance(self.failedUpdateSystemComponentIdentity, Error)
        assert isinstance(self.failedUpdateSystemComponentIdentity, Event)
        assert isinstance(self.failedUpdateSystemComponentIdentity, MainClass)
        assert isinstance(self.failedUpdateSystemComponentIdentity, Exception)

        assert self.failedUpdateSystemComponentIdentity.id == 1
        assert self.failedUpdateSystemComponentIdentity.metadataField == "description"
        assert self.failedUpdateSystemComponentIdentity.modifiedKeys == ["description"]
        assert self.failedUpdateSystemComponentIdentity.targetComponentName == "test component"
        assert self.failedUpdateSystemComponentIdentity.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemComponentIdentity.targetSystemId == 7
        assert self.failedUpdateSystemComponentIdentity.targetId == 42
        assert self.failedUpdateSystemComponentIdentity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemComponentIdentity.targetClassName == "TestTarget"
        assert self.failedUpdateSystemComponentIdentity.targetClassId == 10
        assert self.failedUpdateSystemComponentIdentity.targetClassCode == 256
        assert self.failedUpdateSystemComponentIdentity.eventType == "failedUpdateSystemComponentIdentity"
        assert self.failedUpdateSystemComponentIdentity.event == "failed update system component identity"
        assert self.failedUpdateSystemComponentIdentity.classType == "FailedUpdateSystemComponentIdentity"
        assert self.failedUpdateSystemComponentIdentity.className == "FailedUpdateSystemComponentIdentity"
        assert self.failedUpdateSystemComponentIdentity.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemComponentIdentity = FailedUpdateSystemComponentIdentity()
        assert defaultFailedUpdateSystemComponentIdentity.id == 0
        assert defaultFailedUpdateSystemComponentIdentity.readOnly == True
        assert defaultFailedUpdateSystemComponentIdentity.metadataField == "identity"
        assert defaultFailedUpdateSystemComponentIdentity.modifiedKeys == []
        assert defaultFailedUpdateSystemComponentIdentity.targetComponentName == ""
        assert defaultFailedUpdateSystemComponentIdentity.targetComponentType == ""
        assert defaultFailedUpdateSystemComponentIdentity.targetSystemId == 0
        assert defaultFailedUpdateSystemComponentIdentity.targetId == 0
        assert defaultFailedUpdateSystemComponentIdentity.targetClassUuid == ""
        assert defaultFailedUpdateSystemComponentIdentity.targetClassName == ""
        assert defaultFailedUpdateSystemComponentIdentity.targetClassId == 0
        assert defaultFailedUpdateSystemComponentIdentity.targetClassCode == 0
        assert defaultFailedUpdateSystemComponentIdentity.eventType == "systemComponentMetadataError"
        assert defaultFailedUpdateSystemComponentIdentity.event == "failed update system component identity"
        assert defaultFailedUpdateSystemComponentIdentity.eventCode == 500
        assert defaultFailedUpdateSystemComponentIdentity.eventLevel == 2
        assert defaultFailedUpdateSystemComponentIdentity.classType == "FailedUpdateSystemComponentIdentity"
        assert defaultFailedUpdateSystemComponentIdentity.className == "FailedUpdateSystemComponentIdentity"
        assert defaultFailedUpdateSystemComponentIdentity.isConform == True

        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemComponentIdentity
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemComponentIdentity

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
                FailedUpdateSystemComponentIdentity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemComponentIdentity.to_dict()
        createdFailedUpdateSystemComponentIdentity = FailedUpdateSystemComponentIdentity.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemComponentIdentity, FailedUpdateSystemComponentIdentity)
        assert createdFailedUpdateSystemComponentIdentity == self.failedUpdateSystemComponentIdentity
        assert createdFailedUpdateSystemComponentIdentity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentIdentity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemComponentIdentity = FailedUpdateSystemComponentIdentity.__init_from_json__(self.failedUpdateSystemComponentIdentity.to_json())
        assert isinstance(createdFailedUpdateSystemComponentIdentity, FailedUpdateSystemComponentIdentity)
        assert createdFailedUpdateSystemComponentIdentity == self.failedUpdateSystemComponentIdentity

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentIdentity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemComponentIdentity = FailedUpdateSystemComponentIdentity.__init_from_bytes__(self.failedUpdateSystemComponentIdentity.to_bytes())
        assert isinstance(createdFailedUpdateSystemComponentIdentity, FailedUpdateSystemComponentIdentity)
        assert createdFailedUpdateSystemComponentIdentity == self.failedUpdateSystemComponentIdentity

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentIdentity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemComponentIdentity, attributeName, newValue)
            assert getattr(self.failedUpdateSystemComponentIdentity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemComponentIdentity, attributeName, badValue)
            assert getattr(self.failedUpdateSystemComponentIdentity, attributeName) == newValue

            self.failedUpdateSystemComponentIdentity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponentIdentity, attributeName, newValue)
            self.failedUpdateSystemComponentIdentity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemComponentIdentity.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemComponentIdentity, attributeName)
            setattr(self.failedUpdateSystemComponentIdentity, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemComponentIdentity, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemComponentIdentity.check_attributes_conformity() == False
            assert self.failedUpdateSystemComponentIdentity.isConform == False
            assert str(self.failedUpdateSystemComponentIdentity) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemComponentIdentity, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemComponentIdentity, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemComponentIdentity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentIdentity.targetId == 55
        assert self.failedUpdateSystemComponentIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentIdentity.targetClassName == source.className
        assert self.failedUpdateSystemComponentIdentity.targetClassId == 12
        assert self.failedUpdateSystemComponentIdentity.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentIdentity.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentIdentity.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentIdentity.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentIdentity.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemComponentIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentIdentity.set_target_from_instance(source) == False

        self.failedUpdateSystemComponentIdentity.lock()
        assert self.failedUpdateSystemComponentIdentity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentIdentity.set_target_from_component(source) == True
        assert self.failedUpdateSystemComponentIdentity.targetId == 55
        assert self.failedUpdateSystemComponentIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentIdentity.targetClassName == source.className
        assert self.failedUpdateSystemComponentIdentity.targetClassId == 12
        assert self.failedUpdateSystemComponentIdentity.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentIdentity.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentIdentity.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentIdentity.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentIdentity.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemComponentIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentIdentity.set_target_from_component(source) == False

        self.failedUpdateSystemComponentIdentity.lock()
        assert self.failedUpdateSystemComponentIdentity.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemComponentIdentity.update({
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
        assert self.failedUpdateSystemComponentIdentity.metadataField == "tags"
        assert self.failedUpdateSystemComponentIdentity.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemComponentIdentity.targetComponentName == "new component"
        assert self.failedUpdateSystemComponentIdentity.targetComponentType == "soundCard"
        assert self.failedUpdateSystemComponentIdentity.targetSystemId == 8
        assert self.failedUpdateSystemComponentIdentity.targetId == 43
        assert self.failedUpdateSystemComponentIdentity.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemComponentIdentity.targetClassName == "NewTarget"
        assert self.failedUpdateSystemComponentIdentity.targetClassId == 11
        assert self.failedUpdateSystemComponentIdentity.targetClassCode == 257
        assert self.failedUpdateSystemComponentIdentity.description == "updated"

        assert self.failedUpdateSystemComponentIdentity.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemComponentIdentity.update("not_a_dict") == False
        assert self.failedUpdateSystemComponentIdentity.update({"readOnly": True}) == True
        assert self.failedUpdateSystemComponentIdentity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemComponentIdentity.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemComponentIdentity.checksum
        assert "checksum" not in self.failedUpdateSystemComponentIdentity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemComponentIdentity(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemComponentIdentity.to_dict()) == True
        assert target == self.failedUpdateSystemComponentIdentity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemComponentIdentity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemComponentIdentity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemComponentIdentity)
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
        assert self.failedUpdateSystemComponentIdentity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemComponentIdentity.uuid == "restored-uuid"
        assert self.failedUpdateSystemComponentIdentity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemComponentIdentity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemComponentIdentity.checksum
        assert self.failedUpdateSystemComponentIdentity.restore_identity({}) == False
        assert self.failedUpdateSystemComponentIdentity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemComponentIdentity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemComponentIdentity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemComponentIdentity.clone()
            assert clone.uuid != self.failedUpdateSystemComponentIdentity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemComponentIdentity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemComponentIdentity = self.build_failedUpdateSystemComponentIdentity(readOnly=True)
        assert lockedFailedUpdateSystemComponentIdentity.unlock() == True
        assert lockedFailedUpdateSystemComponentIdentity.instanceVersion == 2
        assert lockedFailedUpdateSystemComponentIdentity.unlock() == False
        assert lockedFailedUpdateSystemComponentIdentity.instanceVersion == 2
