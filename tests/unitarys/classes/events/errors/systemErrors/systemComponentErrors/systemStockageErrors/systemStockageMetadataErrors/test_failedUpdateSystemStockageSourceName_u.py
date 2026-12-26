"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageSourceName import *

class Test_failedUpdateSystemStockageSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageSourceName

            attribute:
                failedUpdateSystemStockageSourceName: class to test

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

    def build_failedUpdateSystemStockageSourceName(self, readOnly: bool = False):
        return FailedUpdateSystemStockageSourceName(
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
            eventType="failedUpdateSystemStockageSourceName",
            event="failed update system stockage source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageSourceName",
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
            self.failedUpdateSystemStockageSourceName = self.build_failedUpdateSystemStockageSourceName()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemStockageSourceName, FailedUpdateSystemStockageSourceName)
        assert isinstance(self.failedUpdateSystemStockageSourceName, SystemStockageMetadataError)
        assert isinstance(self.failedUpdateSystemStockageSourceName, SystemStockageError)
        assert isinstance(self.failedUpdateSystemStockageSourceName, SystemStockageEvent)
        assert isinstance(self.failedUpdateSystemStockageSourceName, FailedUpdateFolderSourceName)
        assert isinstance(self.failedUpdateSystemStockageSourceName, FolderMetadataError)
        assert isinstance(self.failedUpdateSystemStockageSourceName, FolderError)
        assert isinstance(self.failedUpdateSystemStockageSourceName, FolderEvent)
        assert isinstance(self.failedUpdateSystemStockageSourceName, FailedUpdateSystemComponentSourceName)
        assert isinstance(self.failedUpdateSystemStockageSourceName, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateSystemStockageSourceName, SystemComponentError)
        assert isinstance(self.failedUpdateSystemStockageSourceName, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemStockageSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemStockageSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemStockageSourceName, ClassError)
        assert isinstance(self.failedUpdateSystemStockageSourceName, ClassEvent)
        assert isinstance(self.failedUpdateSystemStockageSourceName, Error)
        assert isinstance(self.failedUpdateSystemStockageSourceName, Event)
        assert isinstance(self.failedUpdateSystemStockageSourceName, MainClass)
        assert isinstance(self.failedUpdateSystemStockageSourceName, Exception)

        assert self.failedUpdateSystemStockageSourceName.id == 1
        assert self.failedUpdateSystemStockageSourceName.metadataField == "description"
        assert self.failedUpdateSystemStockageSourceName.modifiedKeys == ["description"]
        assert self.failedUpdateSystemStockageSourceName.targetFolderPath == "data/disk"
        assert self.failedUpdateSystemStockageSourceName.targetFolderName == "disk"
        assert self.failedUpdateSystemStockageSourceName.targetFolderSize == 100
        assert self.failedUpdateSystemStockageSourceName.targetFolderFileCount == 12
        assert self.failedUpdateSystemStockageSourceName.targetStockageTotalMemory == 1000
        assert self.failedUpdateSystemStockageSourceName.targetStockageAvailableMemory == 750
        assert self.failedUpdateSystemStockageSourceName.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateSystemStockageSourceName.targetComponentName == "test component"
        assert self.failedUpdateSystemStockageSourceName.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemStockageSourceName.targetSystemId == 7
        assert self.failedUpdateSystemStockageSourceName.targetId == 42
        assert self.failedUpdateSystemStockageSourceName.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemStockageSourceName.targetClassName == "TestTarget"
        assert self.failedUpdateSystemStockageSourceName.targetClassId == 10
        assert self.failedUpdateSystemStockageSourceName.targetClassCode == 256
        assert self.failedUpdateSystemStockageSourceName.eventType == "failedUpdateSystemStockageSourceName"
        assert self.failedUpdateSystemStockageSourceName.event == "failed update system stockage source name"
        assert self.failedUpdateSystemStockageSourceName.classType == "FailedUpdateSystemStockageSourceName"
        assert self.failedUpdateSystemStockageSourceName.className == "FailedUpdateSystemStockageSourceName"
        assert self.failedUpdateSystemStockageSourceName.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemStockageSourceName = FailedUpdateSystemStockageSourceName()
        assert defaultFailedUpdateSystemStockageSourceName.id == 0
        assert defaultFailedUpdateSystemStockageSourceName.readOnly == True
        assert defaultFailedUpdateSystemStockageSourceName.metadataField == "sourceName"
        assert defaultFailedUpdateSystemStockageSourceName.modifiedKeys == ["sourceName"]
        assert defaultFailedUpdateSystemStockageSourceName.targetFolderPath == ""
        assert defaultFailedUpdateSystemStockageSourceName.targetFolderName == ""
        assert defaultFailedUpdateSystemStockageSourceName.targetFolderSize == -1
        assert defaultFailedUpdateSystemStockageSourceName.targetFolderFileCount == -1
        assert defaultFailedUpdateSystemStockageSourceName.targetStockageTotalMemory == -1
        assert defaultFailedUpdateSystemStockageSourceName.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateSystemStockageSourceName.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateSystemStockageSourceName.targetComponentName == ""
        assert defaultFailedUpdateSystemStockageSourceName.targetComponentType == ""
        assert defaultFailedUpdateSystemStockageSourceName.targetSystemId == 0
        assert defaultFailedUpdateSystemStockageSourceName.targetId == 0
        assert defaultFailedUpdateSystemStockageSourceName.targetClassUuid == ""
        assert defaultFailedUpdateSystemStockageSourceName.targetClassName == ""
        assert defaultFailedUpdateSystemStockageSourceName.targetClassId == 0
        assert defaultFailedUpdateSystemStockageSourceName.targetClassCode == 0
        assert defaultFailedUpdateSystemStockageSourceName.eventType == "systemStockageMetadataError"
        assert defaultFailedUpdateSystemStockageSourceName.event == "failed update system stockage source name"
        assert defaultFailedUpdateSystemStockageSourceName.eventCode == 500
        assert defaultFailedUpdateSystemStockageSourceName.eventLevel == 2
        assert defaultFailedUpdateSystemStockageSourceName.classType == "FailedUpdateSystemStockageSourceName"
        assert defaultFailedUpdateSystemStockageSourceName.className == "FailedUpdateSystemStockageSourceName"
        assert defaultFailedUpdateSystemStockageSourceName.isConform == True

        with self.assertRaises(FailedUpdateSystemStockageSourceName):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(SystemStockageMetadataError):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(FailedUpdateFolderSourceName):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(FolderMetadataError):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemStockageSourceName
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemStockageSourceName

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
                FailedUpdateSystemStockageSourceName(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemStockageSourceName.to_dict()
        createdFailedUpdateSystemStockageSourceName = FailedUpdateSystemStockageSourceName.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemStockageSourceName, FailedUpdateSystemStockageSourceName)
        assert createdFailedUpdateSystemStockageSourceName == self.failedUpdateSystemStockageSourceName
        assert createdFailedUpdateSystemStockageSourceName.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageSourceName.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemStockageSourceName = FailedUpdateSystemStockageSourceName.__init_from_json__(self.failedUpdateSystemStockageSourceName.to_json())
        assert isinstance(createdFailedUpdateSystemStockageSourceName, FailedUpdateSystemStockageSourceName)
        assert createdFailedUpdateSystemStockageSourceName == self.failedUpdateSystemStockageSourceName

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageSourceName.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemStockageSourceName = FailedUpdateSystemStockageSourceName.__init_from_bytes__(self.failedUpdateSystemStockageSourceName.to_bytes())
        assert isinstance(createdFailedUpdateSystemStockageSourceName, FailedUpdateSystemStockageSourceName)
        assert createdFailedUpdateSystemStockageSourceName == self.failedUpdateSystemStockageSourceName

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageSourceName.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemStockageSourceName, attributeName, newValue)
            assert getattr(self.failedUpdateSystemStockageSourceName, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemStockageSourceName, attributeName, badValue)
            assert getattr(self.failedUpdateSystemStockageSourceName, attributeName) == newValue

            self.failedUpdateSystemStockageSourceName.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockageSourceName, attributeName, newValue)
            self.failedUpdateSystemStockageSourceName.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemStockageSourceName.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemStockageSourceName, attributeName)
            setattr(self.failedUpdateSystemStockageSourceName, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemStockageSourceName, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemStockageSourceName.check_attributes_conformity() == False
            assert self.failedUpdateSystemStockageSourceName.isConform == False
            assert str(self.failedUpdateSystemStockageSourceName) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemStockageSourceName, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemStockageSourceName, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemStockageSourceName.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageSourceName.targetId == 55
        assert self.failedUpdateSystemStockageSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageSourceName.targetClassName == source.className
        assert self.failedUpdateSystemStockageSourceName.targetClassId == 12
        assert self.failedUpdateSystemStockageSourceName.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageSourceName.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageSourceName.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageSourceName.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageSourceName.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageSourceName.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageSourceName.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageSourceName.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageSourceName.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageSourceName.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageSourceName.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageSourceName.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemStockageSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageSourceName.set_target_from_instance(source) == False

        self.failedUpdateSystemStockageSourceName.lock()
        assert self.failedUpdateSystemStockageSourceName.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageSourceName.set_target_from_component(source) == True
        assert self.failedUpdateSystemStockageSourceName.targetId == 55
        assert self.failedUpdateSystemStockageSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageSourceName.targetClassName == source.className
        assert self.failedUpdateSystemStockageSourceName.targetClassId == 12
        assert self.failedUpdateSystemStockageSourceName.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageSourceName.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageSourceName.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageSourceName.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageSourceName.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageSourceName.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageSourceName.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageSourceName.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageSourceName.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageSourceName.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageSourceName.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageSourceName.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemStockageSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageSourceName.set_target_from_component(source) == False

        self.failedUpdateSystemStockageSourceName.lock()
        assert self.failedUpdateSystemStockageSourceName.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageSourceName.set_target_from_folder(source) == True
        assert self.failedUpdateSystemStockageSourceName.targetId == 55
        assert self.failedUpdateSystemStockageSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageSourceName.targetClassName == source.className
        assert self.failedUpdateSystemStockageSourceName.targetClassId == 12
        assert self.failedUpdateSystemStockageSourceName.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageSourceName.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageSourceName.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageSourceName.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageSourceName.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageSourceName.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageSourceName.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageSourceName.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageSourceName.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageSourceName.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageSourceName.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageSourceName.set_target_from_folder(badSource) == False
        assert self.failedUpdateSystemStockageSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageSourceName.set_target_from_folder(source) == False

        self.failedUpdateSystemStockageSourceName.lock()
        assert self.failedUpdateSystemStockageSourceName.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemStockageSourceName.update({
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
        assert self.failedUpdateSystemStockageSourceName.metadataField == "tags"
        assert self.failedUpdateSystemStockageSourceName.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemStockageSourceName.targetFolderPath == "data/new"
        assert self.failedUpdateSystemStockageSourceName.targetFolderName == "new"
        assert self.failedUpdateSystemStockageSourceName.targetFolderSize == 200
        assert self.failedUpdateSystemStockageSourceName.targetFolderFileCount == 13
        assert self.failedUpdateSystemStockageSourceName.targetStockageTotalMemory == 2000
        assert self.failedUpdateSystemStockageSourceName.targetStockageAvailableMemory == 100
        assert self.failedUpdateSystemStockageSourceName.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateSystemStockageSourceName.targetComponentName == "new component"
        assert self.failedUpdateSystemStockageSourceName.targetComponentType == "soundCard"
        assert self.failedUpdateSystemStockageSourceName.targetSystemId == 8
        assert self.failedUpdateSystemStockageSourceName.targetId == 43
        assert self.failedUpdateSystemStockageSourceName.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemStockageSourceName.targetClassName == "NewTarget"
        assert self.failedUpdateSystemStockageSourceName.targetClassId == 11
        assert self.failedUpdateSystemStockageSourceName.targetClassCode == 257
        assert self.failedUpdateSystemStockageSourceName.description == "updated"

        assert self.failedUpdateSystemStockageSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemStockageSourceName.update("not_a_dict") == False
        assert self.failedUpdateSystemStockageSourceName.update({"readOnly": True}) == True
        assert self.failedUpdateSystemStockageSourceName.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemStockageSourceName.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemStockageSourceName.checksum
        assert "checksum" not in self.failedUpdateSystemStockageSourceName.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemStockageSourceName(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemStockageSourceName.to_dict()) == True
        assert target == self.failedUpdateSystemStockageSourceName

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemStockageSourceName.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemStockageSourceName.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemStockageSourceName)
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
        assert self.failedUpdateSystemStockageSourceName.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemStockageSourceName.uuid == "restored-uuid"
        assert self.failedUpdateSystemStockageSourceName.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemStockageSourceName.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemStockageSourceName.checksum
        assert self.failedUpdateSystemStockageSourceName.restore_identity({}) == False
        assert self.failedUpdateSystemStockageSourceName.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemStockageSourceName.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemStockageSourceName.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemStockageSourceName.clone()
            assert clone.uuid != self.failedUpdateSystemStockageSourceName.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemStockageSourceName.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemStockageSourceName = self.build_failedUpdateSystemStockageSourceName(readOnly=True)
        assert lockedFailedUpdateSystemStockageSourceName.unlock() == True
        assert lockedFailedUpdateSystemStockageSourceName.instanceVersion == 2
        assert lockedFailedUpdateSystemStockageSourceName.unlock() == False
        assert lockedFailedUpdateSystemStockageSourceName.instanceVersion == 2
