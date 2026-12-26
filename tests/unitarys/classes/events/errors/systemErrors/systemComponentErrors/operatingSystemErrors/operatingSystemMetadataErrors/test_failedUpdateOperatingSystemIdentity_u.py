"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemIdentity import *

class Test_failedUpdateOperatingSystemIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemIdentity

            attribute:
                failedUpdateOperatingSystemIdentity: class to test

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

    def build_failedUpdateOperatingSystemIdentity(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemIdentity(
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
            eventType="failedUpdateOperatingSystemIdentity",
            event="failed update operating system identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemIdentity",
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
            self.failedUpdateOperatingSystemIdentity = self.build_failedUpdateOperatingSystemIdentity()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateOperatingSystemIdentity, FailedUpdateOperatingSystemIdentity)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, OperatingSystemMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, OperatingSystemError)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, OperatingSystemEvent)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, FailedUpdateSystemComponentIdentity)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, SystemComponentError)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, SystemComponentEvent)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, ClassError)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, ClassEvent)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, Error)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, Event)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, MainClass)
        assert isinstance(self.failedUpdateOperatingSystemIdentity, Exception)

        assert self.failedUpdateOperatingSystemIdentity.id == 1
        assert self.failedUpdateOperatingSystemIdentity.metadataField == "description"
        assert self.failedUpdateOperatingSystemIdentity.modifiedKeys == ["description"]
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemRelease == "11"
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUpdateOperatingSystemIdentity.targetComponentName == "test component"
        assert self.failedUpdateOperatingSystemIdentity.targetComponentType == "graphicCard"
        assert self.failedUpdateOperatingSystemIdentity.targetSystemId == 7
        assert self.failedUpdateOperatingSystemIdentity.targetId == 42
        assert self.failedUpdateOperatingSystemIdentity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateOperatingSystemIdentity.targetClassName == "TestTarget"
        assert self.failedUpdateOperatingSystemIdentity.targetClassId == 10
        assert self.failedUpdateOperatingSystemIdentity.targetClassCode == 256
        assert self.failedUpdateOperatingSystemIdentity.eventType == "failedUpdateOperatingSystemIdentity"
        assert self.failedUpdateOperatingSystemIdentity.event == "failed update operating system identity"
        assert self.failedUpdateOperatingSystemIdentity.classType == "FailedUpdateOperatingSystemIdentity"
        assert self.failedUpdateOperatingSystemIdentity.className == "FailedUpdateOperatingSystemIdentity"
        assert self.failedUpdateOperatingSystemIdentity.isConform == True

    def test_creation(self):
        defaultFailedUpdateOperatingSystemIdentity = FailedUpdateOperatingSystemIdentity()
        assert defaultFailedUpdateOperatingSystemIdentity.id == 0
        assert defaultFailedUpdateOperatingSystemIdentity.readOnly == True
        assert defaultFailedUpdateOperatingSystemIdentity.metadataField == "identity"
        assert defaultFailedUpdateOperatingSystemIdentity.modifiedKeys == []
        assert defaultFailedUpdateOperatingSystemIdentity.targetOperatingSystemRelease == ""
        assert defaultFailedUpdateOperatingSystemIdentity.targetOperatingSystemVersion == ""
        assert defaultFailedUpdateOperatingSystemIdentity.targetComponentName == ""
        assert defaultFailedUpdateOperatingSystemIdentity.targetComponentType == ""
        assert defaultFailedUpdateOperatingSystemIdentity.targetSystemId == 0
        assert defaultFailedUpdateOperatingSystemIdentity.targetId == 0
        assert defaultFailedUpdateOperatingSystemIdentity.targetClassUuid == ""
        assert defaultFailedUpdateOperatingSystemIdentity.targetClassName == ""
        assert defaultFailedUpdateOperatingSystemIdentity.targetClassId == 0
        assert defaultFailedUpdateOperatingSystemIdentity.targetClassCode == 0
        assert defaultFailedUpdateOperatingSystemIdentity.eventType == "operatingSystemMetadataError"
        assert defaultFailedUpdateOperatingSystemIdentity.event == "failed update operating system identity"
        assert defaultFailedUpdateOperatingSystemIdentity.eventCode == 500
        assert defaultFailedUpdateOperatingSystemIdentity.eventLevel == 2
        assert defaultFailedUpdateOperatingSystemIdentity.classType == "FailedUpdateOperatingSystemIdentity"
        assert defaultFailedUpdateOperatingSystemIdentity.className == "FailedUpdateOperatingSystemIdentity"
        assert defaultFailedUpdateOperatingSystemIdentity.isConform == True

        with self.assertRaises(FailedUpdateOperatingSystemIdentity):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(OperatingSystemMetadataError):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(Error):
            raise defaultFailedUpdateOperatingSystemIdentity
        with self.assertRaises(Event):
            raise defaultFailedUpdateOperatingSystemIdentity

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
                FailedUpdateOperatingSystemIdentity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateOperatingSystemIdentity.to_dict()
        createdFailedUpdateOperatingSystemIdentity = FailedUpdateOperatingSystemIdentity.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateOperatingSystemIdentity, FailedUpdateOperatingSystemIdentity)
        assert createdFailedUpdateOperatingSystemIdentity == self.failedUpdateOperatingSystemIdentity
        assert createdFailedUpdateOperatingSystemIdentity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemIdentity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateOperatingSystemIdentity = FailedUpdateOperatingSystemIdentity.__init_from_json__(self.failedUpdateOperatingSystemIdentity.to_json())
        assert isinstance(createdFailedUpdateOperatingSystemIdentity, FailedUpdateOperatingSystemIdentity)
        assert createdFailedUpdateOperatingSystemIdentity == self.failedUpdateOperatingSystemIdentity

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemIdentity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateOperatingSystemIdentity = FailedUpdateOperatingSystemIdentity.__init_from_bytes__(self.failedUpdateOperatingSystemIdentity.to_bytes())
        assert isinstance(createdFailedUpdateOperatingSystemIdentity, FailedUpdateOperatingSystemIdentity)
        assert createdFailedUpdateOperatingSystemIdentity == self.failedUpdateOperatingSystemIdentity

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemIdentity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateOperatingSystemIdentity, attributeName, newValue)
            assert getattr(self.failedUpdateOperatingSystemIdentity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateOperatingSystemIdentity, attributeName, badValue)
            assert getattr(self.failedUpdateOperatingSystemIdentity, attributeName) == newValue

            self.failedUpdateOperatingSystemIdentity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateOperatingSystemIdentity, attributeName, newValue)
            self.failedUpdateOperatingSystemIdentity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateOperatingSystemIdentity.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateOperatingSystemIdentity, attributeName)
            setattr(self.failedUpdateOperatingSystemIdentity, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateOperatingSystemIdentity, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateOperatingSystemIdentity.check_attributes_conformity() == False
            assert self.failedUpdateOperatingSystemIdentity.isConform == False
            assert str(self.failedUpdateOperatingSystemIdentity) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateOperatingSystemIdentity, f"_{attributeName}", value)
            assert getattr(self.failedUpdateOperatingSystemIdentity, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateOperatingSystemIdentity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemIdentity.targetId == 55
        assert self.failedUpdateOperatingSystemIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemIdentity.targetClassName == source.className
        assert self.failedUpdateOperatingSystemIdentity.targetClassId == 12
        assert self.failedUpdateOperatingSystemIdentity.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemIdentity.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemIdentity.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemIdentity.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemIdentity.set_target_from_instance(badSource) == False
        assert self.failedUpdateOperatingSystemIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemIdentity.set_target_from_instance(source) == False

        self.failedUpdateOperatingSystemIdentity.lock()
        assert self.failedUpdateOperatingSystemIdentity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemIdentity.set_target_from_component(source) == True
        assert self.failedUpdateOperatingSystemIdentity.targetId == 55
        assert self.failedUpdateOperatingSystemIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemIdentity.targetClassName == source.className
        assert self.failedUpdateOperatingSystemIdentity.targetClassId == 12
        assert self.failedUpdateOperatingSystemIdentity.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemIdentity.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemIdentity.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemIdentity.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemIdentity.set_target_from_component(badSource) == False
        assert self.failedUpdateOperatingSystemIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemIdentity.set_target_from_component(source) == False

        self.failedUpdateOperatingSystemIdentity.lock()
        assert self.failedUpdateOperatingSystemIdentity.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateOperatingSystemIdentity.update({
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
        assert self.failedUpdateOperatingSystemIdentity.metadataField == "tags"
        assert self.failedUpdateOperatingSystemIdentity.modifiedKeys == ["tags"]
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemRelease == "12"
        assert self.failedUpdateOperatingSystemIdentity.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUpdateOperatingSystemIdentity.targetComponentName == "new component"
        assert self.failedUpdateOperatingSystemIdentity.targetComponentType == "soundCard"
        assert self.failedUpdateOperatingSystemIdentity.targetSystemId == 8
        assert self.failedUpdateOperatingSystemIdentity.targetId == 43
        assert self.failedUpdateOperatingSystemIdentity.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateOperatingSystemIdentity.targetClassName == "NewTarget"
        assert self.failedUpdateOperatingSystemIdentity.targetClassId == 11
        assert self.failedUpdateOperatingSystemIdentity.targetClassCode == 257
        assert self.failedUpdateOperatingSystemIdentity.description == "updated"

        assert self.failedUpdateOperatingSystemIdentity.update({"unknownKey": 1}) == False
        assert self.failedUpdateOperatingSystemIdentity.update("not_a_dict") == False
        assert self.failedUpdateOperatingSystemIdentity.update({"readOnly": True}) == True
        assert self.failedUpdateOperatingSystemIdentity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateOperatingSystemIdentity.to_dict()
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
        assert data["checksum"] == self.failedUpdateOperatingSystemIdentity.checksum
        assert "checksum" not in self.failedUpdateOperatingSystemIdentity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateOperatingSystemIdentity(readOnly=False)
        assert target.from_dict(self.failedUpdateOperatingSystemIdentity.to_dict()) == True
        assert target == self.failedUpdateOperatingSystemIdentity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateOperatingSystemIdentity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateOperatingSystemIdentity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateOperatingSystemIdentity)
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
        assert self.failedUpdateOperatingSystemIdentity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateOperatingSystemIdentity.uuid == "restored-uuid"
        assert self.failedUpdateOperatingSystemIdentity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateOperatingSystemIdentity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateOperatingSystemIdentity.checksum
        assert self.failedUpdateOperatingSystemIdentity.restore_identity({}) == False
        assert self.failedUpdateOperatingSystemIdentity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateOperatingSystemIdentity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateOperatingSystemIdentity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateOperatingSystemIdentity.clone()
            assert clone.uuid != self.failedUpdateOperatingSystemIdentity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateOperatingSystemIdentity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateOperatingSystemIdentity = self.build_failedUpdateOperatingSystemIdentity(readOnly=True)
        assert lockedFailedUpdateOperatingSystemIdentity.unlock() == True
        assert lockedFailedUpdateOperatingSystemIdentity.instanceVersion == 2
        assert lockedFailedUpdateOperatingSystemIdentity.unlock() == False
        assert lockedFailedUpdateOperatingSystemIdentity.instanceVersion == 2
