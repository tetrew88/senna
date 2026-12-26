"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemExtraData import *

class Test_failedUpdateOperatingSystemExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemExtraData

            attribute:
                failedUpdateOperatingSystemExtraData: class to test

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

    def build_failedUpdateOperatingSystemExtraData(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemExtraData(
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
            eventType="failedUpdateOperatingSystemExtraData",
            event="failed update operating system extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemExtraData",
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
            self.failedUpdateOperatingSystemExtraData = self.build_failedUpdateOperatingSystemExtraData()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateOperatingSystemExtraData, FailedUpdateOperatingSystemExtraData)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, OperatingSystemMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, OperatingSystemError)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, OperatingSystemEvent)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, FailedUpdateSystemComponentExtraData)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, SystemComponentError)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, SystemComponentEvent)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, ClassError)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, ClassEvent)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, Error)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, Event)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, MainClass)
        assert isinstance(self.failedUpdateOperatingSystemExtraData, Exception)

        assert self.failedUpdateOperatingSystemExtraData.id == 1
        assert self.failedUpdateOperatingSystemExtraData.metadataField == "description"
        assert self.failedUpdateOperatingSystemExtraData.modifiedKeys == ["description"]
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemRelease == "11"
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUpdateOperatingSystemExtraData.targetComponentName == "test component"
        assert self.failedUpdateOperatingSystemExtraData.targetComponentType == "graphicCard"
        assert self.failedUpdateOperatingSystemExtraData.targetSystemId == 7
        assert self.failedUpdateOperatingSystemExtraData.targetId == 42
        assert self.failedUpdateOperatingSystemExtraData.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateOperatingSystemExtraData.targetClassName == "TestTarget"
        assert self.failedUpdateOperatingSystemExtraData.targetClassId == 10
        assert self.failedUpdateOperatingSystemExtraData.targetClassCode == 256
        assert self.failedUpdateOperatingSystemExtraData.eventType == "failedUpdateOperatingSystemExtraData"
        assert self.failedUpdateOperatingSystemExtraData.event == "failed update operating system extra data"
        assert self.failedUpdateOperatingSystemExtraData.classType == "FailedUpdateOperatingSystemExtraData"
        assert self.failedUpdateOperatingSystemExtraData.className == "FailedUpdateOperatingSystemExtraData"
        assert self.failedUpdateOperatingSystemExtraData.isConform == True

    def test_creation(self):
        defaultFailedUpdateOperatingSystemExtraData = FailedUpdateOperatingSystemExtraData()
        assert defaultFailedUpdateOperatingSystemExtraData.id == 0
        assert defaultFailedUpdateOperatingSystemExtraData.readOnly == True
        assert defaultFailedUpdateOperatingSystemExtraData.metadataField == "extraData"
        assert defaultFailedUpdateOperatingSystemExtraData.modifiedKeys == []
        assert defaultFailedUpdateOperatingSystemExtraData.targetOperatingSystemRelease == ""
        assert defaultFailedUpdateOperatingSystemExtraData.targetOperatingSystemVersion == ""
        assert defaultFailedUpdateOperatingSystemExtraData.targetComponentName == ""
        assert defaultFailedUpdateOperatingSystemExtraData.targetComponentType == ""
        assert defaultFailedUpdateOperatingSystemExtraData.targetSystemId == 0
        assert defaultFailedUpdateOperatingSystemExtraData.targetId == 0
        assert defaultFailedUpdateOperatingSystemExtraData.targetClassUuid == ""
        assert defaultFailedUpdateOperatingSystemExtraData.targetClassName == ""
        assert defaultFailedUpdateOperatingSystemExtraData.targetClassId == 0
        assert defaultFailedUpdateOperatingSystemExtraData.targetClassCode == 0
        assert defaultFailedUpdateOperatingSystemExtraData.eventType == "operatingSystemMetadataError"
        assert defaultFailedUpdateOperatingSystemExtraData.event == "failed update operating system extra data"
        assert defaultFailedUpdateOperatingSystemExtraData.eventCode == 500
        assert defaultFailedUpdateOperatingSystemExtraData.eventLevel == 2
        assert defaultFailedUpdateOperatingSystemExtraData.classType == "FailedUpdateOperatingSystemExtraData"
        assert defaultFailedUpdateOperatingSystemExtraData.className == "FailedUpdateOperatingSystemExtraData"
        assert defaultFailedUpdateOperatingSystemExtraData.isConform == True

        with self.assertRaises(FailedUpdateOperatingSystemExtraData):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(OperatingSystemMetadataError):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(Error):
            raise defaultFailedUpdateOperatingSystemExtraData
        with self.assertRaises(Event):
            raise defaultFailedUpdateOperatingSystemExtraData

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
                FailedUpdateOperatingSystemExtraData(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateOperatingSystemExtraData.to_dict()
        createdFailedUpdateOperatingSystemExtraData = FailedUpdateOperatingSystemExtraData.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateOperatingSystemExtraData, FailedUpdateOperatingSystemExtraData)
        assert createdFailedUpdateOperatingSystemExtraData == self.failedUpdateOperatingSystemExtraData
        assert createdFailedUpdateOperatingSystemExtraData.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemExtraData.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateOperatingSystemExtraData = FailedUpdateOperatingSystemExtraData.__init_from_json__(self.failedUpdateOperatingSystemExtraData.to_json())
        assert isinstance(createdFailedUpdateOperatingSystemExtraData, FailedUpdateOperatingSystemExtraData)
        assert createdFailedUpdateOperatingSystemExtraData == self.failedUpdateOperatingSystemExtraData

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemExtraData.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateOperatingSystemExtraData = FailedUpdateOperatingSystemExtraData.__init_from_bytes__(self.failedUpdateOperatingSystemExtraData.to_bytes())
        assert isinstance(createdFailedUpdateOperatingSystemExtraData, FailedUpdateOperatingSystemExtraData)
        assert createdFailedUpdateOperatingSystemExtraData == self.failedUpdateOperatingSystemExtraData

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystemExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystemExtraData.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateOperatingSystemExtraData, attributeName, newValue)
            assert getattr(self.failedUpdateOperatingSystemExtraData, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateOperatingSystemExtraData, attributeName, badValue)
            assert getattr(self.failedUpdateOperatingSystemExtraData, attributeName) == newValue

            self.failedUpdateOperatingSystemExtraData.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateOperatingSystemExtraData, attributeName, newValue)
            self.failedUpdateOperatingSystemExtraData.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateOperatingSystemExtraData.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateOperatingSystemExtraData, attributeName)
            setattr(self.failedUpdateOperatingSystemExtraData, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateOperatingSystemExtraData, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateOperatingSystemExtraData.check_attributes_conformity() == False
            assert self.failedUpdateOperatingSystemExtraData.isConform == False
            assert str(self.failedUpdateOperatingSystemExtraData) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateOperatingSystemExtraData, f"_{attributeName}", value)
            assert getattr(self.failedUpdateOperatingSystemExtraData, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateOperatingSystemExtraData.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemExtraData.targetId == 55
        assert self.failedUpdateOperatingSystemExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemExtraData.targetClassName == source.className
        assert self.failedUpdateOperatingSystemExtraData.targetClassId == 12
        assert self.failedUpdateOperatingSystemExtraData.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemExtraData.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemExtraData.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemExtraData.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemExtraData.set_target_from_instance(badSource) == False
        assert self.failedUpdateOperatingSystemExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemExtraData.set_target_from_instance(source) == False

        self.failedUpdateOperatingSystemExtraData.lock()
        assert self.failedUpdateOperatingSystemExtraData.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemExtraData.set_target_from_component(source) == True
        assert self.failedUpdateOperatingSystemExtraData.targetId == 55
        assert self.failedUpdateOperatingSystemExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemExtraData.targetClassName == source.className
        assert self.failedUpdateOperatingSystemExtraData.targetClassId == 12
        assert self.failedUpdateOperatingSystemExtraData.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystemExtraData.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemExtraData.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemExtraData.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystemExtraData.set_target_from_component(badSource) == False
        assert self.failedUpdateOperatingSystemExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystemExtraData.set_target_from_component(source) == False

        self.failedUpdateOperatingSystemExtraData.lock()
        assert self.failedUpdateOperatingSystemExtraData.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateOperatingSystemExtraData.update({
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
        assert self.failedUpdateOperatingSystemExtraData.metadataField == "tags"
        assert self.failedUpdateOperatingSystemExtraData.modifiedKeys == ["tags"]
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemRelease == "12"
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUpdateOperatingSystemExtraData.targetComponentName == "new component"
        assert self.failedUpdateOperatingSystemExtraData.targetComponentType == "soundCard"
        assert self.failedUpdateOperatingSystemExtraData.targetSystemId == 8
        assert self.failedUpdateOperatingSystemExtraData.targetId == 43
        assert self.failedUpdateOperatingSystemExtraData.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateOperatingSystemExtraData.targetClassName == "NewTarget"
        assert self.failedUpdateOperatingSystemExtraData.targetClassId == 11
        assert self.failedUpdateOperatingSystemExtraData.targetClassCode == 257
        assert self.failedUpdateOperatingSystemExtraData.description == "updated"

        assert self.failedUpdateOperatingSystemExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateOperatingSystemExtraData.update("not_a_dict") == False
        assert self.failedUpdateOperatingSystemExtraData.update({"readOnly": True}) == True
        assert self.failedUpdateOperatingSystemExtraData.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateOperatingSystemExtraData.to_dict()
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
        assert data["checksum"] == self.failedUpdateOperatingSystemExtraData.checksum
        assert "checksum" not in self.failedUpdateOperatingSystemExtraData.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateOperatingSystemExtraData(readOnly=False)
        assert target.from_dict(self.failedUpdateOperatingSystemExtraData.to_dict()) == True
        assert target == self.failedUpdateOperatingSystemExtraData

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateOperatingSystemExtraData.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateOperatingSystemExtraData.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateOperatingSystemExtraData)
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
        assert self.failedUpdateOperatingSystemExtraData.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateOperatingSystemExtraData.uuid == "restored-uuid"
        assert self.failedUpdateOperatingSystemExtraData.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateOperatingSystemExtraData.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateOperatingSystemExtraData.checksum
        assert self.failedUpdateOperatingSystemExtraData.restore_identity({}) == False
        assert self.failedUpdateOperatingSystemExtraData.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateOperatingSystemExtraData.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateOperatingSystemExtraData.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateOperatingSystemExtraData.clone()
            assert clone.uuid != self.failedUpdateOperatingSystemExtraData.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateOperatingSystemExtraData.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateOperatingSystemExtraData = self.build_failedUpdateOperatingSystemExtraData(readOnly=True)
        assert lockedFailedUpdateOperatingSystemExtraData.unlock() == True
        assert lockedFailedUpdateOperatingSystemExtraData.instanceVersion == 2
        assert lockedFailedUpdateOperatingSystemExtraData.unlock() == False
        assert lockedFailedUpdateOperatingSystemExtraData.instanceVersion == 2
