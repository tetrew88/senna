"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentSourceName import *

class Test_failedUpdateSystemComponentSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentSourceName

            attribute:
                failedUpdateSystemComponentSourceName: class to test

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

    def build_failedUpdateSystemComponentSourceName(self, readOnly: bool = False):
        return FailedUpdateSystemComponentSourceName(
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
            eventType="failedUpdateSystemComponentSourceName",
            event="failed update system component source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentSourceName",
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
            self.failedUpdateSystemComponentSourceName = self.build_failedUpdateSystemComponentSourceName()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemComponentSourceName, FailedUpdateSystemComponentSourceName)
        assert isinstance(self.failedUpdateSystemComponentSourceName, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateSystemComponentSourceName, SystemComponentError)
        assert isinstance(self.failedUpdateSystemComponentSourceName, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemComponentSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemComponentSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemComponentSourceName, ClassError)
        assert isinstance(self.failedUpdateSystemComponentSourceName, ClassEvent)
        assert isinstance(self.failedUpdateSystemComponentSourceName, Error)
        assert isinstance(self.failedUpdateSystemComponentSourceName, Event)
        assert isinstance(self.failedUpdateSystemComponentSourceName, MainClass)
        assert isinstance(self.failedUpdateSystemComponentSourceName, Exception)

        assert self.failedUpdateSystemComponentSourceName.id == 1
        assert self.failedUpdateSystemComponentSourceName.metadataField == "description"
        assert self.failedUpdateSystemComponentSourceName.modifiedKeys == ["description"]
        assert self.failedUpdateSystemComponentSourceName.targetComponentName == "test component"
        assert self.failedUpdateSystemComponentSourceName.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemComponentSourceName.targetSystemId == 7
        assert self.failedUpdateSystemComponentSourceName.targetId == 42
        assert self.failedUpdateSystemComponentSourceName.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemComponentSourceName.targetClassName == "TestTarget"
        assert self.failedUpdateSystemComponentSourceName.targetClassId == 10
        assert self.failedUpdateSystemComponentSourceName.targetClassCode == 256
        assert self.failedUpdateSystemComponentSourceName.eventType == "failedUpdateSystemComponentSourceName"
        assert self.failedUpdateSystemComponentSourceName.event == "failed update system component source name"
        assert self.failedUpdateSystemComponentSourceName.classType == "FailedUpdateSystemComponentSourceName"
        assert self.failedUpdateSystemComponentSourceName.className == "FailedUpdateSystemComponentSourceName"
        assert self.failedUpdateSystemComponentSourceName.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemComponentSourceName = FailedUpdateSystemComponentSourceName()
        assert defaultFailedUpdateSystemComponentSourceName.id == 0
        assert defaultFailedUpdateSystemComponentSourceName.readOnly == True
        assert defaultFailedUpdateSystemComponentSourceName.metadataField == "sourceName"
        assert defaultFailedUpdateSystemComponentSourceName.modifiedKeys == ["sourceName"]
        assert defaultFailedUpdateSystemComponentSourceName.targetComponentName == ""
        assert defaultFailedUpdateSystemComponentSourceName.targetComponentType == ""
        assert defaultFailedUpdateSystemComponentSourceName.targetSystemId == 0
        assert defaultFailedUpdateSystemComponentSourceName.targetId == 0
        assert defaultFailedUpdateSystemComponentSourceName.targetClassUuid == ""
        assert defaultFailedUpdateSystemComponentSourceName.targetClassName == ""
        assert defaultFailedUpdateSystemComponentSourceName.targetClassId == 0
        assert defaultFailedUpdateSystemComponentSourceName.targetClassCode == 0
        assert defaultFailedUpdateSystemComponentSourceName.eventType == "systemComponentMetadataError"
        assert defaultFailedUpdateSystemComponentSourceName.event == "failed update system component source name"
        assert defaultFailedUpdateSystemComponentSourceName.eventCode == 500
        assert defaultFailedUpdateSystemComponentSourceName.eventLevel == 2
        assert defaultFailedUpdateSystemComponentSourceName.classType == "FailedUpdateSystemComponentSourceName"
        assert defaultFailedUpdateSystemComponentSourceName.className == "FailedUpdateSystemComponentSourceName"
        assert defaultFailedUpdateSystemComponentSourceName.isConform == True

        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemComponentSourceName
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemComponentSourceName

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
                FailedUpdateSystemComponentSourceName(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemComponentSourceName.to_dict()
        createdFailedUpdateSystemComponentSourceName = FailedUpdateSystemComponentSourceName.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemComponentSourceName, FailedUpdateSystemComponentSourceName)
        assert createdFailedUpdateSystemComponentSourceName == self.failedUpdateSystemComponentSourceName
        assert createdFailedUpdateSystemComponentSourceName.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentSourceName.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemComponentSourceName = FailedUpdateSystemComponentSourceName.__init_from_json__(self.failedUpdateSystemComponentSourceName.to_json())
        assert isinstance(createdFailedUpdateSystemComponentSourceName, FailedUpdateSystemComponentSourceName)
        assert createdFailedUpdateSystemComponentSourceName == self.failedUpdateSystemComponentSourceName

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentSourceName.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemComponentSourceName = FailedUpdateSystemComponentSourceName.__init_from_bytes__(self.failedUpdateSystemComponentSourceName.to_bytes())
        assert isinstance(createdFailedUpdateSystemComponentSourceName, FailedUpdateSystemComponentSourceName)
        assert createdFailedUpdateSystemComponentSourceName == self.failedUpdateSystemComponentSourceName

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentSourceName.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemComponentSourceName, attributeName, newValue)
            assert getattr(self.failedUpdateSystemComponentSourceName, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemComponentSourceName, attributeName, badValue)
            assert getattr(self.failedUpdateSystemComponentSourceName, attributeName) == newValue

            self.failedUpdateSystemComponentSourceName.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponentSourceName, attributeName, newValue)
            self.failedUpdateSystemComponentSourceName.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemComponentSourceName.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemComponentSourceName, attributeName)
            setattr(self.failedUpdateSystemComponentSourceName, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemComponentSourceName, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemComponentSourceName.check_attributes_conformity() == False
            assert self.failedUpdateSystemComponentSourceName.isConform == False
            assert str(self.failedUpdateSystemComponentSourceName) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemComponentSourceName, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemComponentSourceName, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemComponentSourceName.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentSourceName.targetId == 55
        assert self.failedUpdateSystemComponentSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentSourceName.targetClassName == source.className
        assert self.failedUpdateSystemComponentSourceName.targetClassId == 12
        assert self.failedUpdateSystemComponentSourceName.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentSourceName.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentSourceName.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentSourceName.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentSourceName.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemComponentSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentSourceName.set_target_from_instance(source) == False

        self.failedUpdateSystemComponentSourceName.lock()
        assert self.failedUpdateSystemComponentSourceName.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentSourceName.set_target_from_component(source) == True
        assert self.failedUpdateSystemComponentSourceName.targetId == 55
        assert self.failedUpdateSystemComponentSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentSourceName.targetClassName == source.className
        assert self.failedUpdateSystemComponentSourceName.targetClassId == 12
        assert self.failedUpdateSystemComponentSourceName.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentSourceName.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentSourceName.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentSourceName.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentSourceName.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemComponentSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentSourceName.set_target_from_component(source) == False

        self.failedUpdateSystemComponentSourceName.lock()
        assert self.failedUpdateSystemComponentSourceName.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemComponentSourceName.update({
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
        assert self.failedUpdateSystemComponentSourceName.metadataField == "tags"
        assert self.failedUpdateSystemComponentSourceName.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemComponentSourceName.targetComponentName == "new component"
        assert self.failedUpdateSystemComponentSourceName.targetComponentType == "soundCard"
        assert self.failedUpdateSystemComponentSourceName.targetSystemId == 8
        assert self.failedUpdateSystemComponentSourceName.targetId == 43
        assert self.failedUpdateSystemComponentSourceName.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemComponentSourceName.targetClassName == "NewTarget"
        assert self.failedUpdateSystemComponentSourceName.targetClassId == 11
        assert self.failedUpdateSystemComponentSourceName.targetClassCode == 257
        assert self.failedUpdateSystemComponentSourceName.description == "updated"

        assert self.failedUpdateSystemComponentSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemComponentSourceName.update("not_a_dict") == False
        assert self.failedUpdateSystemComponentSourceName.update({"readOnly": True}) == True
        assert self.failedUpdateSystemComponentSourceName.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemComponentSourceName.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemComponentSourceName.checksum
        assert "checksum" not in self.failedUpdateSystemComponentSourceName.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemComponentSourceName(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemComponentSourceName.to_dict()) == True
        assert target == self.failedUpdateSystemComponentSourceName

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemComponentSourceName.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemComponentSourceName.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemComponentSourceName)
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
        assert self.failedUpdateSystemComponentSourceName.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemComponentSourceName.uuid == "restored-uuid"
        assert self.failedUpdateSystemComponentSourceName.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemComponentSourceName.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemComponentSourceName.checksum
        assert self.failedUpdateSystemComponentSourceName.restore_identity({}) == False
        assert self.failedUpdateSystemComponentSourceName.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemComponentSourceName.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemComponentSourceName.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemComponentSourceName.clone()
            assert clone.uuid != self.failedUpdateSystemComponentSourceName.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemComponentSourceName.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemComponentSourceName = self.build_failedUpdateSystemComponentSourceName(readOnly=True)
        assert lockedFailedUpdateSystemComponentSourceName.unlock() == True
        assert lockedFailedUpdateSystemComponentSourceName.instanceVersion == 2
        assert lockedFailedUpdateSystemComponentSourceName.unlock() == False
        assert lockedFailedUpdateSystemComponentSourceName.instanceVersion == 2
