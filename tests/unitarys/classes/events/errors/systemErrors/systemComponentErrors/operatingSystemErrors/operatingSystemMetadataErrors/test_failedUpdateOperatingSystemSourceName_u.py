"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemSourceName import *

class Test_failedUpdateOperatingSystemSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemSourceName

            attribute:
                failedUpdateOperatingSystemSourceName: class to test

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

    def build_failedUpdateOperatingSystemSourceName(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemSourceName(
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
            eventType="failedUpdateOperatingSystemSourceName",
            event="failed update operating system source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemSourceName",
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
            self.failedUpdateOperatingSystemSourceName = self.build_failedUpdateOperatingSystemSourceName()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateOperatingSystemSourceName, FailedUpdateOperatingSystemSourceName)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, OperatingSystemMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, OperatingSystemError)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, OperatingSystemEvent)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, FailedUpdateSystemComponentSourceName)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, SystemComponentError)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, SystemComponentEvent)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, ClassError)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, ClassEvent)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, Error)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, Event)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, MainClass)
        assert isinstance(self.failedUpdateOperatingSystemSourceName, Exception)

        assert self.failedUpdateOperatingSystemSourceName.id == 1
        assert self.failedUpdateOperatingSystemSourceName.metadataField == "description"
        assert self.failedUpdateOperatingSystemSourceName.modifiedKeys == ["description"]
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemRelease == "11"
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUpdateOperatingSystemSourceName.targetComponentName == "test component"
        assert self.failedUpdateOperatingSystemSourceName.targetComponentType == "graphicCard"
        assert self.failedUpdateOperatingSystemSourceName.targetSystemId == 7
        assert self.failedUpdateOperatingSystemSourceName.targetId == 42
        assert self.failedUpdateOperatingSystemSourceName.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateOperatingSystemSourceName.targetClassName == "TestTarget"
        assert self.failedUpdateOperatingSystemSourceName.targetClassId == 10
        assert self.failedUpdateOperatingSystemSourceName.targetClassCode == 256
        assert self.failedUpdateOperatingSystemSourceName.eventType == "failedUpdateOperatingSystemSourceName"
        assert self.failedUpdateOperatingSystemSourceName.event == "failed update operating system source name"
        assert self.failedUpdateOperatingSystemSourceName.classType == "FailedUpdateOperatingSystemSourceName"
        assert self.failedUpdateOperatingSystemSourceName.className == "FailedUpdateOperatingSystemSourceName"
        assert self.failedUpdateOperatingSystemSourceName.isConform == True

    def test_creation(self):
        defaultFailedUpdateOperatingSystemSourceName = FailedUpdateOperatingSystemSourceName()
        assert defaultFailedUpdateOperatingSystemSourceName.id == 0
        assert defaultFailedUpdateOperatingSystemSourceName.readOnly == True
        assert defaultFailedUpdateOperatingSystemSourceName.metadataField == "sourceName"
        assert defaultFailedUpdateOperatingSystemSourceName.modifiedKeys == ["sourceName"]
        assert defaultFailedUpdateOperatingSystemSourceName.targetOperatingSystemRelease == ""
        assert defaultFailedUpdateOperatingSystemSourceName.targetOperatingSystemVersion == ""
        assert defaultFailedUpdateOperatingSystemSourceName.targetComponentName == ""
        assert defaultFailedUpdateOperatingSystemSourceName.targetComponentType == ""
        assert defaultFailedUpdateOperatingSystemSourceName.targetSystemId == 0
        assert defaultFailedUpdateOperatingSystemSourceName.targetId == 0
        assert defaultFailedUpdateOperatingSystemSourceName.targetClassUuid == ""
        assert defaultFailedUpdateOperatingSystemSourceName.targetClassName == ""
        assert defaultFailedUpdateOperatingSystemSourceName.targetClassId == 0
        assert defaultFailedUpdateOperatingSystemSourceName.targetClassCode == 0
        assert defaultFailedUpdateOperatingSystemSourceName.eventType == "operatingSystemMetadataError"
        assert defaultFailedUpdateOperatingSystemSourceName.event == "failed update operating system source name"
        assert defaultFailedUpdateOperatingSystemSourceName.eventCode == 500
        assert defaultFailedUpdateOperatingSystemSourceName.eventLevel == 2
        assert defaultFailedUpdateOperatingSystemSourceName.classType == "FailedUpdateOperatingSystemSourceName"
        assert defaultFailedUpdateOperatingSystemSourceName.className == "FailedUpdateOperatingSystemSourceName"
        assert defaultFailedUpdateOperatingSystemSourceName.isConform == True

        with self.assertRaises(FailedUpdateOperatingSystemSourceName):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(OperatingSystemMetadataError):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(Error):
            raise defaultFailedUpdateOperatingSystemSourceName
        with self.assertRaises(Event):
            raise defaultFailedUpdateOperatingSystemSourceName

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
                FailedUpdateOperatingSystemSourceName(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateOperatingSystemSourceName.to_dict()
        createdFailedUpdateOperatingSystemSourceName = FailedUpdateOperatingSystemSourceName.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateOperatingSystemSourceName, FailedUpdateOperatingSystemSourceName)
        assert createdFailedUpdateOperatingSystemSourceName == self.failedUpdateOperatingSystemSourceName
        assert createdFailedUpdateOperatingSystemSourceName.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemSourceName.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateOperatingSystemSourceName = FailedUpdateOperatingSystemSourceName.__init_from_json__(self.failedUpdateOperatingSystemSourceName.to_json())
        assert isinstance(createdFailedUpdateOperatingSystemSourceName, FailedUpdateOperatingSystemSourceName)
        assert createdFailedUpdateOperatingSystemSourceName == self.failedUpdateOperatingSystemSourceName

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemSourceName.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateOperatingSystemSourceName = FailedUpdateOperatingSystemSourceName.__init_from_bytes__(self.failedUpdateOperatingSystemSourceName.to_bytes())
        assert isinstance(createdFailedUpdateOperatingSystemSourceName, FailedUpdateOperatingSystemSourceName)
        assert createdFailedUpdateOperatingSystemSourceName == self.failedUpdateOperatingSystemSourceName

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemSourceName.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateOperatingSystemSourceName, attributeName, newValue)
            assert getattr(self.failedUpdateOperatingSystemSourceName, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateOperatingSystemSourceName, attributeName, badValue)
            assert getattr(self.failedUpdateOperatingSystemSourceName, attributeName) == newValue

            self.failedUpdateOperatingSystemSourceName.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateOperatingSystemSourceName, attributeName, newValue)
            self.failedUpdateOperatingSystemSourceName.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateOperatingSystemSourceName.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateOperatingSystemSourceName, attributeName)
            setattr(self.failedUpdateOperatingSystemSourceName, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateOperatingSystemSourceName, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateOperatingSystemSourceName.check_attributes_conformity() == False
            assert self.failedUpdateOperatingSystemSourceName.isConform == False
            assert str(self.failedUpdateOperatingSystemSourceName) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateOperatingSystemSourceName, f"_{attributeName}", value)
            assert getattr(self.failedUpdateOperatingSystemSourceName, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateOperatingSystemSourceName.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemSourceName.targetId == 55
        assert self.failedUpdateOperatingSystemSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemSourceName.targetClassName == source.className
        assert self.failedUpdateOperatingSystemSourceName.targetClassId == 12
        assert self.failedUpdateOperatingSystemSourceName.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemSourceName.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemSourceName.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemSourceName.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemSourceName.set_target_from_instance(badSource) == False
        assert self.failedUpdateOperatingSystemSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemSourceName.set_target_from_instance(source) == False

        self.failedUpdateOperatingSystemSourceName.lock()
        assert self.failedUpdateOperatingSystemSourceName.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemSourceName.set_target_from_component(source) == True
        assert self.failedUpdateOperatingSystemSourceName.targetId == 55
        assert self.failedUpdateOperatingSystemSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemSourceName.targetClassName == source.className
        assert self.failedUpdateOperatingSystemSourceName.targetClassId == 12
        assert self.failedUpdateOperatingSystemSourceName.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemSourceName.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemSourceName.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemSourceName.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemSourceName.set_target_from_component(badSource) == False
        assert self.failedUpdateOperatingSystemSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemSourceName.set_target_from_component(source) == False

        self.failedUpdateOperatingSystemSourceName.lock()
        assert self.failedUpdateOperatingSystemSourceName.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateOperatingSystemSourceName.update({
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
        assert self.failedUpdateOperatingSystemSourceName.metadataField == "tags"
        assert self.failedUpdateOperatingSystemSourceName.modifiedKeys == ["tags"]
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemRelease == "12"
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUpdateOperatingSystemSourceName.targetComponentName == "new component"
        assert self.failedUpdateOperatingSystemSourceName.targetComponentType == "soundCard"
        assert self.failedUpdateOperatingSystemSourceName.targetSystemId == 8
        assert self.failedUpdateOperatingSystemSourceName.targetId == 43
        assert self.failedUpdateOperatingSystemSourceName.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateOperatingSystemSourceName.targetClassName == "NewTarget"
        assert self.failedUpdateOperatingSystemSourceName.targetClassId == 11
        assert self.failedUpdateOperatingSystemSourceName.targetClassCode == 257
        assert self.failedUpdateOperatingSystemSourceName.description == "updated"

        assert self.failedUpdateOperatingSystemSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateOperatingSystemSourceName.update("not_a_dict") == False
        assert self.failedUpdateOperatingSystemSourceName.update({"readOnly": True}) == True
        assert self.failedUpdateOperatingSystemSourceName.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateOperatingSystemSourceName.to_dict()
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
        assert data["checksum"] == self.failedUpdateOperatingSystemSourceName.checksum
        assert "checksum" not in self.failedUpdateOperatingSystemSourceName.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateOperatingSystemSourceName(readOnly=False)
        assert target.from_dict(self.failedUpdateOperatingSystemSourceName.to_dict()) == True
        assert target == self.failedUpdateOperatingSystemSourceName

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateOperatingSystemSourceName.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateOperatingSystemSourceName.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateOperatingSystemSourceName)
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
        assert self.failedUpdateOperatingSystemSourceName.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateOperatingSystemSourceName.uuid == "restored-uuid"
        assert self.failedUpdateOperatingSystemSourceName.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateOperatingSystemSourceName.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateOperatingSystemSourceName.checksum
        assert self.failedUpdateOperatingSystemSourceName.restore_identity({}) == False
        assert self.failedUpdateOperatingSystemSourceName.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateOperatingSystemSourceName.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateOperatingSystemSourceName.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateOperatingSystemSourceName.clone()
            assert clone.uuid != self.failedUpdateOperatingSystemSourceName.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateOperatingSystemSourceName.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateOperatingSystemSourceName = self.build_failedUpdateOperatingSystemSourceName(readOnly=True)
        assert lockedFailedUpdateOperatingSystemSourceName.unlock() == True
        assert lockedFailedUpdateOperatingSystemSourceName.instanceVersion == 2
        assert lockedFailedUpdateOperatingSystemSourceName.unlock() == False
        assert lockedFailedUpdateOperatingSystemSourceName.instanceVersion == 2
