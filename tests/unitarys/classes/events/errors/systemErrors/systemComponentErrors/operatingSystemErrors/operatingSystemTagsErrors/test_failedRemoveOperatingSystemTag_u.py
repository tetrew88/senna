"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedRemoveOperatingSystemTag import *

class Test_failedRemoveOperatingSystemTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveOperatingSystemTag

            attribute:
                failedRemoveOperatingSystemTag: class to test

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

    def build_failedRemoveOperatingSystemTag(self, readOnly: bool = False):
        return FailedRemoveOperatingSystemTag(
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
            eventType="failedRemoveOperatingSystemTag",
            event="failed remove operating system tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveOperatingSystemTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveOperatingSystemTag",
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
            self.failedRemoveOperatingSystemTag = self.build_failedRemoveOperatingSystemTag()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRemoveOperatingSystemTag, FailedRemoveOperatingSystemTag)
        assert isinstance(self.failedRemoveOperatingSystemTag, OperatingSystemTagsError)
        assert isinstance(self.failedRemoveOperatingSystemTag, OperatingSystemError)
        assert isinstance(self.failedRemoveOperatingSystemTag, OperatingSystemEvent)
        assert isinstance(self.failedRemoveOperatingSystemTag, FailedRemoveSystemComponentTag)
        assert isinstance(self.failedRemoveOperatingSystemTag, SystemComponentTagsError)
        assert isinstance(self.failedRemoveOperatingSystemTag, SystemComponentError)
        assert isinstance(self.failedRemoveOperatingSystemTag, SystemComponentEvent)
        assert isinstance(self.failedRemoveOperatingSystemTag, ClassTagsError)
        assert isinstance(self.failedRemoveOperatingSystemTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveOperatingSystemTag, ClassError)
        assert isinstance(self.failedRemoveOperatingSystemTag, ClassEvent)
        assert isinstance(self.failedRemoveOperatingSystemTag, Error)
        assert isinstance(self.failedRemoveOperatingSystemTag, Event)
        assert isinstance(self.failedRemoveOperatingSystemTag, MainClass)
        assert isinstance(self.failedRemoveOperatingSystemTag, Exception)

        assert self.failedRemoveOperatingSystemTag.id == 1
        assert self.failedRemoveOperatingSystemTag.targetTag == "office"
        assert self.failedRemoveOperatingSystemTag.tagAction == "added"
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemRelease == "11"
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedRemoveOperatingSystemTag.targetComponentName == "test component"
        assert self.failedRemoveOperatingSystemTag.targetComponentType == "graphicCard"
        assert self.failedRemoveOperatingSystemTag.targetSystemId == 7
        assert self.failedRemoveOperatingSystemTag.targetId == 42
        assert self.failedRemoveOperatingSystemTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRemoveOperatingSystemTag.targetClassName == "TestTarget"
        assert self.failedRemoveOperatingSystemTag.targetClassId == 10
        assert self.failedRemoveOperatingSystemTag.targetClassCode == 256
        assert self.failedRemoveOperatingSystemTag.eventType == "failedRemoveOperatingSystemTag"
        assert self.failedRemoveOperatingSystemTag.event == "failed remove operating system tag"
        assert self.failedRemoveOperatingSystemTag.classType == "FailedRemoveOperatingSystemTag"
        assert self.failedRemoveOperatingSystemTag.className == "FailedRemoveOperatingSystemTag"
        assert self.failedRemoveOperatingSystemTag.isConform == True

    def test_creation(self):
        defaultFailedRemoveOperatingSystemTag = FailedRemoveOperatingSystemTag()
        assert defaultFailedRemoveOperatingSystemTag.id == 0
        assert defaultFailedRemoveOperatingSystemTag.readOnly == True
        assert defaultFailedRemoveOperatingSystemTag.targetTag == ""
        assert defaultFailedRemoveOperatingSystemTag.tagAction == "remove"
        assert defaultFailedRemoveOperatingSystemTag.targetOperatingSystemRelease == ""
        assert defaultFailedRemoveOperatingSystemTag.targetOperatingSystemVersion == ""
        assert defaultFailedRemoveOperatingSystemTag.targetComponentName == ""
        assert defaultFailedRemoveOperatingSystemTag.targetComponentType == ""
        assert defaultFailedRemoveOperatingSystemTag.targetSystemId == 0
        assert defaultFailedRemoveOperatingSystemTag.targetId == 0
        assert defaultFailedRemoveOperatingSystemTag.targetClassUuid == ""
        assert defaultFailedRemoveOperatingSystemTag.targetClassName == ""
        assert defaultFailedRemoveOperatingSystemTag.targetClassId == 0
        assert defaultFailedRemoveOperatingSystemTag.targetClassCode == 0
        assert defaultFailedRemoveOperatingSystemTag.eventType == "operatingSystemTagsError"
        assert defaultFailedRemoveOperatingSystemTag.event == "failed remove operating system tag"
        assert defaultFailedRemoveOperatingSystemTag.eventCode == 500
        assert defaultFailedRemoveOperatingSystemTag.eventLevel == 2
        assert defaultFailedRemoveOperatingSystemTag.classType == "FailedRemoveOperatingSystemTag"
        assert defaultFailedRemoveOperatingSystemTag.className == "FailedRemoveOperatingSystemTag"
        assert defaultFailedRemoveOperatingSystemTag.isConform == True

        with self.assertRaises(FailedRemoveOperatingSystemTag):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(OperatingSystemTagsError):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(FailedRemoveSystemComponentTag):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(ClassError):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(Error):
            raise defaultFailedRemoveOperatingSystemTag
        with self.assertRaises(Event):
            raise defaultFailedRemoveOperatingSystemTag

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
                FailedRemoveOperatingSystemTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRemoveOperatingSystemTag.to_dict()
        createdFailedRemoveOperatingSystemTag = FailedRemoveOperatingSystemTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedRemoveOperatingSystemTag, FailedRemoveOperatingSystemTag)
        assert createdFailedRemoveOperatingSystemTag == self.failedRemoveOperatingSystemTag
        assert createdFailedRemoveOperatingSystemTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRemoveOperatingSystemTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveOperatingSystemTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRemoveOperatingSystemTag = FailedRemoveOperatingSystemTag.__init_from_json__(self.failedRemoveOperatingSystemTag.to_json())
        assert isinstance(createdFailedRemoveOperatingSystemTag, FailedRemoveOperatingSystemTag)
        assert createdFailedRemoveOperatingSystemTag == self.failedRemoveOperatingSystemTag

        with self.assertRaises(TypeError):
            FailedRemoveOperatingSystemTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveOperatingSystemTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRemoveOperatingSystemTag = FailedRemoveOperatingSystemTag.__init_from_bytes__(self.failedRemoveOperatingSystemTag.to_bytes())
        assert isinstance(createdFailedRemoveOperatingSystemTag, FailedRemoveOperatingSystemTag)
        assert createdFailedRemoveOperatingSystemTag == self.failedRemoveOperatingSystemTag

        with self.assertRaises(TypeError):
            FailedRemoveOperatingSystemTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveOperatingSystemTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRemoveOperatingSystemTag, attributeName, newValue)
            assert getattr(self.failedRemoveOperatingSystemTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveOperatingSystemTag, attributeName, badValue)
            assert getattr(self.failedRemoveOperatingSystemTag, attributeName) == newValue

            self.failedRemoveOperatingSystemTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRemoveOperatingSystemTag, attributeName, newValue)
            self.failedRemoveOperatingSystemTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRemoveOperatingSystemTag.check_attributes_conformity() == True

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
            value = getattr(self.failedRemoveOperatingSystemTag, attributeName)
            setattr(self.failedRemoveOperatingSystemTag, f"_{attributeName}", badValue)
            assert getattr(self.failedRemoveOperatingSystemTag, f"check_{attributeName}_conformity")() == False
            assert self.failedRemoveOperatingSystemTag.check_attributes_conformity() == False
            assert self.failedRemoveOperatingSystemTag.isConform == False
            assert str(self.failedRemoveOperatingSystemTag) == NOT_CONFORM_TEXT

            setattr(self.failedRemoveOperatingSystemTag, f"_{attributeName}", value)
            assert getattr(self.failedRemoveOperatingSystemTag, f"check_{attributeName}_conformity")() == True
            assert self.failedRemoveOperatingSystemTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRemoveOperatingSystemTag.set_target_from_instance(source) == True
        assert self.failedRemoveOperatingSystemTag.targetId == 55
        assert self.failedRemoveOperatingSystemTag.targetClassUuid == source.uuid
        assert self.failedRemoveOperatingSystemTag.targetClassName == source.className
        assert self.failedRemoveOperatingSystemTag.targetClassId == 12
        assert self.failedRemoveOperatingSystemTag.targetClassCode == 0x120
        assert self.failedRemoveOperatingSystemTag.targetComponentName == source.componentName
        assert self.failedRemoveOperatingSystemTag.targetComponentType == source.componentType
        assert self.failedRemoveOperatingSystemTag.targetSystemId == source.systemId
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedRemoveOperatingSystemTag.set_target_from_instance(badSource) == False
        assert self.failedRemoveOperatingSystemTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveOperatingSystemTag.set_target_from_instance(source) == False

        self.failedRemoveOperatingSystemTag.lock()
        assert self.failedRemoveOperatingSystemTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRemoveOperatingSystemTag.set_target_from_component(source) == True
        assert self.failedRemoveOperatingSystemTag.targetId == 55
        assert self.failedRemoveOperatingSystemTag.targetClassUuid == source.uuid
        assert self.failedRemoveOperatingSystemTag.targetClassName == source.className
        assert self.failedRemoveOperatingSystemTag.targetClassId == 12
        assert self.failedRemoveOperatingSystemTag.targetClassCode == 0x120
        assert self.failedRemoveOperatingSystemTag.targetComponentName == source.componentName
        assert self.failedRemoveOperatingSystemTag.targetComponentType == source.componentType
        assert self.failedRemoveOperatingSystemTag.targetSystemId == source.systemId
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedRemoveOperatingSystemTag.set_target_from_component(badSource) == False
        assert self.failedRemoveOperatingSystemTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveOperatingSystemTag.set_target_from_component(source) == False

        self.failedRemoveOperatingSystemTag.lock()
        assert self.failedRemoveOperatingSystemTag.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRemoveOperatingSystemTag.update({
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
        assert self.failedRemoveOperatingSystemTag.targetTag == "home"
        assert self.failedRemoveOperatingSystemTag.tagAction == "removed"
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemRelease == "12"
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemVersion == "12.0.1"
        assert self.failedRemoveOperatingSystemTag.targetComponentName == "new component"
        assert self.failedRemoveOperatingSystemTag.targetComponentType == "soundCard"
        assert self.failedRemoveOperatingSystemTag.targetSystemId == 8
        assert self.failedRemoveOperatingSystemTag.targetId == 43
        assert self.failedRemoveOperatingSystemTag.targetClassUuid == "new-target-uuid"
        assert self.failedRemoveOperatingSystemTag.targetClassName == "NewTarget"
        assert self.failedRemoveOperatingSystemTag.targetClassId == 11
        assert self.failedRemoveOperatingSystemTag.targetClassCode == 257
        assert self.failedRemoveOperatingSystemTag.description == "updated"

        assert self.failedRemoveOperatingSystemTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveOperatingSystemTag.update("not_a_dict") == False
        assert self.failedRemoveOperatingSystemTag.update({"readOnly": True}) == True
        assert self.failedRemoveOperatingSystemTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRemoveOperatingSystemTag.to_dict()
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
        assert data["checksum"] == self.failedRemoveOperatingSystemTag.checksum
        assert "checksum" not in self.failedRemoveOperatingSystemTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRemoveOperatingSystemTag(readOnly=False)
        assert target.from_dict(self.failedRemoveOperatingSystemTag.to_dict()) == True
        assert target == self.failedRemoveOperatingSystemTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRemoveOperatingSystemTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRemoveOperatingSystemTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRemoveOperatingSystemTag)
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
        assert self.failedRemoveOperatingSystemTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRemoveOperatingSystemTag.uuid == "restored-uuid"
        assert self.failedRemoveOperatingSystemTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRemoveOperatingSystemTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRemoveOperatingSystemTag.checksum
        assert self.failedRemoveOperatingSystemTag.restore_identity({}) == False
        assert self.failedRemoveOperatingSystemTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRemoveOperatingSystemTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRemoveOperatingSystemTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRemoveOperatingSystemTag.clone()
            assert clone.uuid != self.failedRemoveOperatingSystemTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRemoveOperatingSystemTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRemoveOperatingSystemTag = self.build_failedRemoveOperatingSystemTag(readOnly=True)
        assert lockedFailedRemoveOperatingSystemTag.unlock() == True
        assert lockedFailedRemoveOperatingSystemTag.instanceVersion == 2
        assert lockedFailedRemoveOperatingSystemTag.unlock() == False
        assert lockedFailedRemoveOperatingSystemTag.instanceVersion == 2
