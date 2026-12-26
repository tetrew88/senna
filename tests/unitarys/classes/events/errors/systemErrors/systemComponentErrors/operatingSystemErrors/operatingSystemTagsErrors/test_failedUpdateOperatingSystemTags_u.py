"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedUpdateOperatingSystemTags import *

class Test_failedUpdateOperatingSystemTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemTags

            attribute:
                failedUpdateOperatingSystemTags: class to test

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

    def build_failedUpdateOperatingSystemTags(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemTags(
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
            eventType="failedUpdateOperatingSystemTags",
            event="failed update operating system tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemTags",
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
            self.failedUpdateOperatingSystemTags = self.build_failedUpdateOperatingSystemTags()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateOperatingSystemTags, FailedUpdateOperatingSystemTags)
        assert isinstance(self.failedUpdateOperatingSystemTags, OperatingSystemTagsError)
        assert isinstance(self.failedUpdateOperatingSystemTags, OperatingSystemError)
        assert isinstance(self.failedUpdateOperatingSystemTags, OperatingSystemEvent)
        assert isinstance(self.failedUpdateOperatingSystemTags, FailedUpdateSystemComponentTags)
        assert isinstance(self.failedUpdateOperatingSystemTags, SystemComponentTagsError)
        assert isinstance(self.failedUpdateOperatingSystemTags, SystemComponentError)
        assert isinstance(self.failedUpdateOperatingSystemTags, SystemComponentEvent)
        assert isinstance(self.failedUpdateOperatingSystemTags, ClassTagsError)
        assert isinstance(self.failedUpdateOperatingSystemTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateOperatingSystemTags, ClassError)
        assert isinstance(self.failedUpdateOperatingSystemTags, ClassEvent)
        assert isinstance(self.failedUpdateOperatingSystemTags, Error)
        assert isinstance(self.failedUpdateOperatingSystemTags, Event)
        assert isinstance(self.failedUpdateOperatingSystemTags, MainClass)
        assert isinstance(self.failedUpdateOperatingSystemTags, Exception)

        assert self.failedUpdateOperatingSystemTags.id == 1
        assert self.failedUpdateOperatingSystemTags.targetTag == "office"
        assert self.failedUpdateOperatingSystemTags.tagAction == "added"
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemRelease == "11"
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUpdateOperatingSystemTags.targetComponentName == "test component"
        assert self.failedUpdateOperatingSystemTags.targetComponentType == "graphicCard"
        assert self.failedUpdateOperatingSystemTags.targetSystemId == 7
        assert self.failedUpdateOperatingSystemTags.targetId == 42
        assert self.failedUpdateOperatingSystemTags.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateOperatingSystemTags.targetClassName == "TestTarget"
        assert self.failedUpdateOperatingSystemTags.targetClassId == 10
        assert self.failedUpdateOperatingSystemTags.targetClassCode == 256
        assert self.failedUpdateOperatingSystemTags.eventType == "failedUpdateOperatingSystemTags"
        assert self.failedUpdateOperatingSystemTags.event == "failed update operating system tags"
        assert self.failedUpdateOperatingSystemTags.classType == "FailedUpdateOperatingSystemTags"
        assert self.failedUpdateOperatingSystemTags.className == "FailedUpdateOperatingSystemTags"
        assert self.failedUpdateOperatingSystemTags.isConform == True

    def test_creation(self):
        defaultFailedUpdateOperatingSystemTags = FailedUpdateOperatingSystemTags()
        assert defaultFailedUpdateOperatingSystemTags.id == 0
        assert defaultFailedUpdateOperatingSystemTags.readOnly == True
        assert defaultFailedUpdateOperatingSystemTags.targetTag == ""
        assert defaultFailedUpdateOperatingSystemTags.tagAction == "update"
        assert defaultFailedUpdateOperatingSystemTags.targetOperatingSystemRelease == ""
        assert defaultFailedUpdateOperatingSystemTags.targetOperatingSystemVersion == ""
        assert defaultFailedUpdateOperatingSystemTags.targetComponentName == ""
        assert defaultFailedUpdateOperatingSystemTags.targetComponentType == ""
        assert defaultFailedUpdateOperatingSystemTags.targetSystemId == 0
        assert defaultFailedUpdateOperatingSystemTags.targetId == 0
        assert defaultFailedUpdateOperatingSystemTags.targetClassUuid == ""
        assert defaultFailedUpdateOperatingSystemTags.targetClassName == ""
        assert defaultFailedUpdateOperatingSystemTags.targetClassId == 0
        assert defaultFailedUpdateOperatingSystemTags.targetClassCode == 0
        assert defaultFailedUpdateOperatingSystemTags.eventType == "operatingSystemTagsError"
        assert defaultFailedUpdateOperatingSystemTags.event == "failed update operating system tags"
        assert defaultFailedUpdateOperatingSystemTags.eventCode == 500
        assert defaultFailedUpdateOperatingSystemTags.eventLevel == 2
        assert defaultFailedUpdateOperatingSystemTags.classType == "FailedUpdateOperatingSystemTags"
        assert defaultFailedUpdateOperatingSystemTags.className == "FailedUpdateOperatingSystemTags"
        assert defaultFailedUpdateOperatingSystemTags.isConform == True

        with self.assertRaises(FailedUpdateOperatingSystemTags):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(OperatingSystemTagsError):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(FailedUpdateSystemComponentTags):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(ClassTagsError):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(Error):
            raise defaultFailedUpdateOperatingSystemTags
        with self.assertRaises(Event):
            raise defaultFailedUpdateOperatingSystemTags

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
                FailedUpdateOperatingSystemTags(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateOperatingSystemTags.to_dict()
        createdFailedUpdateOperatingSystemTags = FailedUpdateOperatingSystemTags.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateOperatingSystemTags, FailedUpdateOperatingSystemTags)
        assert createdFailedUpdateOperatingSystemTags == self.failedUpdateOperatingSystemTags
        assert createdFailedUpdateOperatingSystemTags.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemTags.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateOperatingSystemTags = FailedUpdateOperatingSystemTags.__init_from_json__(self.failedUpdateOperatingSystemTags.to_json())
        assert isinstance(createdFailedUpdateOperatingSystemTags, FailedUpdateOperatingSystemTags)
        assert createdFailedUpdateOperatingSystemTags == self.failedUpdateOperatingSystemTags

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemTags.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateOperatingSystemTags = FailedUpdateOperatingSystemTags.__init_from_bytes__(self.failedUpdateOperatingSystemTags.to_bytes())
        assert isinstance(createdFailedUpdateOperatingSystemTags, FailedUpdateOperatingSystemTags)
        assert createdFailedUpdateOperatingSystemTags == self.failedUpdateOperatingSystemTags

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemTags.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateOperatingSystemTags, attributeName, newValue)
            assert getattr(self.failedUpdateOperatingSystemTags, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateOperatingSystemTags, attributeName, badValue)
            assert getattr(self.failedUpdateOperatingSystemTags, attributeName) == newValue

            self.failedUpdateOperatingSystemTags.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateOperatingSystemTags, attributeName, newValue)
            self.failedUpdateOperatingSystemTags.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateOperatingSystemTags.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateOperatingSystemTags, attributeName)
            setattr(self.failedUpdateOperatingSystemTags, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateOperatingSystemTags, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateOperatingSystemTags.check_attributes_conformity() == False
            assert self.failedUpdateOperatingSystemTags.isConform == False
            assert str(self.failedUpdateOperatingSystemTags) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateOperatingSystemTags, f"_{attributeName}", value)
            assert getattr(self.failedUpdateOperatingSystemTags, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateOperatingSystemTags.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemTags.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemTags.targetId == 55
        assert self.failedUpdateOperatingSystemTags.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemTags.targetClassName == source.className
        assert self.failedUpdateOperatingSystemTags.targetClassId == 12
        assert self.failedUpdateOperatingSystemTags.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemTags.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemTags.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemTags.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemTags.set_target_from_instance(badSource) == False
        assert self.failedUpdateOperatingSystemTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemTags.set_target_from_instance(source) == False

        self.failedUpdateOperatingSystemTags.lock()
        assert self.failedUpdateOperatingSystemTags.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemTags.set_target_from_component(source) == True
        assert self.failedUpdateOperatingSystemTags.targetId == 55
        assert self.failedUpdateOperatingSystemTags.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemTags.targetClassName == source.className
        assert self.failedUpdateOperatingSystemTags.targetClassId == 12
        assert self.failedUpdateOperatingSystemTags.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemTags.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemTags.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemTags.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemTags.set_target_from_component(badSource) == False
        assert self.failedUpdateOperatingSystemTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemTags.set_target_from_component(source) == False

        self.failedUpdateOperatingSystemTags.lock()
        assert self.failedUpdateOperatingSystemTags.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateOperatingSystemTags.update({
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
        assert self.failedUpdateOperatingSystemTags.targetTag == "home"
        assert self.failedUpdateOperatingSystemTags.tagAction == "removed"
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemRelease == "12"
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUpdateOperatingSystemTags.targetComponentName == "new component"
        assert self.failedUpdateOperatingSystemTags.targetComponentType == "soundCard"
        assert self.failedUpdateOperatingSystemTags.targetSystemId == 8
        assert self.failedUpdateOperatingSystemTags.targetId == 43
        assert self.failedUpdateOperatingSystemTags.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateOperatingSystemTags.targetClassName == "NewTarget"
        assert self.failedUpdateOperatingSystemTags.targetClassId == 11
        assert self.failedUpdateOperatingSystemTags.targetClassCode == 257
        assert self.failedUpdateOperatingSystemTags.description == "updated"

        assert self.failedUpdateOperatingSystemTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateOperatingSystemTags.update("not_a_dict") == False
        assert self.failedUpdateOperatingSystemTags.update({"readOnly": True}) == True
        assert self.failedUpdateOperatingSystemTags.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateOperatingSystemTags.to_dict()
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
        assert data["checksum"] == self.failedUpdateOperatingSystemTags.checksum
        assert "checksum" not in self.failedUpdateOperatingSystemTags.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateOperatingSystemTags(readOnly=False)
        assert target.from_dict(self.failedUpdateOperatingSystemTags.to_dict()) == True
        assert target == self.failedUpdateOperatingSystemTags

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateOperatingSystemTags.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateOperatingSystemTags.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateOperatingSystemTags)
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
        assert self.failedUpdateOperatingSystemTags.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateOperatingSystemTags.uuid == "restored-uuid"
        assert self.failedUpdateOperatingSystemTags.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateOperatingSystemTags.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateOperatingSystemTags.checksum
        assert self.failedUpdateOperatingSystemTags.restore_identity({}) == False
        assert self.failedUpdateOperatingSystemTags.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateOperatingSystemTags.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateOperatingSystemTags.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateOperatingSystemTags.clone()
            assert clone.uuid != self.failedUpdateOperatingSystemTags.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateOperatingSystemTags.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateOperatingSystemTags = self.build_failedUpdateOperatingSystemTags(readOnly=True)
        assert lockedFailedUpdateOperatingSystemTags.unlock() == True
        assert lockedFailedUpdateOperatingSystemTags.instanceVersion == 2
        assert lockedFailedUpdateOperatingSystemTags.unlock() == False
        assert lockedFailedUpdateOperatingSystemTags.instanceVersion == 2
