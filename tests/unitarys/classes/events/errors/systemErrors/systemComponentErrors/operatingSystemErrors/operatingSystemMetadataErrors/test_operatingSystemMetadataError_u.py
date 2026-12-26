"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.operatingSystemMetadataError import *

class Test_operatingSystemMetadataError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemMetadataError

            attribute:
                operatingSystemMetadataError: class to test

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

    def build_operatingSystemMetadataError(self, readOnly: bool = False):
        return OperatingSystemMetadataError(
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
            eventType="operatingSystemMetadataError",
            event="operating system metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemMetadataError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemMetadataError",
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
            self.operatingSystemMetadataError = self.build_operatingSystemMetadataError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemMetadataError, OperatingSystemMetadataError)
        assert isinstance(self.operatingSystemMetadataError, OperatingSystemError)
        assert isinstance(self.operatingSystemMetadataError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemMetadataError, SystemComponentMetadataError)
        assert isinstance(self.operatingSystemMetadataError, SystemComponentError)
        assert isinstance(self.operatingSystemMetadataError, SystemComponentEvent)
        assert isinstance(self.operatingSystemMetadataError, ClassMetadataError)
        assert isinstance(self.operatingSystemMetadataError, ClassMetadataEvent)
        assert isinstance(self.operatingSystemMetadataError, ClassError)
        assert isinstance(self.operatingSystemMetadataError, ClassEvent)
        assert isinstance(self.operatingSystemMetadataError, Error)
        assert isinstance(self.operatingSystemMetadataError, Event)
        assert isinstance(self.operatingSystemMetadataError, MainClass)
        assert isinstance(self.operatingSystemMetadataError, Exception)

        assert self.operatingSystemMetadataError.id == 1
        assert self.operatingSystemMetadataError.metadataField == "description"
        assert self.operatingSystemMetadataError.modifiedKeys == ["description"]
        assert self.operatingSystemMetadataError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemMetadataError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemMetadataError.targetComponentName == "test component"
        assert self.operatingSystemMetadataError.targetComponentType == "graphicCard"
        assert self.operatingSystemMetadataError.targetSystemId == 7
        assert self.operatingSystemMetadataError.targetId == 42
        assert self.operatingSystemMetadataError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemMetadataError.targetClassName == "TestTarget"
        assert self.operatingSystemMetadataError.targetClassId == 10
        assert self.operatingSystemMetadataError.targetClassCode == 256
        assert self.operatingSystemMetadataError.eventType == "operatingSystemMetadataError"
        assert self.operatingSystemMetadataError.event == "operating system metadata error"
        assert self.operatingSystemMetadataError.classType == "OperatingSystemMetadataError"
        assert self.operatingSystemMetadataError.className == "OperatingSystemMetadataError"
        assert self.operatingSystemMetadataError.isConform == True

    def test_creation(self):
        defaultOperatingSystemMetadataError = OperatingSystemMetadataError()
        assert defaultOperatingSystemMetadataError.id == 0
        assert defaultOperatingSystemMetadataError.readOnly == True
        assert defaultOperatingSystemMetadataError.metadataField == ""
        assert defaultOperatingSystemMetadataError.modifiedKeys == []
        assert defaultOperatingSystemMetadataError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemMetadataError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemMetadataError.targetComponentName == ""
        assert defaultOperatingSystemMetadataError.targetComponentType == ""
        assert defaultOperatingSystemMetadataError.targetSystemId == 0
        assert defaultOperatingSystemMetadataError.targetId == 0
        assert defaultOperatingSystemMetadataError.targetClassUuid == ""
        assert defaultOperatingSystemMetadataError.targetClassName == ""
        assert defaultOperatingSystemMetadataError.targetClassId == 0
        assert defaultOperatingSystemMetadataError.targetClassCode == 0
        assert defaultOperatingSystemMetadataError.eventType == "operatingSystemMetadataError"
        assert defaultOperatingSystemMetadataError.event == "operating system metadata error"
        assert defaultOperatingSystemMetadataError.eventCode == 500
        assert defaultOperatingSystemMetadataError.eventLevel == 2
        assert defaultOperatingSystemMetadataError.classType == "OperatingSystemMetadataError"
        assert defaultOperatingSystemMetadataError.className == "OperatingSystemMetadataError"
        assert defaultOperatingSystemMetadataError.isConform == True

        with self.assertRaises(OperatingSystemMetadataError):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(ClassMetadataError):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(ClassMetadataEvent):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(Error):
            raise defaultOperatingSystemMetadataError
        with self.assertRaises(Event):
            raise defaultOperatingSystemMetadataError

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
                OperatingSystemMetadataError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemMetadataError.to_dict()
        createdOperatingSystemMetadataError = OperatingSystemMetadataError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemMetadataError, OperatingSystemMetadataError)
        assert createdOperatingSystemMetadataError == self.operatingSystemMetadataError
        assert createdOperatingSystemMetadataError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemMetadataError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemMetadataError = OperatingSystemMetadataError.__init_from_json__(self.operatingSystemMetadataError.to_json())
        assert isinstance(createdOperatingSystemMetadataError, OperatingSystemMetadataError)
        assert createdOperatingSystemMetadataError == self.operatingSystemMetadataError

        with self.assertRaises(TypeError):
            OperatingSystemMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemMetadataError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemMetadataError = OperatingSystemMetadataError.__init_from_bytes__(self.operatingSystemMetadataError.to_bytes())
        assert isinstance(createdOperatingSystemMetadataError, OperatingSystemMetadataError)
        assert createdOperatingSystemMetadataError == self.operatingSystemMetadataError

        with self.assertRaises(TypeError):
            OperatingSystemMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemMetadataError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemMetadataError, attributeName, newValue)
            assert getattr(self.operatingSystemMetadataError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemMetadataError, attributeName, badValue)
            assert getattr(self.operatingSystemMetadataError, attributeName) == newValue

            self.operatingSystemMetadataError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemMetadataError, attributeName, newValue)
            self.operatingSystemMetadataError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemMetadataError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemMetadataError, attributeName)
            setattr(self.operatingSystemMetadataError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemMetadataError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemMetadataError.check_attributes_conformity() == False
            assert self.operatingSystemMetadataError.isConform == False
            assert str(self.operatingSystemMetadataError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemMetadataError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemMetadataError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemMetadataError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemMetadataError.set_target_from_instance(source) == True
        assert self.operatingSystemMetadataError.targetId == 55
        assert self.operatingSystemMetadataError.targetClassUuid == source.uuid
        assert self.operatingSystemMetadataError.targetClassName == source.className
        assert self.operatingSystemMetadataError.targetClassId == 12
        assert self.operatingSystemMetadataError.targetClassCode == 0x120
        assert self.operatingSystemMetadataError.targetComponentName == source.componentName
        assert self.operatingSystemMetadataError.targetComponentType == source.componentType
        assert self.operatingSystemMetadataError.targetSystemId == source.systemId
        assert self.operatingSystemMetadataError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemMetadataError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemMetadataError.set_target_from_instance(badSource) == False
        assert self.operatingSystemMetadataError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemMetadataError.set_target_from_instance(source) == False

        self.operatingSystemMetadataError.lock()
        assert self.operatingSystemMetadataError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemMetadataError.set_target_from_component(source) == True
        assert self.operatingSystemMetadataError.targetId == 55
        assert self.operatingSystemMetadataError.targetClassUuid == source.uuid
        assert self.operatingSystemMetadataError.targetClassName == source.className
        assert self.operatingSystemMetadataError.targetClassId == 12
        assert self.operatingSystemMetadataError.targetClassCode == 0x120
        assert self.operatingSystemMetadataError.targetComponentName == source.componentName
        assert self.operatingSystemMetadataError.targetComponentType == source.componentType
        assert self.operatingSystemMetadataError.targetSystemId == source.systemId
        assert self.operatingSystemMetadataError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemMetadataError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemMetadataError.set_target_from_component(badSource) == False
        assert self.operatingSystemMetadataError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemMetadataError.set_target_from_component(source) == False

        self.operatingSystemMetadataError.lock()
        assert self.operatingSystemMetadataError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemMetadataError.update({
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
        assert self.operatingSystemMetadataError.metadataField == "tags"
        assert self.operatingSystemMetadataError.modifiedKeys == ["tags"]
        assert self.operatingSystemMetadataError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemMetadataError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemMetadataError.targetComponentName == "new component"
        assert self.operatingSystemMetadataError.targetComponentType == "soundCard"
        assert self.operatingSystemMetadataError.targetSystemId == 8
        assert self.operatingSystemMetadataError.targetId == 43
        assert self.operatingSystemMetadataError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemMetadataError.targetClassName == "NewTarget"
        assert self.operatingSystemMetadataError.targetClassId == 11
        assert self.operatingSystemMetadataError.targetClassCode == 257
        assert self.operatingSystemMetadataError.description == "updated"

        assert self.operatingSystemMetadataError.update({"unknownKey": 1}) == False
        assert self.operatingSystemMetadataError.update("not_a_dict") == False
        assert self.operatingSystemMetadataError.update({"readOnly": True}) == True
        assert self.operatingSystemMetadataError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemMetadataError.to_dict()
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
        assert data["checksum"] == self.operatingSystemMetadataError.checksum
        assert "checksum" not in self.operatingSystemMetadataError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemMetadataError(readOnly=False)
        assert target.from_dict(self.operatingSystemMetadataError.to_dict()) == True
        assert target == self.operatingSystemMetadataError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemMetadataError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemMetadataError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemMetadataError)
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
        assert self.operatingSystemMetadataError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemMetadataError.uuid == "restored-uuid"
        assert self.operatingSystemMetadataError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemMetadataError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemMetadataError.checksum
        assert self.operatingSystemMetadataError.restore_identity({}) == False
        assert self.operatingSystemMetadataError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemMetadataError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemMetadataError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemMetadataError.clone()
            assert clone.uuid != self.operatingSystemMetadataError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemMetadataError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemMetadataError = self.build_operatingSystemMetadataError(readOnly=True)
        assert lockedOperatingSystemMetadataError.unlock() == True
        assert lockedOperatingSystemMetadataError.instanceVersion == 2
        assert lockedOperatingSystemMetadataError.unlock() == False
        assert lockedOperatingSystemMetadataError.instanceVersion == 2
