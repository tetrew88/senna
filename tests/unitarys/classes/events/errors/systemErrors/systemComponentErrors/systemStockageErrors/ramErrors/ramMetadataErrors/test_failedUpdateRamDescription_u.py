"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamDescription import *

class Test_failedUpdateRamDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateRamDescription

            attribute:
                failedUpdateRamDescription: class to test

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

    def build_failedUpdateRamDescription(self, readOnly: bool = False):
        return FailedUpdateRamDescription(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetFolderPath="data/disk",
            targetFolderName="disk",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetStockageTotalMemory=1000,
            targetStockageAvailableMemory=750,
            targetStockageUsagePercentage=25.0,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateRamDescription",
            event="failed update ram description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamDescription",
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
            self.failedUpdateRamDescription = self.build_failedUpdateRamDescription()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateRamDescription, FailedUpdateRamDescription)
        assert isinstance(self.failedUpdateRamDescription, RamMetadataError)
        assert isinstance(self.failedUpdateRamDescription, RamError)
        assert isinstance(self.failedUpdateRamDescription, RamEvent)
        assert isinstance(self.failedUpdateRamDescription, FailedUpdateSystemStockageDescription)
        assert isinstance(self.failedUpdateRamDescription, SystemStockageMetadataError)
        assert isinstance(self.failedUpdateRamDescription, SystemStockageError)
        assert isinstance(self.failedUpdateRamDescription, SystemStockageEvent)
        assert isinstance(self.failedUpdateRamDescription, FailedUpdateFolderDescription)
        assert isinstance(self.failedUpdateRamDescription, FolderMetadataError)
        assert isinstance(self.failedUpdateRamDescription, FolderError)
        assert isinstance(self.failedUpdateRamDescription, FolderEvent)
        assert isinstance(self.failedUpdateRamDescription, FailedUpdateSystemComponentDescription)
        assert isinstance(self.failedUpdateRamDescription, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateRamDescription, SystemComponentError)
        assert isinstance(self.failedUpdateRamDescription, SystemComponentEvent)
        assert isinstance(self.failedUpdateRamDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateRamDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateRamDescription, ClassError)
        assert isinstance(self.failedUpdateRamDescription, ClassEvent)
        assert isinstance(self.failedUpdateRamDescription, Error)
        assert isinstance(self.failedUpdateRamDescription, Event)
        assert isinstance(self.failedUpdateRamDescription, MainClass)
        assert isinstance(self.failedUpdateRamDescription, Exception)

        assert self.failedUpdateRamDescription.id == 1
        assert self.failedUpdateRamDescription.metadataField == "description"
        assert self.failedUpdateRamDescription.modifiedKeys == ["description"]
        assert self.failedUpdateRamDescription.targetFolderPath == "data/disk"
        assert self.failedUpdateRamDescription.targetFolderName == "disk"
        assert self.failedUpdateRamDescription.targetFolderSize == 100
        assert self.failedUpdateRamDescription.targetFolderFileCount == 12
        assert self.failedUpdateRamDescription.targetStockageTotalMemory == 1000
        assert self.failedUpdateRamDescription.targetStockageAvailableMemory == 750
        assert self.failedUpdateRamDescription.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateRamDescription.targetComponentName == "test component"
        assert self.failedUpdateRamDescription.targetComponentType == "graphicCard"
        assert self.failedUpdateRamDescription.targetSystemId == 7
        assert self.failedUpdateRamDescription.targetId == 42
        assert self.failedUpdateRamDescription.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateRamDescription.targetClassName == "TestTarget"
        assert self.failedUpdateRamDescription.targetClassId == 10
        assert self.failedUpdateRamDescription.targetClassCode == 256
        assert self.failedUpdateRamDescription.eventType == "failedUpdateRamDescription"
        assert self.failedUpdateRamDescription.event == "failed update ram description"
        assert self.failedUpdateRamDescription.classType == "FailedUpdateRamDescription"
        assert self.failedUpdateRamDescription.className == "FailedUpdateRamDescription"
        assert self.failedUpdateRamDescription.isConform == True

    def test_creation(self):
        defaultFailedUpdateRamDescription = FailedUpdateRamDescription()
        assert defaultFailedUpdateRamDescription.id == 0
        assert defaultFailedUpdateRamDescription.readOnly == True
        assert defaultFailedUpdateRamDescription.metadataField == "description"
        assert defaultFailedUpdateRamDescription.modifiedKeys == ["description"]
        assert defaultFailedUpdateRamDescription.targetFolderPath == ""
        assert defaultFailedUpdateRamDescription.targetFolderName == ""
        assert defaultFailedUpdateRamDescription.targetFolderSize == -1
        assert defaultFailedUpdateRamDescription.targetFolderFileCount == -1
        assert defaultFailedUpdateRamDescription.targetStockageTotalMemory == -1
        assert defaultFailedUpdateRamDescription.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateRamDescription.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateRamDescription.targetComponentName == ""
        assert defaultFailedUpdateRamDescription.targetComponentType == ""
        assert defaultFailedUpdateRamDescription.targetSystemId == 0
        assert defaultFailedUpdateRamDescription.targetId == 0
        assert defaultFailedUpdateRamDescription.targetClassUuid == ""
        assert defaultFailedUpdateRamDescription.targetClassName == ""
        assert defaultFailedUpdateRamDescription.targetClassId == 0
        assert defaultFailedUpdateRamDescription.targetClassCode == 0
        assert defaultFailedUpdateRamDescription.eventType == "ramMetadataError"
        assert defaultFailedUpdateRamDescription.event == "failed update ram description"
        assert defaultFailedUpdateRamDescription.eventCode == 500
        assert defaultFailedUpdateRamDescription.eventLevel == 2
        assert defaultFailedUpdateRamDescription.classType == "FailedUpdateRamDescription"
        assert defaultFailedUpdateRamDescription.className == "FailedUpdateRamDescription"
        assert defaultFailedUpdateRamDescription.isConform == True

        with self.assertRaises(FailedUpdateRamDescription):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(RamMetadataError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(RamError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(RamEvent):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(FailedUpdateSystemStockageDescription):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(SystemStockageMetadataError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(FailedUpdateFolderDescription):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(FolderMetadataError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(FailedUpdateSystemComponentDescription):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(Error):
            raise defaultFailedUpdateRamDescription
        with self.assertRaises(Event):
            raise defaultFailedUpdateRamDescription

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetFolderPath", 123),
            ("targetFolderName", 123),
            ("targetFolderSize", "bad_int"),
            ("targetFolderFileCount", "bad_int"),
            ("targetStockageTotalMemory", "bad_int"),
            ("targetStockageAvailableMemory", "bad_int"),
            ("targetStockageUsagePercentage", "bad_float"),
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
                FailedUpdateRamDescription(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateRamDescription.to_dict()
        createdFailedUpdateRamDescription = FailedUpdateRamDescription.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateRamDescription, FailedUpdateRamDescription)
        assert createdFailedUpdateRamDescription == self.failedUpdateRamDescription
        assert createdFailedUpdateRamDescription.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateRamDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamDescription.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateRamDescription = FailedUpdateRamDescription.__init_from_json__(self.failedUpdateRamDescription.to_json())
        assert isinstance(createdFailedUpdateRamDescription, FailedUpdateRamDescription)
        assert createdFailedUpdateRamDescription == self.failedUpdateRamDescription

        with self.assertRaises(TypeError):
            FailedUpdateRamDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamDescription.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateRamDescription = FailedUpdateRamDescription.__init_from_bytes__(self.failedUpdateRamDescription.to_bytes())
        assert isinstance(createdFailedUpdateRamDescription, FailedUpdateRamDescription)
        assert createdFailedUpdateRamDescription == self.failedUpdateRamDescription

        with self.assertRaises(TypeError):
            FailedUpdateRamDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamDescription.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetFolderPath", "data/new", 123),
            ("targetFolderName", "new", 123),
            ("targetFolderSize", 200, "bad_int"),
            ("targetFolderFileCount", 13, "bad_int"),
            ("targetStockageTotalMemory", 2000, "bad_int"),
            ("targetStockageAvailableMemory", 100, "bad_int"),
            ("targetStockageUsagePercentage", 95.5, "bad_float"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedUpdateRamDescription, attributeName, newValue)
            assert getattr(self.failedUpdateRamDescription, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateRamDescription, attributeName, badValue)
            assert getattr(self.failedUpdateRamDescription, attributeName) == newValue

            self.failedUpdateRamDescription.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateRamDescription, attributeName, newValue)
            self.failedUpdateRamDescription.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateRamDescription.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetFolderPath", 123),
            ("targetFolderName", 123),
            ("targetFolderSize", "bad_int"),
            ("targetFolderFileCount", "bad_int"),
            ("targetStockageTotalMemory", "bad_int"),
            ("targetStockageAvailableMemory", "bad_int"),
            ("targetStockageUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedUpdateRamDescription, attributeName)
            setattr(self.failedUpdateRamDescription, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateRamDescription, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateRamDescription.check_attributes_conformity() == False
            assert self.failedUpdateRamDescription.isConform == False
            assert str(self.failedUpdateRamDescription) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateRamDescription, f"_{attributeName}", value)
            assert getattr(self.failedUpdateRamDescription, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateRamDescription.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateRamDescription.set_target_from_instance(source) == True
        assert self.failedUpdateRamDescription.targetId == 55
        assert self.failedUpdateRamDescription.targetClassUuid == source.uuid
        assert self.failedUpdateRamDescription.targetClassName == source.className
        assert self.failedUpdateRamDescription.targetClassId == 12
        assert self.failedUpdateRamDescription.targetClassCode == 0x120
        assert self.failedUpdateRamDescription.targetComponentName == source.componentName
        assert self.failedUpdateRamDescription.targetComponentType == source.componentType
        assert self.failedUpdateRamDescription.targetSystemId == source.systemId
        assert self.failedUpdateRamDescription.targetFolderPath == ""
        assert self.failedUpdateRamDescription.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamDescription.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamDescription.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamDescription.set_target_from_instance(badSource) == False
        assert self.failedUpdateRamDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamDescription.set_target_from_instance(source) == False

        self.failedUpdateRamDescription.lock()
        assert self.failedUpdateRamDescription.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateRamDescription.set_target_from_component(source) == True
        assert self.failedUpdateRamDescription.targetId == 55
        assert self.failedUpdateRamDescription.targetClassUuid == source.uuid
        assert self.failedUpdateRamDescription.targetClassName == source.className
        assert self.failedUpdateRamDescription.targetClassId == 12
        assert self.failedUpdateRamDescription.targetClassCode == 0x120
        assert self.failedUpdateRamDescription.targetComponentName == source.componentName
        assert self.failedUpdateRamDescription.targetComponentType == source.componentType
        assert self.failedUpdateRamDescription.targetSystemId == source.systemId
        assert self.failedUpdateRamDescription.targetFolderPath == ""
        assert self.failedUpdateRamDescription.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamDescription.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamDescription.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamDescription.set_target_from_component(badSource) == False
        assert self.failedUpdateRamDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamDescription.set_target_from_component(source) == False

        self.failedUpdateRamDescription.lock()
        assert self.failedUpdateRamDescription.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateRamDescription.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
            "targetFolderPath": "data/new",
            "targetFolderName": "new",
            "targetFolderSize": 200,
            "targetFolderFileCount": 13,
            "targetStockageTotalMemory": 2000,
            "targetStockageAvailableMemory": 100,
            "targetStockageUsagePercentage": 95.5,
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
        assert self.failedUpdateRamDescription.metadataField == "tags"
        assert self.failedUpdateRamDescription.modifiedKeys == ["tags"]
        assert self.failedUpdateRamDescription.targetFolderPath == "data/new"
        assert self.failedUpdateRamDescription.targetFolderName == "new"
        assert self.failedUpdateRamDescription.targetFolderSize == 200
        assert self.failedUpdateRamDescription.targetFolderFileCount == 13
        assert self.failedUpdateRamDescription.targetStockageTotalMemory == 2000
        assert self.failedUpdateRamDescription.targetStockageAvailableMemory == 100
        assert self.failedUpdateRamDescription.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateRamDescription.targetComponentName == "new component"
        assert self.failedUpdateRamDescription.targetComponentType == "soundCard"
        assert self.failedUpdateRamDescription.targetSystemId == 8
        assert self.failedUpdateRamDescription.targetId == 43
        assert self.failedUpdateRamDescription.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateRamDescription.targetClassName == "NewTarget"
        assert self.failedUpdateRamDescription.targetClassId == 11
        assert self.failedUpdateRamDescription.targetClassCode == 257
        assert self.failedUpdateRamDescription.description == "updated"

        assert self.failedUpdateRamDescription.update({"unknownKey": 1}) == False
        assert self.failedUpdateRamDescription.update("not_a_dict") == False
        assert self.failedUpdateRamDescription.update({"readOnly": True}) == True
        assert self.failedUpdateRamDescription.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateRamDescription.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetFolderPath"] == "data/disk"
        assert data["targetFolderName"] == "disk"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12
        assert data["targetStockageTotalMemory"] == 1000
        assert data["targetStockageAvailableMemory"] == 750
        assert data["targetStockageUsagePercentage"] == 25.0
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateRamDescription.checksum
        assert "checksum" not in self.failedUpdateRamDescription.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateRamDescription(readOnly=False)
        assert target.from_dict(self.failedUpdateRamDescription.to_dict()) == True
        assert target == self.failedUpdateRamDescription

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateRamDescription.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateRamDescription.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateRamDescription)
        assert "metadataField: description" in text
        assert "targetFolderPath: data/disk" in text
        assert "targetFolderName: disk" in text
        assert "targetFolderSize: 100" in text
        assert "targetFolderFileCount: 12" in text
        assert "targetStockageTotalMemory: 1000" in text
        assert "targetStockageAvailableMemory: 750" in text
        assert "targetStockageUsagePercentage: 25.0" in text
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
        assert self.failedUpdateRamDescription.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateRamDescription.uuid == "restored-uuid"
        assert self.failedUpdateRamDescription.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateRamDescription.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateRamDescription.checksum
        assert self.failedUpdateRamDescription.restore_identity({}) == False
        assert self.failedUpdateRamDescription.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateRamDescription.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateRamDescription.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateRamDescription.clone()
            assert clone.uuid != self.failedUpdateRamDescription.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateRamDescription.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateRamDescription = self.build_failedUpdateRamDescription(readOnly=True)
        assert lockedFailedUpdateRamDescription.unlock() == True
        assert lockedFailedUpdateRamDescription.instanceVersion == 2
        assert lockedFailedUpdateRamDescription.unlock() == False
        assert lockedFailedUpdateRamDescription.instanceVersion == 2
