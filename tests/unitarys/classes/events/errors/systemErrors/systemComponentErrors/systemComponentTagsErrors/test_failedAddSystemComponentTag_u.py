"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedAddSystemComponentTag import *

class Test_failedAddSystemComponentTag_u(unittest.TestCase):
    """
        testing class of the FailedAddSystemComponentTag

            attribute:
                failedAddSystemComponentTag: class to test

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

    def build_failedAddSystemComponentTag(self, readOnly: bool = False):
        return FailedAddSystemComponentTag(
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
            eventType="failedAddSystemComponentTag",
            event="failed add system component tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemComponentTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemComponentTag",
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
            self.failedAddSystemComponentTag = self.build_failedAddSystemComponentTag()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedAddSystemComponentTag, FailedAddSystemComponentTag)
        assert isinstance(self.failedAddSystemComponentTag, SystemComponentTagsError)
        assert isinstance(self.failedAddSystemComponentTag, SystemComponentError)
        assert isinstance(self.failedAddSystemComponentTag, SystemComponentEvent)
        assert isinstance(self.failedAddSystemComponentTag, ClassTagsError)
        assert isinstance(self.failedAddSystemComponentTag, ClassTagsEvent)
        assert isinstance(self.failedAddSystemComponentTag, ClassError)
        assert isinstance(self.failedAddSystemComponentTag, ClassEvent)
        assert isinstance(self.failedAddSystemComponentTag, Error)
        assert isinstance(self.failedAddSystemComponentTag, Event)
        assert isinstance(self.failedAddSystemComponentTag, MainClass)
        assert isinstance(self.failedAddSystemComponentTag, Exception)

        assert self.failedAddSystemComponentTag.id == 1
        assert self.failedAddSystemComponentTag.targetTag == "office"
        assert self.failedAddSystemComponentTag.tagAction == "added"
        assert self.failedAddSystemComponentTag.targetComponentName == "test component"
        assert self.failedAddSystemComponentTag.targetComponentType == "graphicCard"
        assert self.failedAddSystemComponentTag.targetSystemId == 7
        assert self.failedAddSystemComponentTag.targetId == 42
        assert self.failedAddSystemComponentTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedAddSystemComponentTag.targetClassName == "TestTarget"
        assert self.failedAddSystemComponentTag.targetClassId == 10
        assert self.failedAddSystemComponentTag.targetClassCode == 256
        assert self.failedAddSystemComponentTag.eventType == "failedAddSystemComponentTag"
        assert self.failedAddSystemComponentTag.event == "failed add system component tag"
        assert self.failedAddSystemComponentTag.classType == "FailedAddSystemComponentTag"
        assert self.failedAddSystemComponentTag.className == "FailedAddSystemComponentTag"
        assert self.failedAddSystemComponentTag.isConform == True

    def test_creation(self):
        defaultFailedAddSystemComponentTag = FailedAddSystemComponentTag()
        assert defaultFailedAddSystemComponentTag.id == 0
        assert defaultFailedAddSystemComponentTag.readOnly == True
        assert defaultFailedAddSystemComponentTag.targetTag == ""
        assert defaultFailedAddSystemComponentTag.tagAction == "add"
        assert defaultFailedAddSystemComponentTag.targetComponentName == ""
        assert defaultFailedAddSystemComponentTag.targetComponentType == ""
        assert defaultFailedAddSystemComponentTag.targetSystemId == 0
        assert defaultFailedAddSystemComponentTag.targetId == 0
        assert defaultFailedAddSystemComponentTag.targetClassUuid == ""
        assert defaultFailedAddSystemComponentTag.targetClassName == ""
        assert defaultFailedAddSystemComponentTag.targetClassId == 0
        assert defaultFailedAddSystemComponentTag.targetClassCode == 0
        assert defaultFailedAddSystemComponentTag.eventType == "systemComponentTagsError"
        assert defaultFailedAddSystemComponentTag.event == "failed add system component tag"
        assert defaultFailedAddSystemComponentTag.eventCode == 500
        assert defaultFailedAddSystemComponentTag.eventLevel == 2
        assert defaultFailedAddSystemComponentTag.classType == "FailedAddSystemComponentTag"
        assert defaultFailedAddSystemComponentTag.className == "FailedAddSystemComponentTag"
        assert defaultFailedAddSystemComponentTag.isConform == True

        with self.assertRaises(FailedAddSystemComponentTag):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(ClassError):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(Error):
            raise defaultFailedAddSystemComponentTag
        with self.assertRaises(Event):
            raise defaultFailedAddSystemComponentTag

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
                FailedAddSystemComponentTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedAddSystemComponentTag.to_dict()
        createdFailedAddSystemComponentTag = FailedAddSystemComponentTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedAddSystemComponentTag, FailedAddSystemComponentTag)
        assert createdFailedAddSystemComponentTag == self.failedAddSystemComponentTag
        assert createdFailedAddSystemComponentTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedAddSystemComponentTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemComponentTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedAddSystemComponentTag = FailedAddSystemComponentTag.__init_from_json__(self.failedAddSystemComponentTag.to_json())
        assert isinstance(createdFailedAddSystemComponentTag, FailedAddSystemComponentTag)
        assert createdFailedAddSystemComponentTag == self.failedAddSystemComponentTag

        with self.assertRaises(TypeError):
            FailedAddSystemComponentTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemComponentTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedAddSystemComponentTag = FailedAddSystemComponentTag.__init_from_bytes__(self.failedAddSystemComponentTag.to_bytes())
        assert isinstance(createdFailedAddSystemComponentTag, FailedAddSystemComponentTag)
        assert createdFailedAddSystemComponentTag == self.failedAddSystemComponentTag

        with self.assertRaises(TypeError):
            FailedAddSystemComponentTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemComponentTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedAddSystemComponentTag, attributeName, newValue)
            assert getattr(self.failedAddSystemComponentTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddSystemComponentTag, attributeName, badValue)
            assert getattr(self.failedAddSystemComponentTag, attributeName) == newValue

            self.failedAddSystemComponentTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedAddSystemComponentTag, attributeName, newValue)
            self.failedAddSystemComponentTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedAddSystemComponentTag.check_attributes_conformity() == True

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
            value = getattr(self.failedAddSystemComponentTag, attributeName)
            setattr(self.failedAddSystemComponentTag, f"_{attributeName}", badValue)
            assert getattr(self.failedAddSystemComponentTag, f"check_{attributeName}_conformity")() == False
            assert self.failedAddSystemComponentTag.check_attributes_conformity() == False
            assert self.failedAddSystemComponentTag.isConform == False
            assert str(self.failedAddSystemComponentTag) == NOT_CONFORM_TEXT

            setattr(self.failedAddSystemComponentTag, f"_{attributeName}", value)
            assert getattr(self.failedAddSystemComponentTag, f"check_{attributeName}_conformity")() == True
            assert self.failedAddSystemComponentTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedAddSystemComponentTag.set_target_from_instance(source) == True
        assert self.failedAddSystemComponentTag.targetId == 55
        assert self.failedAddSystemComponentTag.targetClassUuid == source.uuid
        assert self.failedAddSystemComponentTag.targetClassName == source.className
        assert self.failedAddSystemComponentTag.targetClassId == 12
        assert self.failedAddSystemComponentTag.targetClassCode == 0x120
        assert self.failedAddSystemComponentTag.targetComponentName == source.componentName
        assert self.failedAddSystemComponentTag.targetComponentType == source.componentType
        assert self.failedAddSystemComponentTag.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedAddSystemComponentTag.set_target_from_instance(badSource) == False
        assert self.failedAddSystemComponentTag.targetId == 55

        source._componentName = 123
        assert self.failedAddSystemComponentTag.set_target_from_instance(source) == False

        self.failedAddSystemComponentTag.lock()
        assert self.failedAddSystemComponentTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedAddSystemComponentTag.set_target_from_component(source) == True
        assert self.failedAddSystemComponentTag.targetId == 55
        assert self.failedAddSystemComponentTag.targetClassUuid == source.uuid
        assert self.failedAddSystemComponentTag.targetClassName == source.className
        assert self.failedAddSystemComponentTag.targetClassId == 12
        assert self.failedAddSystemComponentTag.targetClassCode == 0x120
        assert self.failedAddSystemComponentTag.targetComponentName == source.componentName
        assert self.failedAddSystemComponentTag.targetComponentType == source.componentType
        assert self.failedAddSystemComponentTag.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedAddSystemComponentTag.set_target_from_component(badSource) == False
        assert self.failedAddSystemComponentTag.targetId == 55

        source._componentName = 123
        assert self.failedAddSystemComponentTag.set_target_from_component(source) == False

        self.failedAddSystemComponentTag.lock()
        assert self.failedAddSystemComponentTag.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedAddSystemComponentTag.update({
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
        assert self.failedAddSystemComponentTag.targetTag == "home"
        assert self.failedAddSystemComponentTag.tagAction == "removed"
        assert self.failedAddSystemComponentTag.targetComponentName == "new component"
        assert self.failedAddSystemComponentTag.targetComponentType == "soundCard"
        assert self.failedAddSystemComponentTag.targetSystemId == 8
        assert self.failedAddSystemComponentTag.targetId == 43
        assert self.failedAddSystemComponentTag.targetClassUuid == "new-target-uuid"
        assert self.failedAddSystemComponentTag.targetClassName == "NewTarget"
        assert self.failedAddSystemComponentTag.targetClassId == 11
        assert self.failedAddSystemComponentTag.targetClassCode == 257
        assert self.failedAddSystemComponentTag.description == "updated"

        assert self.failedAddSystemComponentTag.update({"unknownKey": 1}) == False
        assert self.failedAddSystemComponentTag.update("not_a_dict") == False
        assert self.failedAddSystemComponentTag.update({"readOnly": True}) == True
        assert self.failedAddSystemComponentTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedAddSystemComponentTag.to_dict()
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
        assert data["checksum"] == self.failedAddSystemComponentTag.checksum
        assert "checksum" not in self.failedAddSystemComponentTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedAddSystemComponentTag(readOnly=False)
        assert target.from_dict(self.failedAddSystemComponentTag.to_dict()) == True
        assert target == self.failedAddSystemComponentTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedAddSystemComponentTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedAddSystemComponentTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedAddSystemComponentTag)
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
        assert self.failedAddSystemComponentTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedAddSystemComponentTag.uuid == "restored-uuid"
        assert self.failedAddSystemComponentTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedAddSystemComponentTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedAddSystemComponentTag.checksum
        assert self.failedAddSystemComponentTag.restore_identity({}) == False
        assert self.failedAddSystemComponentTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedAddSystemComponentTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedAddSystemComponentTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedAddSystemComponentTag.clone()
            assert clone.uuid != self.failedAddSystemComponentTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedAddSystemComponentTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedAddSystemComponentTag = self.build_failedAddSystemComponentTag(readOnly=True)
        assert lockedFailedAddSystemComponentTag.unlock() == True
        assert lockedFailedAddSystemComponentTag.instanceVersion == 2
        assert lockedFailedAddSystemComponentTag.unlock() == False
        assert lockedFailedAddSystemComponentTag.instanceVersion == 2
