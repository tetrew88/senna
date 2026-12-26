"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageIdentity import *

class Test_failedUpdateSystemStockageIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageIdentity

            attribute:
                failedUpdateSystemStockageIdentity: class to test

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

    def build_failedUpdateSystemStockageIdentity(self, readOnly: bool = False):
        return FailedUpdateSystemStockageIdentity(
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
            eventType="failedUpdateSystemStockageIdentity",
            event="failed update system stockage identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageIdentity",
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
            self.failedUpdateSystemStockageIdentity = self.build_failedUpdateSystemStockageIdentity()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemStockageIdentity, FailedUpdateSystemStockageIdentity)
        assert isinstance(self.failedUpdateSystemStockageIdentity, SystemStockageMetadataError)
        assert isinstance(self.failedUpdateSystemStockageIdentity, SystemStockageError)
        assert isinstance(self.failedUpdateSystemStockageIdentity, SystemStockageEvent)
        assert isinstance(self.failedUpdateSystemStockageIdentity, FailedUpdateFolderIdentity)
        assert isinstance(self.failedUpdateSystemStockageIdentity, FolderMetadataError)
        assert isinstance(self.failedUpdateSystemStockageIdentity, FolderError)
        assert isinstance(self.failedUpdateSystemStockageIdentity, FolderEvent)
        assert isinstance(self.failedUpdateSystemStockageIdentity, FailedUpdateSystemComponentIdentity)
        assert isinstance(self.failedUpdateSystemStockageIdentity, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateSystemStockageIdentity, SystemComponentError)
        assert isinstance(self.failedUpdateSystemStockageIdentity, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemStockageIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemStockageIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemStockageIdentity, ClassError)
        assert isinstance(self.failedUpdateSystemStockageIdentity, ClassEvent)
        assert isinstance(self.failedUpdateSystemStockageIdentity, Error)
        assert isinstance(self.failedUpdateSystemStockageIdentity, Event)
        assert isinstance(self.failedUpdateSystemStockageIdentity, MainClass)
        assert isinstance(self.failedUpdateSystemStockageIdentity, Exception)

        assert self.failedUpdateSystemStockageIdentity.id == 1
        assert self.failedUpdateSystemStockageIdentity.metadataField == "description"
        assert self.failedUpdateSystemStockageIdentity.modifiedKeys == ["description"]
        assert self.failedUpdateSystemStockageIdentity.targetFolderPath == "data/disk"
        assert self.failedUpdateSystemStockageIdentity.targetFolderName == "disk"
        assert self.failedUpdateSystemStockageIdentity.targetFolderSize == 100
        assert self.failedUpdateSystemStockageIdentity.targetFolderFileCount == 12
        assert self.failedUpdateSystemStockageIdentity.targetStockageTotalMemory == 1000
        assert self.failedUpdateSystemStockageIdentity.targetStockageAvailableMemory == 750
        assert self.failedUpdateSystemStockageIdentity.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateSystemStockageIdentity.targetComponentName == "test component"
        assert self.failedUpdateSystemStockageIdentity.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemStockageIdentity.targetSystemId == 7
        assert self.failedUpdateSystemStockageIdentity.targetId == 42
        assert self.failedUpdateSystemStockageIdentity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemStockageIdentity.targetClassName == "TestTarget"
        assert self.failedUpdateSystemStockageIdentity.targetClassId == 10
        assert self.failedUpdateSystemStockageIdentity.targetClassCode == 256
        assert self.failedUpdateSystemStockageIdentity.eventType == "failedUpdateSystemStockageIdentity"
        assert self.failedUpdateSystemStockageIdentity.event == "failed update system stockage identity"
        assert self.failedUpdateSystemStockageIdentity.classType == "FailedUpdateSystemStockageIdentity"
        assert self.failedUpdateSystemStockageIdentity.className == "FailedUpdateSystemStockageIdentity"
        assert self.failedUpdateSystemStockageIdentity.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemStockageIdentity = FailedUpdateSystemStockageIdentity()
        assert defaultFailedUpdateSystemStockageIdentity.id == 0
        assert defaultFailedUpdateSystemStockageIdentity.readOnly == True
        assert defaultFailedUpdateSystemStockageIdentity.metadataField == "identity"
        assert defaultFailedUpdateSystemStockageIdentity.modifiedKeys == []
        assert defaultFailedUpdateSystemStockageIdentity.targetFolderPath == ""
        assert defaultFailedUpdateSystemStockageIdentity.targetFolderName == ""
        assert defaultFailedUpdateSystemStockageIdentity.targetFolderSize == -1
        assert defaultFailedUpdateSystemStockageIdentity.targetFolderFileCount == -1
        assert defaultFailedUpdateSystemStockageIdentity.targetStockageTotalMemory == -1
        assert defaultFailedUpdateSystemStockageIdentity.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateSystemStockageIdentity.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateSystemStockageIdentity.targetComponentName == ""
        assert defaultFailedUpdateSystemStockageIdentity.targetComponentType == ""
        assert defaultFailedUpdateSystemStockageIdentity.targetSystemId == 0
        assert defaultFailedUpdateSystemStockageIdentity.targetId == 0
        assert defaultFailedUpdateSystemStockageIdentity.targetClassUuid == ""
        assert defaultFailedUpdateSystemStockageIdentity.targetClassName == ""
        assert defaultFailedUpdateSystemStockageIdentity.targetClassId == 0
        assert defaultFailedUpdateSystemStockageIdentity.targetClassCode == 0
        assert defaultFailedUpdateSystemStockageIdentity.eventType == "systemStockageMetadataError"
        assert defaultFailedUpdateSystemStockageIdentity.event == "failed update system stockage identity"
        assert defaultFailedUpdateSystemStockageIdentity.eventCode == 500
        assert defaultFailedUpdateSystemStockageIdentity.eventLevel == 2
        assert defaultFailedUpdateSystemStockageIdentity.classType == "FailedUpdateSystemStockageIdentity"
        assert defaultFailedUpdateSystemStockageIdentity.className == "FailedUpdateSystemStockageIdentity"
        assert defaultFailedUpdateSystemStockageIdentity.isConform == True

        with self.assertRaises(FailedUpdateSystemStockageIdentity):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(SystemStockageMetadataError):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(FailedUpdateFolderIdentity):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(FolderMetadataError):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemStockageIdentity
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemStockageIdentity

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
                FailedUpdateSystemStockageIdentity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemStockageIdentity.to_dict()
        createdFailedUpdateSystemStockageIdentity = FailedUpdateSystemStockageIdentity.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemStockageIdentity, FailedUpdateSystemStockageIdentity)
        assert createdFailedUpdateSystemStockageIdentity == self.failedUpdateSystemStockageIdentity
        assert createdFailedUpdateSystemStockageIdentity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageIdentity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemStockageIdentity = FailedUpdateSystemStockageIdentity.__init_from_json__(self.failedUpdateSystemStockageIdentity.to_json())
        assert isinstance(createdFailedUpdateSystemStockageIdentity, FailedUpdateSystemStockageIdentity)
        assert createdFailedUpdateSystemStockageIdentity == self.failedUpdateSystemStockageIdentity

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageIdentity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemStockageIdentity = FailedUpdateSystemStockageIdentity.__init_from_bytes__(self.failedUpdateSystemStockageIdentity.to_bytes())
        assert isinstance(createdFailedUpdateSystemStockageIdentity, FailedUpdateSystemStockageIdentity)
        assert createdFailedUpdateSystemStockageIdentity == self.failedUpdateSystemStockageIdentity

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageIdentity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemStockageIdentity, attributeName, newValue)
            assert getattr(self.failedUpdateSystemStockageIdentity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemStockageIdentity, attributeName, badValue)
            assert getattr(self.failedUpdateSystemStockageIdentity, attributeName) == newValue

            self.failedUpdateSystemStockageIdentity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockageIdentity, attributeName, newValue)
            self.failedUpdateSystemStockageIdentity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemStockageIdentity.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemStockageIdentity, attributeName)
            setattr(self.failedUpdateSystemStockageIdentity, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemStockageIdentity, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemStockageIdentity.check_attributes_conformity() == False
            assert self.failedUpdateSystemStockageIdentity.isConform == False
            assert str(self.failedUpdateSystemStockageIdentity) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemStockageIdentity, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemStockageIdentity, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemStockageIdentity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageIdentity.targetId == 55
        assert self.failedUpdateSystemStockageIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageIdentity.targetClassName == source.className
        assert self.failedUpdateSystemStockageIdentity.targetClassId == 12
        assert self.failedUpdateSystemStockageIdentity.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageIdentity.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageIdentity.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageIdentity.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageIdentity.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageIdentity.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageIdentity.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageIdentity.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageIdentity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageIdentity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageIdentity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageIdentity.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemStockageIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageIdentity.set_target_from_instance(source) == False

        self.failedUpdateSystemStockageIdentity.lock()
        assert self.failedUpdateSystemStockageIdentity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageIdentity.set_target_from_component(source) == True
        assert self.failedUpdateSystemStockageIdentity.targetId == 55
        assert self.failedUpdateSystemStockageIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageIdentity.targetClassName == source.className
        assert self.failedUpdateSystemStockageIdentity.targetClassId == 12
        assert self.failedUpdateSystemStockageIdentity.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageIdentity.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageIdentity.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageIdentity.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageIdentity.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageIdentity.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageIdentity.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageIdentity.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageIdentity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageIdentity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageIdentity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageIdentity.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemStockageIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageIdentity.set_target_from_component(source) == False

        self.failedUpdateSystemStockageIdentity.lock()
        assert self.failedUpdateSystemStockageIdentity.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageIdentity.set_target_from_folder(source) == True
        assert self.failedUpdateSystemStockageIdentity.targetId == 55
        assert self.failedUpdateSystemStockageIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageIdentity.targetClassName == source.className
        assert self.failedUpdateSystemStockageIdentity.targetClassId == 12
        assert self.failedUpdateSystemStockageIdentity.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageIdentity.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageIdentity.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageIdentity.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageIdentity.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageIdentity.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageIdentity.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageIdentity.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageIdentity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageIdentity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageIdentity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageIdentity.set_target_from_folder(badSource) == False
        assert self.failedUpdateSystemStockageIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageIdentity.set_target_from_folder(source) == False

        self.failedUpdateSystemStockageIdentity.lock()
        assert self.failedUpdateSystemStockageIdentity.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemStockageIdentity.update({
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
        assert self.failedUpdateSystemStockageIdentity.metadataField == "tags"
        assert self.failedUpdateSystemStockageIdentity.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemStockageIdentity.targetFolderPath == "data/new"
        assert self.failedUpdateSystemStockageIdentity.targetFolderName == "new"
        assert self.failedUpdateSystemStockageIdentity.targetFolderSize == 200
        assert self.failedUpdateSystemStockageIdentity.targetFolderFileCount == 13
        assert self.failedUpdateSystemStockageIdentity.targetStockageTotalMemory == 2000
        assert self.failedUpdateSystemStockageIdentity.targetStockageAvailableMemory == 100
        assert self.failedUpdateSystemStockageIdentity.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateSystemStockageIdentity.targetComponentName == "new component"
        assert self.failedUpdateSystemStockageIdentity.targetComponentType == "soundCard"
        assert self.failedUpdateSystemStockageIdentity.targetSystemId == 8
        assert self.failedUpdateSystemStockageIdentity.targetId == 43
        assert self.failedUpdateSystemStockageIdentity.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemStockageIdentity.targetClassName == "NewTarget"
        assert self.failedUpdateSystemStockageIdentity.targetClassId == 11
        assert self.failedUpdateSystemStockageIdentity.targetClassCode == 257
        assert self.failedUpdateSystemStockageIdentity.description == "updated"

        assert self.failedUpdateSystemStockageIdentity.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemStockageIdentity.update("not_a_dict") == False
        assert self.failedUpdateSystemStockageIdentity.update({"readOnly": True}) == True
        assert self.failedUpdateSystemStockageIdentity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemStockageIdentity.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemStockageIdentity.checksum
        assert "checksum" not in self.failedUpdateSystemStockageIdentity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemStockageIdentity(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemStockageIdentity.to_dict()) == True
        assert target == self.failedUpdateSystemStockageIdentity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemStockageIdentity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemStockageIdentity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemStockageIdentity)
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
        assert self.failedUpdateSystemStockageIdentity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemStockageIdentity.uuid == "restored-uuid"
        assert self.failedUpdateSystemStockageIdentity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemStockageIdentity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemStockageIdentity.checksum
        assert self.failedUpdateSystemStockageIdentity.restore_identity({}) == False
        assert self.failedUpdateSystemStockageIdentity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemStockageIdentity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemStockageIdentity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemStockageIdentity.clone()
            assert clone.uuid != self.failedUpdateSystemStockageIdentity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemStockageIdentity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemStockageIdentity = self.build_failedUpdateSystemStockageIdentity(readOnly=True)
        assert lockedFailedUpdateSystemStockageIdentity.unlock() == True
        assert lockedFailedUpdateSystemStockageIdentity.instanceVersion == 2
        assert lockedFailedUpdateSystemStockageIdentity.unlock() == False
        assert lockedFailedUpdateSystemStockageIdentity.instanceVersion == 2
