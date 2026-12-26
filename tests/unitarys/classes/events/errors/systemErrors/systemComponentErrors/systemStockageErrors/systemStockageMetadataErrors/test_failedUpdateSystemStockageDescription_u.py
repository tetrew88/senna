"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageDescription import *

class Test_failedUpdateSystemStockageDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageDescription

            attribute:
                failedUpdateSystemStockageDescription: class to test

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
                set_target_from_folder
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedUpdateSystemStockageDescription(self, readOnly: bool = False):
        return FailedUpdateSystemStockageDescription(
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
            eventType="failedUpdateSystemStockageDescription",
            event="failed update system stockage description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageDescription",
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
            self.failedUpdateSystemStockageDescription = self.build_failedUpdateSystemStockageDescription()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemStockageDescription, FailedUpdateSystemStockageDescription)
        assert isinstance(self.failedUpdateSystemStockageDescription, SystemStockageMetadataError)
        assert isinstance(self.failedUpdateSystemStockageDescription, SystemStockageError)
        assert isinstance(self.failedUpdateSystemStockageDescription, SystemStockageEvent)
        assert isinstance(self.failedUpdateSystemStockageDescription, FailedUpdateFolderDescription)
        assert isinstance(self.failedUpdateSystemStockageDescription, FolderMetadataError)
        assert isinstance(self.failedUpdateSystemStockageDescription, FolderError)
        assert isinstance(self.failedUpdateSystemStockageDescription, FolderEvent)
        assert isinstance(self.failedUpdateSystemStockageDescription, FailedUpdateSystemComponentDescription)
        assert isinstance(self.failedUpdateSystemStockageDescription, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateSystemStockageDescription, SystemComponentError)
        assert isinstance(self.failedUpdateSystemStockageDescription, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemStockageDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemStockageDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemStockageDescription, ClassError)
        assert isinstance(self.failedUpdateSystemStockageDescription, ClassEvent)
        assert isinstance(self.failedUpdateSystemStockageDescription, Error)
        assert isinstance(self.failedUpdateSystemStockageDescription, Event)
        assert isinstance(self.failedUpdateSystemStockageDescription, MainClass)
        assert isinstance(self.failedUpdateSystemStockageDescription, Exception)

        assert self.failedUpdateSystemStockageDescription.id == 1
        assert self.failedUpdateSystemStockageDescription.metadataField == "description"
        assert self.failedUpdateSystemStockageDescription.modifiedKeys == ["description"]
        assert self.failedUpdateSystemStockageDescription.targetFolderPath == "data/disk"
        assert self.failedUpdateSystemStockageDescription.targetFolderName == "disk"
        assert self.failedUpdateSystemStockageDescription.targetFolderSize == 100
        assert self.failedUpdateSystemStockageDescription.targetFolderFileCount == 12
        assert self.failedUpdateSystemStockageDescription.targetStockageTotalMemory == 1000
        assert self.failedUpdateSystemStockageDescription.targetStockageAvailableMemory == 750
        assert self.failedUpdateSystemStockageDescription.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateSystemStockageDescription.targetComponentName == "test component"
        assert self.failedUpdateSystemStockageDescription.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemStockageDescription.targetSystemId == 7
        assert self.failedUpdateSystemStockageDescription.targetId == 42
        assert self.failedUpdateSystemStockageDescription.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemStockageDescription.targetClassName == "TestTarget"
        assert self.failedUpdateSystemStockageDescription.targetClassId == 10
        assert self.failedUpdateSystemStockageDescription.targetClassCode == 256
        assert self.failedUpdateSystemStockageDescription.eventType == "failedUpdateSystemStockageDescription"
        assert self.failedUpdateSystemStockageDescription.event == "failed update system stockage description"
        assert self.failedUpdateSystemStockageDescription.classType == "FailedUpdateSystemStockageDescription"
        assert self.failedUpdateSystemStockageDescription.className == "FailedUpdateSystemStockageDescription"
        assert self.failedUpdateSystemStockageDescription.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemStockageDescription = FailedUpdateSystemStockageDescription()
        assert defaultFailedUpdateSystemStockageDescription.id == 0
        assert defaultFailedUpdateSystemStockageDescription.readOnly == True
        assert defaultFailedUpdateSystemStockageDescription.metadataField == "description"
        assert defaultFailedUpdateSystemStockageDescription.modifiedKeys == ["description"]
        assert defaultFailedUpdateSystemStockageDescription.targetFolderPath == ""
        assert defaultFailedUpdateSystemStockageDescription.targetFolderName == ""
        assert defaultFailedUpdateSystemStockageDescription.targetFolderSize == -1
        assert defaultFailedUpdateSystemStockageDescription.targetFolderFileCount == -1
        assert defaultFailedUpdateSystemStockageDescription.targetStockageTotalMemory == -1
        assert defaultFailedUpdateSystemStockageDescription.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateSystemStockageDescription.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateSystemStockageDescription.targetComponentName == ""
        assert defaultFailedUpdateSystemStockageDescription.targetComponentType == ""
        assert defaultFailedUpdateSystemStockageDescription.targetSystemId == 0
        assert defaultFailedUpdateSystemStockageDescription.targetId == 0
        assert defaultFailedUpdateSystemStockageDescription.targetClassUuid == ""
        assert defaultFailedUpdateSystemStockageDescription.targetClassName == ""
        assert defaultFailedUpdateSystemStockageDescription.targetClassId == 0
        assert defaultFailedUpdateSystemStockageDescription.targetClassCode == 0
        assert defaultFailedUpdateSystemStockageDescription.eventType == "systemStockageMetadataError"
        assert defaultFailedUpdateSystemStockageDescription.event == "failed update system stockage description"
        assert defaultFailedUpdateSystemStockageDescription.eventCode == 500
        assert defaultFailedUpdateSystemStockageDescription.eventLevel == 2
        assert defaultFailedUpdateSystemStockageDescription.classType == "FailedUpdateSystemStockageDescription"
        assert defaultFailedUpdateSystemStockageDescription.className == "FailedUpdateSystemStockageDescription"
        assert defaultFailedUpdateSystemStockageDescription.isConform == True

        with self.assertRaises(FailedUpdateSystemStockageDescription):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(SystemStockageMetadataError):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(FailedUpdateFolderDescription):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(FolderMetadataError):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(FailedUpdateSystemComponentDescription):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemStockageDescription
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemStockageDescription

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
                FailedUpdateSystemStockageDescription(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemStockageDescription.to_dict()
        createdFailedUpdateSystemStockageDescription = FailedUpdateSystemStockageDescription.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemStockageDescription, FailedUpdateSystemStockageDescription)
        assert createdFailedUpdateSystemStockageDescription == self.failedUpdateSystemStockageDescription
        assert createdFailedUpdateSystemStockageDescription.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageDescription.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemStockageDescription = FailedUpdateSystemStockageDescription.__init_from_json__(self.failedUpdateSystemStockageDescription.to_json())
        assert isinstance(createdFailedUpdateSystemStockageDescription, FailedUpdateSystemStockageDescription)
        assert createdFailedUpdateSystemStockageDescription == self.failedUpdateSystemStockageDescription

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageDescription.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemStockageDescription = FailedUpdateSystemStockageDescription.__init_from_bytes__(self.failedUpdateSystemStockageDescription.to_bytes())
        assert isinstance(createdFailedUpdateSystemStockageDescription, FailedUpdateSystemStockageDescription)
        assert createdFailedUpdateSystemStockageDescription == self.failedUpdateSystemStockageDescription

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageDescription.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemStockageDescription, attributeName, newValue)
            assert getattr(self.failedUpdateSystemStockageDescription, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemStockageDescription, attributeName, badValue)
            assert getattr(self.failedUpdateSystemStockageDescription, attributeName) == newValue

            self.failedUpdateSystemStockageDescription.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockageDescription, attributeName, newValue)
            self.failedUpdateSystemStockageDescription.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemStockageDescription.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemStockageDescription, attributeName)
            setattr(self.failedUpdateSystemStockageDescription, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemStockageDescription, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemStockageDescription.check_attributes_conformity() == False
            assert self.failedUpdateSystemStockageDescription.isConform == False
            assert str(self.failedUpdateSystemStockageDescription) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemStockageDescription, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemStockageDescription, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemStockageDescription.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageDescription.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageDescription.targetId == 55
        assert self.failedUpdateSystemStockageDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageDescription.targetClassName == source.className
        assert self.failedUpdateSystemStockageDescription.targetClassId == 12
        assert self.failedUpdateSystemStockageDescription.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageDescription.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageDescription.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageDescription.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageDescription.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageDescription.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageDescription.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageDescription.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageDescription.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageDescription.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageDescription.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageDescription.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemStockageDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageDescription.set_target_from_instance(source) == False

        self.failedUpdateSystemStockageDescription.lock()
        assert self.failedUpdateSystemStockageDescription.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageDescription.set_target_from_component(source) == True
        assert self.failedUpdateSystemStockageDescription.targetId == 55
        assert self.failedUpdateSystemStockageDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageDescription.targetClassName == source.className
        assert self.failedUpdateSystemStockageDescription.targetClassId == 12
        assert self.failedUpdateSystemStockageDescription.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageDescription.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageDescription.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageDescription.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageDescription.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageDescription.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageDescription.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageDescription.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageDescription.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageDescription.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageDescription.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageDescription.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemStockageDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageDescription.set_target_from_component(source) == False

        self.failedUpdateSystemStockageDescription.lock()
        assert self.failedUpdateSystemStockageDescription.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageDescription.set_target_from_folder(source) == True
        assert self.failedUpdateSystemStockageDescription.targetId == 55
        assert self.failedUpdateSystemStockageDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageDescription.targetClassName == source.className
        assert self.failedUpdateSystemStockageDescription.targetClassId == 12
        assert self.failedUpdateSystemStockageDescription.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageDescription.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageDescription.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageDescription.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageDescription.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageDescription.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageDescription.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageDescription.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageDescription.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageDescription.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageDescription.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageDescription.set_target_from_folder(badSource) == False
        assert self.failedUpdateSystemStockageDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageDescription.set_target_from_folder(source) == False

        self.failedUpdateSystemStockageDescription.lock()
        assert self.failedUpdateSystemStockageDescription.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemStockageDescription.update({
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
        assert self.failedUpdateSystemStockageDescription.metadataField == "tags"
        assert self.failedUpdateSystemStockageDescription.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemStockageDescription.targetFolderPath == "data/new"
        assert self.failedUpdateSystemStockageDescription.targetFolderName == "new"
        assert self.failedUpdateSystemStockageDescription.targetFolderSize == 200
        assert self.failedUpdateSystemStockageDescription.targetFolderFileCount == 13
        assert self.failedUpdateSystemStockageDescription.targetStockageTotalMemory == 2000
        assert self.failedUpdateSystemStockageDescription.targetStockageAvailableMemory == 100
        assert self.failedUpdateSystemStockageDescription.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateSystemStockageDescription.targetComponentName == "new component"
        assert self.failedUpdateSystemStockageDescription.targetComponentType == "soundCard"
        assert self.failedUpdateSystemStockageDescription.targetSystemId == 8
        assert self.failedUpdateSystemStockageDescription.targetId == 43
        assert self.failedUpdateSystemStockageDescription.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemStockageDescription.targetClassName == "NewTarget"
        assert self.failedUpdateSystemStockageDescription.targetClassId == 11
        assert self.failedUpdateSystemStockageDescription.targetClassCode == 257
        assert self.failedUpdateSystemStockageDescription.description == "updated"

        assert self.failedUpdateSystemStockageDescription.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemStockageDescription.update("not_a_dict") == False
        assert self.failedUpdateSystemStockageDescription.update({"readOnly": True}) == True
        assert self.failedUpdateSystemStockageDescription.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemStockageDescription.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemStockageDescription.checksum
        assert "checksum" not in self.failedUpdateSystemStockageDescription.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemStockageDescription(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemStockageDescription.to_dict()) == True
        assert target == self.failedUpdateSystemStockageDescription

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemStockageDescription.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemStockageDescription.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemStockageDescription)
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
        assert self.failedUpdateSystemStockageDescription.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemStockageDescription.uuid == "restored-uuid"
        assert self.failedUpdateSystemStockageDescription.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemStockageDescription.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemStockageDescription.checksum
        assert self.failedUpdateSystemStockageDescription.restore_identity({}) == False
        assert self.failedUpdateSystemStockageDescription.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemStockageDescription.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemStockageDescription.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemStockageDescription.clone()
            assert clone.uuid != self.failedUpdateSystemStockageDescription.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemStockageDescription.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemStockageDescription = self.build_failedUpdateSystemStockageDescription(readOnly=True)
        assert lockedFailedUpdateSystemStockageDescription.unlock() == True
        assert lockedFailedUpdateSystemStockageDescription.instanceVersion == 2
        assert lockedFailedUpdateSystemStockageDescription.unlock() == False
        assert lockedFailedUpdateSystemStockageDescription.instanceVersion == 2
