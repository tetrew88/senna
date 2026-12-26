"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageExtraData import *

class Test_failedUpdateSystemStockageExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageExtraData

            attribute:
                failedUpdateSystemStockageExtraData: class to test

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

    def build_failedUpdateSystemStockageExtraData(self, readOnly: bool = False):
        return FailedUpdateSystemStockageExtraData(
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
            eventType="failedUpdateSystemStockageExtraData",
            event="failed update system stockage extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageExtraData",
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
            self.failedUpdateSystemStockageExtraData = self.build_failedUpdateSystemStockageExtraData()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemStockageExtraData, FailedUpdateSystemStockageExtraData)
        assert isinstance(self.failedUpdateSystemStockageExtraData, SystemStockageMetadataError)
        assert isinstance(self.failedUpdateSystemStockageExtraData, SystemStockageError)
        assert isinstance(self.failedUpdateSystemStockageExtraData, SystemStockageEvent)
        assert isinstance(self.failedUpdateSystemStockageExtraData, FailedUpdateFolderExtraData)
        assert isinstance(self.failedUpdateSystemStockageExtraData, FolderMetadataError)
        assert isinstance(self.failedUpdateSystemStockageExtraData, FolderError)
        assert isinstance(self.failedUpdateSystemStockageExtraData, FolderEvent)
        assert isinstance(self.failedUpdateSystemStockageExtraData, FailedUpdateSystemComponentExtraData)
        assert isinstance(self.failedUpdateSystemStockageExtraData, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateSystemStockageExtraData, SystemComponentError)
        assert isinstance(self.failedUpdateSystemStockageExtraData, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemStockageExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemStockageExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemStockageExtraData, ClassError)
        assert isinstance(self.failedUpdateSystemStockageExtraData, ClassEvent)
        assert isinstance(self.failedUpdateSystemStockageExtraData, Error)
        assert isinstance(self.failedUpdateSystemStockageExtraData, Event)
        assert isinstance(self.failedUpdateSystemStockageExtraData, MainClass)
        assert isinstance(self.failedUpdateSystemStockageExtraData, Exception)

        assert self.failedUpdateSystemStockageExtraData.id == 1
        assert self.failedUpdateSystemStockageExtraData.metadataField == "description"
        assert self.failedUpdateSystemStockageExtraData.modifiedKeys == ["description"]
        assert self.failedUpdateSystemStockageExtraData.targetFolderPath == "data/disk"
        assert self.failedUpdateSystemStockageExtraData.targetFolderName == "disk"
        assert self.failedUpdateSystemStockageExtraData.targetFolderSize == 100
        assert self.failedUpdateSystemStockageExtraData.targetFolderFileCount == 12
        assert self.failedUpdateSystemStockageExtraData.targetStockageTotalMemory == 1000
        assert self.failedUpdateSystemStockageExtraData.targetStockageAvailableMemory == 750
        assert self.failedUpdateSystemStockageExtraData.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateSystemStockageExtraData.targetComponentName == "test component"
        assert self.failedUpdateSystemStockageExtraData.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemStockageExtraData.targetSystemId == 7
        assert self.failedUpdateSystemStockageExtraData.targetId == 42
        assert self.failedUpdateSystemStockageExtraData.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemStockageExtraData.targetClassName == "TestTarget"
        assert self.failedUpdateSystemStockageExtraData.targetClassId == 10
        assert self.failedUpdateSystemStockageExtraData.targetClassCode == 256
        assert self.failedUpdateSystemStockageExtraData.eventType == "failedUpdateSystemStockageExtraData"
        assert self.failedUpdateSystemStockageExtraData.event == "failed update system stockage extra data"
        assert self.failedUpdateSystemStockageExtraData.classType == "FailedUpdateSystemStockageExtraData"
        assert self.failedUpdateSystemStockageExtraData.className == "FailedUpdateSystemStockageExtraData"
        assert self.failedUpdateSystemStockageExtraData.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemStockageExtraData = FailedUpdateSystemStockageExtraData()
        assert defaultFailedUpdateSystemStockageExtraData.id == 0
        assert defaultFailedUpdateSystemStockageExtraData.readOnly == True
        assert defaultFailedUpdateSystemStockageExtraData.metadataField == "extraData"
        assert defaultFailedUpdateSystemStockageExtraData.modifiedKeys == []
        assert defaultFailedUpdateSystemStockageExtraData.targetFolderPath == ""
        assert defaultFailedUpdateSystemStockageExtraData.targetFolderName == ""
        assert defaultFailedUpdateSystemStockageExtraData.targetFolderSize == -1
        assert defaultFailedUpdateSystemStockageExtraData.targetFolderFileCount == -1
        assert defaultFailedUpdateSystemStockageExtraData.targetStockageTotalMemory == -1
        assert defaultFailedUpdateSystemStockageExtraData.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateSystemStockageExtraData.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateSystemStockageExtraData.targetComponentName == ""
        assert defaultFailedUpdateSystemStockageExtraData.targetComponentType == ""
        assert defaultFailedUpdateSystemStockageExtraData.targetSystemId == 0
        assert defaultFailedUpdateSystemStockageExtraData.targetId == 0
        assert defaultFailedUpdateSystemStockageExtraData.targetClassUuid == ""
        assert defaultFailedUpdateSystemStockageExtraData.targetClassName == ""
        assert defaultFailedUpdateSystemStockageExtraData.targetClassId == 0
        assert defaultFailedUpdateSystemStockageExtraData.targetClassCode == 0
        assert defaultFailedUpdateSystemStockageExtraData.eventType == "systemStockageMetadataError"
        assert defaultFailedUpdateSystemStockageExtraData.event == "failed update system stockage extra data"
        assert defaultFailedUpdateSystemStockageExtraData.eventCode == 500
        assert defaultFailedUpdateSystemStockageExtraData.eventLevel == 2
        assert defaultFailedUpdateSystemStockageExtraData.classType == "FailedUpdateSystemStockageExtraData"
        assert defaultFailedUpdateSystemStockageExtraData.className == "FailedUpdateSystemStockageExtraData"
        assert defaultFailedUpdateSystemStockageExtraData.isConform == True

        with self.assertRaises(FailedUpdateSystemStockageExtraData):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(SystemStockageMetadataError):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(FailedUpdateFolderExtraData):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(FolderMetadataError):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemStockageExtraData
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemStockageExtraData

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
                FailedUpdateSystemStockageExtraData(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemStockageExtraData.to_dict()
        createdFailedUpdateSystemStockageExtraData = FailedUpdateSystemStockageExtraData.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemStockageExtraData, FailedUpdateSystemStockageExtraData)
        assert createdFailedUpdateSystemStockageExtraData == self.failedUpdateSystemStockageExtraData
        assert createdFailedUpdateSystemStockageExtraData.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageExtraData.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemStockageExtraData = FailedUpdateSystemStockageExtraData.__init_from_json__(self.failedUpdateSystemStockageExtraData.to_json())
        assert isinstance(createdFailedUpdateSystemStockageExtraData, FailedUpdateSystemStockageExtraData)
        assert createdFailedUpdateSystemStockageExtraData == self.failedUpdateSystemStockageExtraData

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageExtraData.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemStockageExtraData = FailedUpdateSystemStockageExtraData.__init_from_bytes__(self.failedUpdateSystemStockageExtraData.to_bytes())
        assert isinstance(createdFailedUpdateSystemStockageExtraData, FailedUpdateSystemStockageExtraData)
        assert createdFailedUpdateSystemStockageExtraData == self.failedUpdateSystemStockageExtraData

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageExtraData.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemStockageExtraData, attributeName, newValue)
            assert getattr(self.failedUpdateSystemStockageExtraData, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemStockageExtraData, attributeName, badValue)
            assert getattr(self.failedUpdateSystemStockageExtraData, attributeName) == newValue

            self.failedUpdateSystemStockageExtraData.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockageExtraData, attributeName, newValue)
            self.failedUpdateSystemStockageExtraData.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemStockageExtraData.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemStockageExtraData, attributeName)
            setattr(self.failedUpdateSystemStockageExtraData, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemStockageExtraData, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemStockageExtraData.check_attributes_conformity() == False
            assert self.failedUpdateSystemStockageExtraData.isConform == False
            assert str(self.failedUpdateSystemStockageExtraData) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemStockageExtraData, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemStockageExtraData, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemStockageExtraData.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageExtraData.targetId == 55
        assert self.failedUpdateSystemStockageExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageExtraData.targetClassName == source.className
        assert self.failedUpdateSystemStockageExtraData.targetClassId == 12
        assert self.failedUpdateSystemStockageExtraData.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageExtraData.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageExtraData.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageExtraData.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageExtraData.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageExtraData.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageExtraData.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageExtraData.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageExtraData.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageExtraData.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageExtraData.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageExtraData.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemStockageExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageExtraData.set_target_from_instance(source) == False

        self.failedUpdateSystemStockageExtraData.lock()
        assert self.failedUpdateSystemStockageExtraData.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageExtraData.set_target_from_component(source) == True
        assert self.failedUpdateSystemStockageExtraData.targetId == 55
        assert self.failedUpdateSystemStockageExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageExtraData.targetClassName == source.className
        assert self.failedUpdateSystemStockageExtraData.targetClassId == 12
        assert self.failedUpdateSystemStockageExtraData.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageExtraData.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageExtraData.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageExtraData.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageExtraData.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageExtraData.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageExtraData.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageExtraData.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageExtraData.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageExtraData.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageExtraData.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageExtraData.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemStockageExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageExtraData.set_target_from_component(source) == False

        self.failedUpdateSystemStockageExtraData.lock()
        assert self.failedUpdateSystemStockageExtraData.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageExtraData.set_target_from_folder(source) == True
        assert self.failedUpdateSystemStockageExtraData.targetId == 55
        assert self.failedUpdateSystemStockageExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageExtraData.targetClassName == source.className
        assert self.failedUpdateSystemStockageExtraData.targetClassId == 12
        assert self.failedUpdateSystemStockageExtraData.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageExtraData.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageExtraData.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageExtraData.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageExtraData.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageExtraData.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageExtraData.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageExtraData.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageExtraData.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageExtraData.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageExtraData.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageExtraData.set_target_from_folder(badSource) == False
        assert self.failedUpdateSystemStockageExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageExtraData.set_target_from_folder(source) == False

        self.failedUpdateSystemStockageExtraData.lock()
        assert self.failedUpdateSystemStockageExtraData.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemStockageExtraData.update({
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
        assert self.failedUpdateSystemStockageExtraData.metadataField == "tags"
        assert self.failedUpdateSystemStockageExtraData.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemStockageExtraData.targetFolderPath == "data/new"
        assert self.failedUpdateSystemStockageExtraData.targetFolderName == "new"
        assert self.failedUpdateSystemStockageExtraData.targetFolderSize == 200
        assert self.failedUpdateSystemStockageExtraData.targetFolderFileCount == 13
        assert self.failedUpdateSystemStockageExtraData.targetStockageTotalMemory == 2000
        assert self.failedUpdateSystemStockageExtraData.targetStockageAvailableMemory == 100
        assert self.failedUpdateSystemStockageExtraData.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateSystemStockageExtraData.targetComponentName == "new component"
        assert self.failedUpdateSystemStockageExtraData.targetComponentType == "soundCard"
        assert self.failedUpdateSystemStockageExtraData.targetSystemId == 8
        assert self.failedUpdateSystemStockageExtraData.targetId == 43
        assert self.failedUpdateSystemStockageExtraData.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemStockageExtraData.targetClassName == "NewTarget"
        assert self.failedUpdateSystemStockageExtraData.targetClassId == 11
        assert self.failedUpdateSystemStockageExtraData.targetClassCode == 257
        assert self.failedUpdateSystemStockageExtraData.description == "updated"

        assert self.failedUpdateSystemStockageExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemStockageExtraData.update("not_a_dict") == False
        assert self.failedUpdateSystemStockageExtraData.update({"readOnly": True}) == True
        assert self.failedUpdateSystemStockageExtraData.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemStockageExtraData.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemStockageExtraData.checksum
        assert "checksum" not in self.failedUpdateSystemStockageExtraData.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemStockageExtraData(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemStockageExtraData.to_dict()) == True
        assert target == self.failedUpdateSystemStockageExtraData

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemStockageExtraData.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemStockageExtraData.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemStockageExtraData)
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
        assert self.failedUpdateSystemStockageExtraData.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemStockageExtraData.uuid == "restored-uuid"
        assert self.failedUpdateSystemStockageExtraData.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemStockageExtraData.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemStockageExtraData.checksum
        assert self.failedUpdateSystemStockageExtraData.restore_identity({}) == False
        assert self.failedUpdateSystemStockageExtraData.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemStockageExtraData.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemStockageExtraData.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemStockageExtraData.clone()
            assert clone.uuid != self.failedUpdateSystemStockageExtraData.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemStockageExtraData.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemStockageExtraData = self.build_failedUpdateSystemStockageExtraData(readOnly=True)
        assert lockedFailedUpdateSystemStockageExtraData.unlock() == True
        assert lockedFailedUpdateSystemStockageExtraData.instanceVersion == 2
        assert lockedFailedUpdateSystemStockageExtraData.unlock() == False
        assert lockedFailedUpdateSystemStockageExtraData.instanceVersion == 2
