"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedRemoveSystemComponentTag import *

class Test_failedRemoveSystemComponentTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveSystemComponentTag

            attribute:
                failedRemoveSystemComponentTag: class to test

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

    def build_failedRemoveSystemComponentTag(self, readOnly: bool = False):
        return FailedRemoveSystemComponentTag(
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
            eventType="failedRemoveSystemComponentTag",
            event="failed remove system component tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveSystemComponentTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveSystemComponentTag",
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
            self.failedRemoveSystemComponentTag = self.build_failedRemoveSystemComponentTag()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRemoveSystemComponentTag, FailedRemoveSystemComponentTag)
        assert isinstance(self.failedRemoveSystemComponentTag, SystemComponentTagsError)
        assert isinstance(self.failedRemoveSystemComponentTag, SystemComponentError)
        assert isinstance(self.failedRemoveSystemComponentTag, SystemComponentEvent)
        assert isinstance(self.failedRemoveSystemComponentTag, ClassTagsError)
        assert isinstance(self.failedRemoveSystemComponentTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveSystemComponentTag, ClassError)
        assert isinstance(self.failedRemoveSystemComponentTag, ClassEvent)
        assert isinstance(self.failedRemoveSystemComponentTag, Error)
        assert isinstance(self.failedRemoveSystemComponentTag, Event)
        assert isinstance(self.failedRemoveSystemComponentTag, MainClass)
        assert isinstance(self.failedRemoveSystemComponentTag, Exception)

        assert self.failedRemoveSystemComponentTag.id == 1
        assert self.failedRemoveSystemComponentTag.targetTag == "office"
        assert self.failedRemoveSystemComponentTag.tagAction == "added"
        assert self.failedRemoveSystemComponentTag.targetComponentName == "test component"
        assert self.failedRemoveSystemComponentTag.targetComponentType == "graphicCard"
        assert self.failedRemoveSystemComponentTag.targetSystemId == 7
        assert self.failedRemoveSystemComponentTag.targetId == 42
        assert self.failedRemoveSystemComponentTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRemoveSystemComponentTag.targetClassName == "TestTarget"
        assert self.failedRemoveSystemComponentTag.targetClassId == 10
        assert self.failedRemoveSystemComponentTag.targetClassCode == 256
        assert self.failedRemoveSystemComponentTag.eventType == "failedRemoveSystemComponentTag"
        assert self.failedRemoveSystemComponentTag.event == "failed remove system component tag"
        assert self.failedRemoveSystemComponentTag.classType == "FailedRemoveSystemComponentTag"
        assert self.failedRemoveSystemComponentTag.className == "FailedRemoveSystemComponentTag"
        assert self.failedRemoveSystemComponentTag.isConform == True

    def test_creation(self):
        defaultFailedRemoveSystemComponentTag = FailedRemoveSystemComponentTag()
        assert defaultFailedRemoveSystemComponentTag.id == 0
        assert defaultFailedRemoveSystemComponentTag.readOnly == True
        assert defaultFailedRemoveSystemComponentTag.targetTag == ""
        assert defaultFailedRemoveSystemComponentTag.tagAction == "remove"
        assert defaultFailedRemoveSystemComponentTag.targetComponentName == ""
        assert defaultFailedRemoveSystemComponentTag.targetComponentType == ""
        assert defaultFailedRemoveSystemComponentTag.targetSystemId == 0
        assert defaultFailedRemoveSystemComponentTag.targetId == 0
        assert defaultFailedRemoveSystemComponentTag.targetClassUuid == ""
        assert defaultFailedRemoveSystemComponentTag.targetClassName == ""
        assert defaultFailedRemoveSystemComponentTag.targetClassId == 0
        assert defaultFailedRemoveSystemComponentTag.targetClassCode == 0
        assert defaultFailedRemoveSystemComponentTag.eventType == "systemComponentTagsError"
        assert defaultFailedRemoveSystemComponentTag.event == "failed remove system component tag"
        assert defaultFailedRemoveSystemComponentTag.eventCode == 500
        assert defaultFailedRemoveSystemComponentTag.eventLevel == 2
        assert defaultFailedRemoveSystemComponentTag.classType == "FailedRemoveSystemComponentTag"
        assert defaultFailedRemoveSystemComponentTag.className == "FailedRemoveSystemComponentTag"
        assert defaultFailedRemoveSystemComponentTag.isConform == True

        with self.assertRaises(FailedRemoveSystemComponentTag):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(ClassError):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(Error):
            raise defaultFailedRemoveSystemComponentTag
        with self.assertRaises(Event):
            raise defaultFailedRemoveSystemComponentTag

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
                FailedRemoveSystemComponentTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRemoveSystemComponentTag.to_dict()
        createdFailedRemoveSystemComponentTag = FailedRemoveSystemComponentTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedRemoveSystemComponentTag, FailedRemoveSystemComponentTag)
        assert createdFailedRemoveSystemComponentTag == self.failedRemoveSystemComponentTag
        assert createdFailedRemoveSystemComponentTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRemoveSystemComponentTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemComponentTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRemoveSystemComponentTag = FailedRemoveSystemComponentTag.__init_from_json__(self.failedRemoveSystemComponentTag.to_json())
        assert isinstance(createdFailedRemoveSystemComponentTag, FailedRemoveSystemComponentTag)
        assert createdFailedRemoveSystemComponentTag == self.failedRemoveSystemComponentTag

        with self.assertRaises(TypeError):
            FailedRemoveSystemComponentTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemComponentTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRemoveSystemComponentTag = FailedRemoveSystemComponentTag.__init_from_bytes__(self.failedRemoveSystemComponentTag.to_bytes())
        assert isinstance(createdFailedRemoveSystemComponentTag, FailedRemoveSystemComponentTag)
        assert createdFailedRemoveSystemComponentTag == self.failedRemoveSystemComponentTag

        with self.assertRaises(TypeError):
            FailedRemoveSystemComponentTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemComponentTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRemoveSystemComponentTag, attributeName, newValue)
            assert getattr(self.failedRemoveSystemComponentTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveSystemComponentTag, attributeName, badValue)
            assert getattr(self.failedRemoveSystemComponentTag, attributeName) == newValue

            self.failedRemoveSystemComponentTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRemoveSystemComponentTag, attributeName, newValue)
            self.failedRemoveSystemComponentTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRemoveSystemComponentTag.check_attributes_conformity() == True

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
            value = getattr(self.failedRemoveSystemComponentTag, attributeName)
            setattr(self.failedRemoveSystemComponentTag, f"_{attributeName}", badValue)
            assert getattr(self.failedRemoveSystemComponentTag, f"check_{attributeName}_conformity")() == False
            assert self.failedRemoveSystemComponentTag.check_attributes_conformity() == False
            assert self.failedRemoveSystemComponentTag.isConform == False
            assert str(self.failedRemoveSystemComponentTag) == NOT_CONFORM_TEXT

            setattr(self.failedRemoveSystemComponentTag, f"_{attributeName}", value)
            assert getattr(self.failedRemoveSystemComponentTag, f"check_{attributeName}_conformity")() == True
            assert self.failedRemoveSystemComponentTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRemoveSystemComponentTag.set_target_from_instance(source) == True
        assert self.failedRemoveSystemComponentTag.targetId == 55
        assert self.failedRemoveSystemComponentTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemComponentTag.targetClassName == source.className
        assert self.failedRemoveSystemComponentTag.targetClassId == 12
        assert self.failedRemoveSystemComponentTag.targetClassCode == 0x120
        assert self.failedRemoveSystemComponentTag.targetComponentName == source.componentName
        assert self.failedRemoveSystemComponentTag.targetComponentType == source.componentType
        assert self.failedRemoveSystemComponentTag.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedRemoveSystemComponentTag.set_target_from_instance(badSource) == False
        assert self.failedRemoveSystemComponentTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveSystemComponentTag.set_target_from_instance(source) == False

        self.failedRemoveSystemComponentTag.lock()
        assert self.failedRemoveSystemComponentTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRemoveSystemComponentTag.set_target_from_component(source) == True
        assert self.failedRemoveSystemComponentTag.targetId == 55
        assert self.failedRemoveSystemComponentTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemComponentTag.targetClassName == source.className
        assert self.failedRemoveSystemComponentTag.targetClassId == 12
        assert self.failedRemoveSystemComponentTag.targetClassCode == 0x120
        assert self.failedRemoveSystemComponentTag.targetComponentName == source.componentName
        assert self.failedRemoveSystemComponentTag.targetComponentType == source.componentType
        assert self.failedRemoveSystemComponentTag.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedRemoveSystemComponentTag.set_target_from_component(badSource) == False
        assert self.failedRemoveSystemComponentTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveSystemComponentTag.set_target_from_component(source) == False

        self.failedRemoveSystemComponentTag.lock()
        assert self.failedRemoveSystemComponentTag.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRemoveSystemComponentTag.update({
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
        assert self.failedRemoveSystemComponentTag.targetTag == "home"
        assert self.failedRemoveSystemComponentTag.tagAction == "removed"
        assert self.failedRemoveSystemComponentTag.targetComponentName == "new component"
        assert self.failedRemoveSystemComponentTag.targetComponentType == "soundCard"
        assert self.failedRemoveSystemComponentTag.targetSystemId == 8
        assert self.failedRemoveSystemComponentTag.targetId == 43
        assert self.failedRemoveSystemComponentTag.targetClassUuid == "new-target-uuid"
        assert self.failedRemoveSystemComponentTag.targetClassName == "NewTarget"
        assert self.failedRemoveSystemComponentTag.targetClassId == 11
        assert self.failedRemoveSystemComponentTag.targetClassCode == 257
        assert self.failedRemoveSystemComponentTag.description == "updated"

        assert self.failedRemoveSystemComponentTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveSystemComponentTag.update("not_a_dict") == False
        assert self.failedRemoveSystemComponentTag.update({"readOnly": True}) == True
        assert self.failedRemoveSystemComponentTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRemoveSystemComponentTag.to_dict()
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
        assert data["checksum"] == self.failedRemoveSystemComponentTag.checksum
        assert "checksum" not in self.failedRemoveSystemComponentTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRemoveSystemComponentTag(readOnly=False)
        assert target.from_dict(self.failedRemoveSystemComponentTag.to_dict()) == True
        assert target == self.failedRemoveSystemComponentTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRemoveSystemComponentTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRemoveSystemComponentTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRemoveSystemComponentTag)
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
        assert self.failedRemoveSystemComponentTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRemoveSystemComponentTag.uuid == "restored-uuid"
        assert self.failedRemoveSystemComponentTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRemoveSystemComponentTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRemoveSystemComponentTag.checksum
        assert self.failedRemoveSystemComponentTag.restore_identity({}) == False
        assert self.failedRemoveSystemComponentTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRemoveSystemComponentTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRemoveSystemComponentTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRemoveSystemComponentTag.clone()
            assert clone.uuid != self.failedRemoveSystemComponentTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRemoveSystemComponentTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRemoveSystemComponentTag = self.build_failedRemoveSystemComponentTag(readOnly=True)
        assert lockedFailedRemoveSystemComponentTag.unlock() == True
        assert lockedFailedRemoveSystemComponentTag.instanceVersion == 2
        assert lockedFailedRemoveSystemComponentTag.unlock() == False
        assert lockedFailedRemoveSystemComponentTag.instanceVersion == 2
