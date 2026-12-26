"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemDescription import *

class Test_failedUpdateOperatingSystemDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemDescription

            attribute:
                failedUpdateOperatingSystemDescription: class to test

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

    def build_failedUpdateOperatingSystemDescription(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemDescription(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="failedUpdateOperatingSystemDescription",
            event="failed update operating system description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemDescription",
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
            self.failedUpdateOperatingSystemDescription = self.build_failedUpdateOperatingSystemDescription()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateOperatingSystemDescription, FailedUpdateOperatingSystemDescription)
        assert isinstance(self.failedUpdateOperatingSystemDescription, OperatingSystemMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemDescription, OperatingSystemError)
        assert isinstance(self.failedUpdateOperatingSystemDescription, OperatingSystemEvent)
        assert isinstance(self.failedUpdateOperatingSystemDescription, FailedUpdateSystemComponentDescription)
        assert isinstance(self.failedUpdateOperatingSystemDescription, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemDescription, SystemComponentError)
        assert isinstance(self.failedUpdateOperatingSystemDescription, SystemComponentEvent)
        assert isinstance(self.failedUpdateOperatingSystemDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateOperatingSystemDescription, ClassError)
        assert isinstance(self.failedUpdateOperatingSystemDescription, ClassEvent)
        assert isinstance(self.failedUpdateOperatingSystemDescription, Error)
        assert isinstance(self.failedUpdateOperatingSystemDescription, Event)
        assert isinstance(self.failedUpdateOperatingSystemDescription, MainClass)
        assert isinstance(self.failedUpdateOperatingSystemDescription, Exception)

        assert self.failedUpdateOperatingSystemDescription.id == 1
        assert self.failedUpdateOperatingSystemDescription.metadataField == "description"
        assert self.failedUpdateOperatingSystemDescription.modifiedKeys == ["description"]
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemRelease == "11"
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUpdateOperatingSystemDescription.targetComponentName == "test component"
        assert self.failedUpdateOperatingSystemDescription.targetComponentType == "graphicCard"
        assert self.failedUpdateOperatingSystemDescription.targetSystemId == 7
        assert self.failedUpdateOperatingSystemDescription.targetId == 42
        assert self.failedUpdateOperatingSystemDescription.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateOperatingSystemDescription.targetClassName == "TestTarget"
        assert self.failedUpdateOperatingSystemDescription.targetClassId == 10
        assert self.failedUpdateOperatingSystemDescription.targetClassCode == 256
        assert self.failedUpdateOperatingSystemDescription.eventType == "failedUpdateOperatingSystemDescription"
        assert self.failedUpdateOperatingSystemDescription.event == "failed update operating system description"
        assert self.failedUpdateOperatingSystemDescription.classType == "FailedUpdateOperatingSystemDescription"
        assert self.failedUpdateOperatingSystemDescription.className == "FailedUpdateOperatingSystemDescription"
        assert self.failedUpdateOperatingSystemDescription.isConform == True

    def test_creation(self):
        defaultFailedUpdateOperatingSystemDescription = FailedUpdateOperatingSystemDescription()
        assert defaultFailedUpdateOperatingSystemDescription.id == 0
        assert defaultFailedUpdateOperatingSystemDescription.readOnly == True
        assert defaultFailedUpdateOperatingSystemDescription.metadataField == "description"
        assert defaultFailedUpdateOperatingSystemDescription.modifiedKeys == ["description"]
        assert defaultFailedUpdateOperatingSystemDescription.targetOperatingSystemRelease == ""
        assert defaultFailedUpdateOperatingSystemDescription.targetOperatingSystemVersion == ""
        assert defaultFailedUpdateOperatingSystemDescription.targetComponentName == ""
        assert defaultFailedUpdateOperatingSystemDescription.targetComponentType == ""
        assert defaultFailedUpdateOperatingSystemDescription.targetSystemId == 0
        assert defaultFailedUpdateOperatingSystemDescription.targetId == 0
        assert defaultFailedUpdateOperatingSystemDescription.targetClassUuid == ""
        assert defaultFailedUpdateOperatingSystemDescription.targetClassName == ""
        assert defaultFailedUpdateOperatingSystemDescription.targetClassId == 0
        assert defaultFailedUpdateOperatingSystemDescription.targetClassCode == 0
        assert defaultFailedUpdateOperatingSystemDescription.eventType == "operatingSystemMetadataError"
        assert defaultFailedUpdateOperatingSystemDescription.event == "failed update operating system description"
        assert defaultFailedUpdateOperatingSystemDescription.eventCode == 500
        assert defaultFailedUpdateOperatingSystemDescription.eventLevel == 2
        assert defaultFailedUpdateOperatingSystemDescription.classType == "FailedUpdateOperatingSystemDescription"
        assert defaultFailedUpdateOperatingSystemDescription.className == "FailedUpdateOperatingSystemDescription"
        assert defaultFailedUpdateOperatingSystemDescription.isConform == True

        with self.assertRaises(FailedUpdateOperatingSystemDescription):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(OperatingSystemMetadataError):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(FailedUpdateSystemComponentDescription):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(Error):
            raise defaultFailedUpdateOperatingSystemDescription
        with self.assertRaises(Event):
            raise defaultFailedUpdateOperatingSystemDescription

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                FailedUpdateOperatingSystemDescription(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateOperatingSystemDescription.to_dict()
        createdFailedUpdateOperatingSystemDescription = FailedUpdateOperatingSystemDescription.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateOperatingSystemDescription, FailedUpdateOperatingSystemDescription)
        assert createdFailedUpdateOperatingSystemDescription == self.failedUpdateOperatingSystemDescription
        assert createdFailedUpdateOperatingSystemDescription.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemDescription.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateOperatingSystemDescription = FailedUpdateOperatingSystemDescription.__init_from_json__(self.failedUpdateOperatingSystemDescription.to_json())
        assert isinstance(createdFailedUpdateOperatingSystemDescription, FailedUpdateOperatingSystemDescription)
        assert createdFailedUpdateOperatingSystemDescription == self.failedUpdateOperatingSystemDescription

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemDescription.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateOperatingSystemDescription = FailedUpdateOperatingSystemDescription.__init_from_bytes__(self.failedUpdateOperatingSystemDescription.to_bytes())
        assert isinstance(createdFailedUpdateOperatingSystemDescription, FailedUpdateOperatingSystemDescription)
        assert createdFailedUpdateOperatingSystemDescription == self.failedUpdateOperatingSystemDescription

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemDescription.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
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
            setattr(self.failedUpdateOperatingSystemDescription, attributeName, newValue)
            assert getattr(self.failedUpdateOperatingSystemDescription, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateOperatingSystemDescription, attributeName, badValue)
            assert getattr(self.failedUpdateOperatingSystemDescription, attributeName) == newValue

            self.failedUpdateOperatingSystemDescription.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateOperatingSystemDescription, attributeName, newValue)
            self.failedUpdateOperatingSystemDescription.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateOperatingSystemDescription.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
            value = getattr(self.failedUpdateOperatingSystemDescription, attributeName)
            setattr(self.failedUpdateOperatingSystemDescription, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateOperatingSystemDescription, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateOperatingSystemDescription.check_attributes_conformity() == False
            assert self.failedUpdateOperatingSystemDescription.isConform == False
            assert str(self.failedUpdateOperatingSystemDescription) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateOperatingSystemDescription, f"_{attributeName}", value)
            assert getattr(self.failedUpdateOperatingSystemDescription, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateOperatingSystemDescription.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemDescription.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemDescription.targetId == 55
        assert self.failedUpdateOperatingSystemDescription.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemDescription.targetClassName == source.className
        assert self.failedUpdateOperatingSystemDescription.targetClassId == 12
        assert self.failedUpdateOperatingSystemDescription.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemDescription.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemDescription.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemDescription.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemDescription.set_target_from_instance(badSource) == False
        assert self.failedUpdateOperatingSystemDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemDescription.set_target_from_instance(source) == False

        self.failedUpdateOperatingSystemDescription.lock()
        assert self.failedUpdateOperatingSystemDescription.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemDescription.set_target_from_component(source) == True
        assert self.failedUpdateOperatingSystemDescription.targetId == 55
        assert self.failedUpdateOperatingSystemDescription.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemDescription.targetClassName == source.className
        assert self.failedUpdateOperatingSystemDescription.targetClassId == 12
        assert self.failedUpdateOperatingSystemDescription.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemDescription.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemDescription.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemDescription.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemDescription.set_target_from_component(badSource) == False
        assert self.failedUpdateOperatingSystemDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemDescription.set_target_from_component(source) == False

        self.failedUpdateOperatingSystemDescription.lock()
        assert self.failedUpdateOperatingSystemDescription.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateOperatingSystemDescription.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.failedUpdateOperatingSystemDescription.metadataField == "tags"
        assert self.failedUpdateOperatingSystemDescription.modifiedKeys == ["tags"]
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemRelease == "12"
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUpdateOperatingSystemDescription.targetComponentName == "new component"
        assert self.failedUpdateOperatingSystemDescription.targetComponentType == "soundCard"
        assert self.failedUpdateOperatingSystemDescription.targetSystemId == 8
        assert self.failedUpdateOperatingSystemDescription.targetId == 43
        assert self.failedUpdateOperatingSystemDescription.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateOperatingSystemDescription.targetClassName == "NewTarget"
        assert self.failedUpdateOperatingSystemDescription.targetClassId == 11
        assert self.failedUpdateOperatingSystemDescription.targetClassCode == 257
        assert self.failedUpdateOperatingSystemDescription.description == "updated"

        assert self.failedUpdateOperatingSystemDescription.update({"unknownKey": 1}) == False
        assert self.failedUpdateOperatingSystemDescription.update("not_a_dict") == False
        assert self.failedUpdateOperatingSystemDescription.update({"readOnly": True}) == True
        assert self.failedUpdateOperatingSystemDescription.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateOperatingSystemDescription.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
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
        assert data["checksum"] == self.failedUpdateOperatingSystemDescription.checksum
        assert "checksum" not in self.failedUpdateOperatingSystemDescription.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateOperatingSystemDescription(readOnly=False)
        assert target.from_dict(self.failedUpdateOperatingSystemDescription.to_dict()) == True
        assert target == self.failedUpdateOperatingSystemDescription

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateOperatingSystemDescription.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateOperatingSystemDescription.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateOperatingSystemDescription)
        assert "metadataField: description" in text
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
        assert self.failedUpdateOperatingSystemDescription.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateOperatingSystemDescription.uuid == "restored-uuid"
        assert self.failedUpdateOperatingSystemDescription.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateOperatingSystemDescription.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateOperatingSystemDescription.checksum
        assert self.failedUpdateOperatingSystemDescription.restore_identity({}) == False
        assert self.failedUpdateOperatingSystemDescription.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateOperatingSystemDescription.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateOperatingSystemDescription.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateOperatingSystemDescription.clone()
            assert clone.uuid != self.failedUpdateOperatingSystemDescription.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateOperatingSystemDescription.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateOperatingSystemDescription = self.build_failedUpdateOperatingSystemDescription(readOnly=True)
        assert lockedFailedUpdateOperatingSystemDescription.unlock() == True
        assert lockedFailedUpdateOperatingSystemDescription.instanceVersion == 2
        assert lockedFailedUpdateOperatingSystemDescription.unlock() == False
        assert lockedFailedUpdateOperatingSystemDescription.instanceVersion == 2
