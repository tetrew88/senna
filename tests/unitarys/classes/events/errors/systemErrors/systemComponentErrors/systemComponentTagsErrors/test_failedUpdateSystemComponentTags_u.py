"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedUpdateSystemComponentTags import *

class Test_failedUpdateSystemComponentTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentTags

            attribute:
                failedUpdateSystemComponentTags: class to test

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

    def build_failedUpdateSystemComponentTags(self, readOnly: bool = False):
        return FailedUpdateSystemComponentTags(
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
            eventType="failedUpdateSystemComponentTags",
            event="failed update system component tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentTags",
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
            self.failedUpdateSystemComponentTags = self.build_failedUpdateSystemComponentTags()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemComponentTags, FailedUpdateSystemComponentTags)
        assert isinstance(self.failedUpdateSystemComponentTags, SystemComponentTagsError)
        assert isinstance(self.failedUpdateSystemComponentTags, SystemComponentError)
        assert isinstance(self.failedUpdateSystemComponentTags, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemComponentTags, ClassTagsError)
        assert isinstance(self.failedUpdateSystemComponentTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateSystemComponentTags, ClassError)
        assert isinstance(self.failedUpdateSystemComponentTags, ClassEvent)
        assert isinstance(self.failedUpdateSystemComponentTags, Error)
        assert isinstance(self.failedUpdateSystemComponentTags, Event)
        assert isinstance(self.failedUpdateSystemComponentTags, MainClass)
        assert isinstance(self.failedUpdateSystemComponentTags, Exception)

        assert self.failedUpdateSystemComponentTags.id == 1
        assert self.failedUpdateSystemComponentTags.targetTag == "office"
        assert self.failedUpdateSystemComponentTags.tagAction == "added"
        assert self.failedUpdateSystemComponentTags.targetComponentName == "test component"
        assert self.failedUpdateSystemComponentTags.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemComponentTags.targetSystemId == 7
        assert self.failedUpdateSystemComponentTags.targetId == 42
        assert self.failedUpdateSystemComponentTags.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemComponentTags.targetClassName == "TestTarget"
        assert self.failedUpdateSystemComponentTags.targetClassId == 10
        assert self.failedUpdateSystemComponentTags.targetClassCode == 256
        assert self.failedUpdateSystemComponentTags.eventType == "failedUpdateSystemComponentTags"
        assert self.failedUpdateSystemComponentTags.event == "failed update system component tags"
        assert self.failedUpdateSystemComponentTags.classType == "FailedUpdateSystemComponentTags"
        assert self.failedUpdateSystemComponentTags.className == "FailedUpdateSystemComponentTags"
        assert self.failedUpdateSystemComponentTags.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemComponentTags = FailedUpdateSystemComponentTags()
        assert defaultFailedUpdateSystemComponentTags.id == 0
        assert defaultFailedUpdateSystemComponentTags.readOnly == True
        assert defaultFailedUpdateSystemComponentTags.targetTag == ""
        assert defaultFailedUpdateSystemComponentTags.tagAction == "update"
        assert defaultFailedUpdateSystemComponentTags.targetComponentName == ""
        assert defaultFailedUpdateSystemComponentTags.targetComponentType == ""
        assert defaultFailedUpdateSystemComponentTags.targetSystemId == 0
        assert defaultFailedUpdateSystemComponentTags.targetId == 0
        assert defaultFailedUpdateSystemComponentTags.targetClassUuid == ""
        assert defaultFailedUpdateSystemComponentTags.targetClassName == ""
        assert defaultFailedUpdateSystemComponentTags.targetClassId == 0
        assert defaultFailedUpdateSystemComponentTags.targetClassCode == 0
        assert defaultFailedUpdateSystemComponentTags.eventType == "systemComponentTagsError"
        assert defaultFailedUpdateSystemComponentTags.event == "failed update system component tags"
        assert defaultFailedUpdateSystemComponentTags.eventCode == 500
        assert defaultFailedUpdateSystemComponentTags.eventLevel == 2
        assert defaultFailedUpdateSystemComponentTags.classType == "FailedUpdateSystemComponentTags"
        assert defaultFailedUpdateSystemComponentTags.className == "FailedUpdateSystemComponentTags"
        assert defaultFailedUpdateSystemComponentTags.isConform == True

        with self.assertRaises(FailedUpdateSystemComponentTags):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(ClassTagsError):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemComponentTags
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemComponentTags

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
                FailedUpdateSystemComponentTags(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemComponentTags.to_dict()
        createdFailedUpdateSystemComponentTags = FailedUpdateSystemComponentTags.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemComponentTags, FailedUpdateSystemComponentTags)
        assert createdFailedUpdateSystemComponentTags == self.failedUpdateSystemComponentTags
        assert createdFailedUpdateSystemComponentTags.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentTags.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemComponentTags = FailedUpdateSystemComponentTags.__init_from_json__(self.failedUpdateSystemComponentTags.to_json())
        assert isinstance(createdFailedUpdateSystemComponentTags, FailedUpdateSystemComponentTags)
        assert createdFailedUpdateSystemComponentTags == self.failedUpdateSystemComponentTags

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentTags.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemComponentTags = FailedUpdateSystemComponentTags.__init_from_bytes__(self.failedUpdateSystemComponentTags.to_bytes())
        assert isinstance(createdFailedUpdateSystemComponentTags, FailedUpdateSystemComponentTags)
        assert createdFailedUpdateSystemComponentTags == self.failedUpdateSystemComponentTags

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentTags.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemComponentTags, attributeName, newValue)
            assert getattr(self.failedUpdateSystemComponentTags, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemComponentTags, attributeName, badValue)
            assert getattr(self.failedUpdateSystemComponentTags, attributeName) == newValue

            self.failedUpdateSystemComponentTags.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponentTags, attributeName, newValue)
            self.failedUpdateSystemComponentTags.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemComponentTags.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemComponentTags, attributeName)
            setattr(self.failedUpdateSystemComponentTags, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemComponentTags, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemComponentTags.check_attributes_conformity() == False
            assert self.failedUpdateSystemComponentTags.isConform == False
            assert str(self.failedUpdateSystemComponentTags) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemComponentTags, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemComponentTags, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemComponentTags.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentTags.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentTags.targetId == 55
        assert self.failedUpdateSystemComponentTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentTags.targetClassName == source.className
        assert self.failedUpdateSystemComponentTags.targetClassId == 12
        assert self.failedUpdateSystemComponentTags.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentTags.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentTags.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentTags.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentTags.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemComponentTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentTags.set_target_from_instance(source) == False

        self.failedUpdateSystemComponentTags.lock()
        assert self.failedUpdateSystemComponentTags.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentTags.set_target_from_component(source) == True
        assert self.failedUpdateSystemComponentTags.targetId == 55
        assert self.failedUpdateSystemComponentTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentTags.targetClassName == source.className
        assert self.failedUpdateSystemComponentTags.targetClassId == 12
        assert self.failedUpdateSystemComponentTags.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentTags.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentTags.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentTags.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentTags.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemComponentTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentTags.set_target_from_component(source) == False

        self.failedUpdateSystemComponentTags.lock()
        assert self.failedUpdateSystemComponentTags.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemComponentTags.update({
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
        assert self.failedUpdateSystemComponentTags.targetTag == "home"
        assert self.failedUpdateSystemComponentTags.tagAction == "removed"
        assert self.failedUpdateSystemComponentTags.targetComponentName == "new component"
        assert self.failedUpdateSystemComponentTags.targetComponentType == "soundCard"
        assert self.failedUpdateSystemComponentTags.targetSystemId == 8
        assert self.failedUpdateSystemComponentTags.targetId == 43
        assert self.failedUpdateSystemComponentTags.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemComponentTags.targetClassName == "NewTarget"
        assert self.failedUpdateSystemComponentTags.targetClassId == 11
        assert self.failedUpdateSystemComponentTags.targetClassCode == 257
        assert self.failedUpdateSystemComponentTags.description == "updated"

        assert self.failedUpdateSystemComponentTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemComponentTags.update("not_a_dict") == False
        assert self.failedUpdateSystemComponentTags.update({"readOnly": True}) == True
        assert self.failedUpdateSystemComponentTags.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemComponentTags.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemComponentTags.checksum
        assert "checksum" not in self.failedUpdateSystemComponentTags.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemComponentTags(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemComponentTags.to_dict()) == True
        assert target == self.failedUpdateSystemComponentTags

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemComponentTags.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemComponentTags.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemComponentTags)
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
        assert self.failedUpdateSystemComponentTags.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemComponentTags.uuid == "restored-uuid"
        assert self.failedUpdateSystemComponentTags.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemComponentTags.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemComponentTags.checksum
        assert self.failedUpdateSystemComponentTags.restore_identity({}) == False
        assert self.failedUpdateSystemComponentTags.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemComponentTags.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemComponentTags.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemComponentTags.clone()
            assert clone.uuid != self.failedUpdateSystemComponentTags.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemComponentTags.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemComponentTags = self.build_failedUpdateSystemComponentTags(readOnly=True)
        assert lockedFailedUpdateSystemComponentTags.unlock() == True
        assert lockedFailedUpdateSystemComponentTags.instanceVersion == 2
        assert lockedFailedUpdateSystemComponentTags.unlock() == False
        assert lockedFailedUpdateSystemComponentTags.instanceVersion == 2
