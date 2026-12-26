"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedAddOperatingSystemTag import *

class Test_failedAddOperatingSystemTag_u(unittest.TestCase):
    """
        testing class of the FailedAddOperatingSystemTag

            attribute:
                failedAddOperatingSystemTag: class to test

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

    def build_failedAddOperatingSystemTag(self, readOnly: bool = False):
        return FailedAddOperatingSystemTag(
            id=1,
            targetTag="office",
            tagAction="added",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedAddOperatingSystemTag",
            event="failed add operating system tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddOperatingSystemTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddOperatingSystemTag",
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
            self.failedAddOperatingSystemTag = self.build_failedAddOperatingSystemTag()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedAddOperatingSystemTag, FailedAddOperatingSystemTag)
        assert isinstance(self.failedAddOperatingSystemTag, OperatingSystemTagsError)
        assert isinstance(self.failedAddOperatingSystemTag, OperatingSystemError)
        assert isinstance(self.failedAddOperatingSystemTag, OperatingSystemEvent)
        assert isinstance(self.failedAddOperatingSystemTag, FailedAddSystemComponentTag)
        assert isinstance(self.failedAddOperatingSystemTag, SystemComponentTagsError)
        assert isinstance(self.failedAddOperatingSystemTag, SystemComponentError)
        assert isinstance(self.failedAddOperatingSystemTag, SystemComponentEvent)
        assert isinstance(self.failedAddOperatingSystemTag, ClassTagsError)
        assert isinstance(self.failedAddOperatingSystemTag, ClassTagsEvent)
        assert isinstance(self.failedAddOperatingSystemTag, ClassError)
        assert isinstance(self.failedAddOperatingSystemTag, ClassEvent)
        assert isinstance(self.failedAddOperatingSystemTag, Error)
        assert isinstance(self.failedAddOperatingSystemTag, Event)
        assert isinstance(self.failedAddOperatingSystemTag, MainClass)
        assert isinstance(self.failedAddOperatingSystemTag, Exception)

        assert self.failedAddOperatingSystemTag.id == 1
        assert self.failedAddOperatingSystemTag.targetTag == "office"
        assert self.failedAddOperatingSystemTag.tagAction == "added"
        assert self.failedAddOperatingSystemTag.targetOperatingSystemRelease == "11"
        assert self.failedAddOperatingSystemTag.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedAddOperatingSystemTag.targetComponentName == "test component"
        assert self.failedAddOperatingSystemTag.targetComponentType == "graphicCard"
        assert self.failedAddOperatingSystemTag.targetSystemId == 7
        assert self.failedAddOperatingSystemTag.targetId == 42
        assert self.failedAddOperatingSystemTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedAddOperatingSystemTag.targetClassName == "TestTarget"
        assert self.failedAddOperatingSystemTag.targetClassId == 10
        assert self.failedAddOperatingSystemTag.targetClassCode == 256
        assert self.failedAddOperatingSystemTag.eventType == "failedAddOperatingSystemTag"
        assert self.failedAddOperatingSystemTag.event == "failed add operating system tag"
        assert self.failedAddOperatingSystemTag.classType == "FailedAddOperatingSystemTag"
        assert self.failedAddOperatingSystemTag.className == "FailedAddOperatingSystemTag"
        assert self.failedAddOperatingSystemTag.isConform == True

    def test_creation(self):
        defaultFailedAddOperatingSystemTag = FailedAddOperatingSystemTag()
        assert defaultFailedAddOperatingSystemTag.id == 0
        assert defaultFailedAddOperatingSystemTag.readOnly == True
        assert defaultFailedAddOperatingSystemTag.targetTag == ""
        assert defaultFailedAddOperatingSystemTag.tagAction == "add"
        assert defaultFailedAddOperatingSystemTag.targetOperatingSystemRelease == ""
        assert defaultFailedAddOperatingSystemTag.targetOperatingSystemVersion == ""
        assert defaultFailedAddOperatingSystemTag.targetComponentName == ""
        assert defaultFailedAddOperatingSystemTag.targetComponentType == ""
        assert defaultFailedAddOperatingSystemTag.targetSystemId == 0
        assert defaultFailedAddOperatingSystemTag.targetId == 0
        assert defaultFailedAddOperatingSystemTag.targetClassUuid == ""
        assert defaultFailedAddOperatingSystemTag.targetClassName == ""
        assert defaultFailedAddOperatingSystemTag.targetClassId == 0
        assert defaultFailedAddOperatingSystemTag.targetClassCode == 0
        assert defaultFailedAddOperatingSystemTag.eventType == "operatingSystemTagsError"
        assert defaultFailedAddOperatingSystemTag.event == "failed add operating system tag"
        assert defaultFailedAddOperatingSystemTag.eventCode == 500
        assert defaultFailedAddOperatingSystemTag.eventLevel == 2
        assert defaultFailedAddOperatingSystemTag.classType == "FailedAddOperatingSystemTag"
        assert defaultFailedAddOperatingSystemTag.className == "FailedAddOperatingSystemTag"
        assert defaultFailedAddOperatingSystemTag.isConform == True

        with self.assertRaises(FailedAddOperatingSystemTag):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(OperatingSystemTagsError):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(FailedAddSystemComponentTag):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(ClassError):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(Error):
            raise defaultFailedAddOperatingSystemTag
        with self.assertRaises(Event):
            raise defaultFailedAddOperatingSystemTag

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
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
                FailedAddOperatingSystemTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedAddOperatingSystemTag.to_dict()
        createdFailedAddOperatingSystemTag = FailedAddOperatingSystemTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedAddOperatingSystemTag, FailedAddOperatingSystemTag)
        assert createdFailedAddOperatingSystemTag == self.failedAddOperatingSystemTag
        assert createdFailedAddOperatingSystemTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedAddOperatingSystemTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddOperatingSystemTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedAddOperatingSystemTag = FailedAddOperatingSystemTag.__init_from_json__(self.failedAddOperatingSystemTag.to_json())
        assert isinstance(createdFailedAddOperatingSystemTag, FailedAddOperatingSystemTag)
        assert createdFailedAddOperatingSystemTag == self.failedAddOperatingSystemTag

        with self.assertRaises(TypeError):
            FailedAddOperatingSystemTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddOperatingSystemTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedAddOperatingSystemTag = FailedAddOperatingSystemTag.__init_from_bytes__(self.failedAddOperatingSystemTag.to_bytes())
        assert isinstance(createdFailedAddOperatingSystemTag, FailedAddOperatingSystemTag)
        assert createdFailedAddOperatingSystemTag == self.failedAddOperatingSystemTag

        with self.assertRaises(TypeError):
            FailedAddOperatingSystemTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddOperatingSystemTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedAddOperatingSystemTag, attributeName, newValue)
            assert getattr(self.failedAddOperatingSystemTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddOperatingSystemTag, attributeName, badValue)
            assert getattr(self.failedAddOperatingSystemTag, attributeName) == newValue

            self.failedAddOperatingSystemTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedAddOperatingSystemTag, attributeName, newValue)
            self.failedAddOperatingSystemTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedAddOperatingSystemTag.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedAddOperatingSystemTag, attributeName)
            setattr(self.failedAddOperatingSystemTag, f"_{attributeName}", badValue)
            assert getattr(self.failedAddOperatingSystemTag, f"check_{attributeName}_conformity")() == False
            assert self.failedAddOperatingSystemTag.check_attributes_conformity() == False
            assert self.failedAddOperatingSystemTag.isConform == False
            assert str(self.failedAddOperatingSystemTag) == NOT_CONFORM_TEXT

            setattr(self.failedAddOperatingSystemTag, f"_{attributeName}", value)
            assert getattr(self.failedAddOperatingSystemTag, f"check_{attributeName}_conformity")() == True
            assert self.failedAddOperatingSystemTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedAddOperatingSystemTag.set_target_from_instance(source) == True
        assert self.failedAddOperatingSystemTag.targetId == 55
        assert self.failedAddOperatingSystemTag.targetClassUuid == source.uuid
        assert self.failedAddOperatingSystemTag.targetClassName == source.className
        assert self.failedAddOperatingSystemTag.targetClassId == 12
        assert self.failedAddOperatingSystemTag.targetClassCode == 0x120
        assert self.failedAddOperatingSystemTag.targetComponentName == source.componentName
        assert self.failedAddOperatingSystemTag.targetComponentType == source.componentType
        assert self.failedAddOperatingSystemTag.targetSystemId == source.systemId
        assert self.failedAddOperatingSystemTag.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedAddOperatingSystemTag.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedAddOperatingSystemTag.set_target_from_instance(badSource) == False
        assert self.failedAddOperatingSystemTag.targetId == 55

        source._componentName = 123
        assert self.failedAddOperatingSystemTag.set_target_from_instance(source) == False

        self.failedAddOperatingSystemTag.lock()
        assert self.failedAddOperatingSystemTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedAddOperatingSystemTag.set_target_from_component(source) == True
        assert self.failedAddOperatingSystemTag.targetId == 55
        assert self.failedAddOperatingSystemTag.targetClassUuid == source.uuid
        assert self.failedAddOperatingSystemTag.targetClassName == source.className
        assert self.failedAddOperatingSystemTag.targetClassId == 12
        assert self.failedAddOperatingSystemTag.targetClassCode == 0x120
        assert self.failedAddOperatingSystemTag.targetComponentName == source.componentName
        assert self.failedAddOperatingSystemTag.targetComponentType == source.componentType
        assert self.failedAddOperatingSystemTag.targetSystemId == source.systemId
        assert self.failedAddOperatingSystemTag.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedAddOperatingSystemTag.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedAddOperatingSystemTag.set_target_from_component(badSource) == False
        assert self.failedAddOperatingSystemTag.targetId == 55

        source._componentName = 123
        assert self.failedAddOperatingSystemTag.set_target_from_component(source) == False

        self.failedAddOperatingSystemTag.lock()
        assert self.failedAddOperatingSystemTag.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedAddOperatingSystemTag.update({
            "targetTag": "home",
            "tagAction": "removed",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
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
        assert self.failedAddOperatingSystemTag.targetTag == "home"
        assert self.failedAddOperatingSystemTag.tagAction == "removed"
        assert self.failedAddOperatingSystemTag.targetOperatingSystemRelease == "12"
        assert self.failedAddOperatingSystemTag.targetOperatingSystemVersion == "12.0.1"
        assert self.failedAddOperatingSystemTag.targetComponentName == "new component"
        assert self.failedAddOperatingSystemTag.targetComponentType == "soundCard"
        assert self.failedAddOperatingSystemTag.targetSystemId == 8
        assert self.failedAddOperatingSystemTag.targetId == 43
        assert self.failedAddOperatingSystemTag.targetClassUuid == "new-target-uuid"
        assert self.failedAddOperatingSystemTag.targetClassName == "NewTarget"
        assert self.failedAddOperatingSystemTag.targetClassId == 11
        assert self.failedAddOperatingSystemTag.targetClassCode == 257
        assert self.failedAddOperatingSystemTag.description == "updated"

        assert self.failedAddOperatingSystemTag.update({"unknownKey": 1}) == False
        assert self.failedAddOperatingSystemTag.update("not_a_dict") == False
        assert self.failedAddOperatingSystemTag.update({"readOnly": True}) == True
        assert self.failedAddOperatingSystemTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedAddOperatingSystemTag.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedAddOperatingSystemTag.checksum
        assert "checksum" not in self.failedAddOperatingSystemTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedAddOperatingSystemTag(readOnly=False)
        assert target.from_dict(self.failedAddOperatingSystemTag.to_dict()) == True
        assert target == self.failedAddOperatingSystemTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedAddOperatingSystemTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedAddOperatingSystemTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedAddOperatingSystemTag)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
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
        assert self.failedAddOperatingSystemTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedAddOperatingSystemTag.uuid == "restored-uuid"
        assert self.failedAddOperatingSystemTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedAddOperatingSystemTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedAddOperatingSystemTag.checksum
        assert self.failedAddOperatingSystemTag.restore_identity({}) == False
        assert self.failedAddOperatingSystemTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedAddOperatingSystemTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedAddOperatingSystemTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedAddOperatingSystemTag.clone()
            assert clone.uuid != self.failedAddOperatingSystemTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedAddOperatingSystemTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedAddOperatingSystemTag = self.build_failedAddOperatingSystemTag(readOnly=True)
        assert lockedFailedAddOperatingSystemTag.unlock() == True
        assert lockedFailedAddOperatingSystemTag.instanceVersion == 2
        assert lockedFailedAddOperatingSystemTag.unlock() == False
        assert lockedFailedAddOperatingSystemTag.instanceVersion == 2
