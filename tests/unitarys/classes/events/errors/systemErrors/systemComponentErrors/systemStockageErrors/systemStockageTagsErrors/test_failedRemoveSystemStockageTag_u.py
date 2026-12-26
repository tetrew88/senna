"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedRemoveSystemStockageTag import *

class Test_failedRemoveSystemStockageTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveSystemStockageTag

            attribute:
                failedRemoveSystemStockageTag: class to test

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

    def build_failedRemoveSystemStockageTag(self, readOnly: bool = False):
        return FailedRemoveSystemStockageTag(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="failedRemoveSystemStockageTag",
            event="failed remove system stockage tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveSystemStockageTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveSystemStockageTag",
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
            self.failedRemoveSystemStockageTag = self.build_failedRemoveSystemStockageTag()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRemoveSystemStockageTag, FailedRemoveSystemStockageTag)
        assert isinstance(self.failedRemoveSystemStockageTag, SystemStockageTagsError)
        assert isinstance(self.failedRemoveSystemStockageTag, SystemStockageError)
        assert isinstance(self.failedRemoveSystemStockageTag, SystemStockageEvent)
        assert isinstance(self.failedRemoveSystemStockageTag, FailedRemoveFolderTag)
        assert isinstance(self.failedRemoveSystemStockageTag, FolderTagsError)
        assert isinstance(self.failedRemoveSystemStockageTag, FolderError)
        assert isinstance(self.failedRemoveSystemStockageTag, FolderEvent)
        assert isinstance(self.failedRemoveSystemStockageTag, FailedRemoveSystemComponentTag)
        assert isinstance(self.failedRemoveSystemStockageTag, SystemComponentTagsError)
        assert isinstance(self.failedRemoveSystemStockageTag, SystemComponentError)
        assert isinstance(self.failedRemoveSystemStockageTag, SystemComponentEvent)
        assert isinstance(self.failedRemoveSystemStockageTag, ClassTagsError)
        assert isinstance(self.failedRemoveSystemStockageTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveSystemStockageTag, ClassError)
        assert isinstance(self.failedRemoveSystemStockageTag, ClassEvent)
        assert isinstance(self.failedRemoveSystemStockageTag, Error)
        assert isinstance(self.failedRemoveSystemStockageTag, Event)
        assert isinstance(self.failedRemoveSystemStockageTag, MainClass)
        assert isinstance(self.failedRemoveSystemStockageTag, Exception)

        assert self.failedRemoveSystemStockageTag.id == 1
        assert self.failedRemoveSystemStockageTag.targetTag == "office"
        assert self.failedRemoveSystemStockageTag.tagAction == "added"
        assert self.failedRemoveSystemStockageTag.targetFolderPath == "data/disk"
        assert self.failedRemoveSystemStockageTag.targetFolderName == "disk"
        assert self.failedRemoveSystemStockageTag.targetFolderSize == 100
        assert self.failedRemoveSystemStockageTag.targetFolderFileCount == 12
        assert self.failedRemoveSystemStockageTag.targetStockageTotalMemory == 1000
        assert self.failedRemoveSystemStockageTag.targetStockageAvailableMemory == 750
        assert self.failedRemoveSystemStockageTag.targetStockageUsagePercentage == 25.0
        assert self.failedRemoveSystemStockageTag.targetComponentName == "test component"
        assert self.failedRemoveSystemStockageTag.targetComponentType == "graphicCard"
        assert self.failedRemoveSystemStockageTag.targetSystemId == 7
        assert self.failedRemoveSystemStockageTag.targetId == 42
        assert self.failedRemoveSystemStockageTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRemoveSystemStockageTag.targetClassName == "TestTarget"
        assert self.failedRemoveSystemStockageTag.targetClassId == 10
        assert self.failedRemoveSystemStockageTag.targetClassCode == 256
        assert self.failedRemoveSystemStockageTag.eventType == "failedRemoveSystemStockageTag"
        assert self.failedRemoveSystemStockageTag.event == "failed remove system stockage tag"
        assert self.failedRemoveSystemStockageTag.classType == "FailedRemoveSystemStockageTag"
        assert self.failedRemoveSystemStockageTag.className == "FailedRemoveSystemStockageTag"
        assert self.failedRemoveSystemStockageTag.isConform == True

    def test_creation(self):
        defaultFailedRemoveSystemStockageTag = FailedRemoveSystemStockageTag()
        assert defaultFailedRemoveSystemStockageTag.id == 0
        assert defaultFailedRemoveSystemStockageTag.readOnly == True
        assert defaultFailedRemoveSystemStockageTag.targetTag == ""
        assert defaultFailedRemoveSystemStockageTag.tagAction == "remove"
        assert defaultFailedRemoveSystemStockageTag.targetFolderPath == ""
        assert defaultFailedRemoveSystemStockageTag.targetFolderName == ""
        assert defaultFailedRemoveSystemStockageTag.targetFolderSize == -1
        assert defaultFailedRemoveSystemStockageTag.targetFolderFileCount == -1
        assert defaultFailedRemoveSystemStockageTag.targetStockageTotalMemory == -1
        assert defaultFailedRemoveSystemStockageTag.targetStockageAvailableMemory == -1
        assert defaultFailedRemoveSystemStockageTag.targetStockageUsagePercentage == -1.0
        assert defaultFailedRemoveSystemStockageTag.targetComponentName == ""
        assert defaultFailedRemoveSystemStockageTag.targetComponentType == ""
        assert defaultFailedRemoveSystemStockageTag.targetSystemId == 0
        assert defaultFailedRemoveSystemStockageTag.targetId == 0
        assert defaultFailedRemoveSystemStockageTag.targetClassUuid == ""
        assert defaultFailedRemoveSystemStockageTag.targetClassName == ""
        assert defaultFailedRemoveSystemStockageTag.targetClassId == 0
        assert defaultFailedRemoveSystemStockageTag.targetClassCode == 0
        assert defaultFailedRemoveSystemStockageTag.eventType == "systemStockageTagsError"
        assert defaultFailedRemoveSystemStockageTag.event == "failed remove system stockage tag"
        assert defaultFailedRemoveSystemStockageTag.eventCode == 500
        assert defaultFailedRemoveSystemStockageTag.eventLevel == 2
        assert defaultFailedRemoveSystemStockageTag.classType == "FailedRemoveSystemStockageTag"
        assert defaultFailedRemoveSystemStockageTag.className == "FailedRemoveSystemStockageTag"
        assert defaultFailedRemoveSystemStockageTag.isConform == True

        with self.assertRaises(FailedRemoveSystemStockageTag):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(SystemStockageTagsError):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(SystemStockageError):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(FailedRemoveFolderTag):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(FolderTagsError):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(FolderError):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(FolderEvent):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(FailedRemoveSystemComponentTag):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(ClassError):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(Error):
            raise defaultFailedRemoveSystemStockageTag
        with self.assertRaises(Event):
            raise defaultFailedRemoveSystemStockageTag

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                FailedRemoveSystemStockageTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRemoveSystemStockageTag.to_dict()
        createdFailedRemoveSystemStockageTag = FailedRemoveSystemStockageTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedRemoveSystemStockageTag, FailedRemoveSystemStockageTag)
        assert createdFailedRemoveSystemStockageTag == self.failedRemoveSystemStockageTag
        assert createdFailedRemoveSystemStockageTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRemoveSystemStockageTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemStockageTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRemoveSystemStockageTag = FailedRemoveSystemStockageTag.__init_from_json__(self.failedRemoveSystemStockageTag.to_json())
        assert isinstance(createdFailedRemoveSystemStockageTag, FailedRemoveSystemStockageTag)
        assert createdFailedRemoveSystemStockageTag == self.failedRemoveSystemStockageTag

        with self.assertRaises(TypeError):
            FailedRemoveSystemStockageTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemStockageTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRemoveSystemStockageTag = FailedRemoveSystemStockageTag.__init_from_bytes__(self.failedRemoveSystemStockageTag.to_bytes())
        assert isinstance(createdFailedRemoveSystemStockageTag, FailedRemoveSystemStockageTag)
        assert createdFailedRemoveSystemStockageTag == self.failedRemoveSystemStockageTag

        with self.assertRaises(TypeError):
            FailedRemoveSystemStockageTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemStockageTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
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
            setattr(self.failedRemoveSystemStockageTag, attributeName, newValue)
            assert getattr(self.failedRemoveSystemStockageTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveSystemStockageTag, attributeName, badValue)
            assert getattr(self.failedRemoveSystemStockageTag, attributeName) == newValue

            self.failedRemoveSystemStockageTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRemoveSystemStockageTag, attributeName, newValue)
            self.failedRemoveSystemStockageTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRemoveSystemStockageTag.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
            value = getattr(self.failedRemoveSystemStockageTag, attributeName)
            setattr(self.failedRemoveSystemStockageTag, f"_{attributeName}", badValue)
            assert getattr(self.failedRemoveSystemStockageTag, f"check_{attributeName}_conformity")() == False
            assert self.failedRemoveSystemStockageTag.check_attributes_conformity() == False
            assert self.failedRemoveSystemStockageTag.isConform == False
            assert str(self.failedRemoveSystemStockageTag) == NOT_CONFORM_TEXT

            setattr(self.failedRemoveSystemStockageTag, f"_{attributeName}", value)
            assert getattr(self.failedRemoveSystemStockageTag, f"check_{attributeName}_conformity")() == True
            assert self.failedRemoveSystemStockageTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRemoveSystemStockageTag.set_target_from_instance(source) == True
        assert self.failedRemoveSystemStockageTag.targetId == 55
        assert self.failedRemoveSystemStockageTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemStockageTag.targetClassName == source.className
        assert self.failedRemoveSystemStockageTag.targetClassId == 12
        assert self.failedRemoveSystemStockageTag.targetClassCode == 0x120
        assert self.failedRemoveSystemStockageTag.targetComponentName == source.componentName
        assert self.failedRemoveSystemStockageTag.targetComponentType == source.componentType
        assert self.failedRemoveSystemStockageTag.targetSystemId == source.systemId
        assert self.failedRemoveSystemStockageTag.targetFolderPath == source.folderPath
        assert self.failedRemoveSystemStockageTag.targetFolderName == source.folderName
        assert self.failedRemoveSystemStockageTag.targetFolderSize == source.folderSize
        assert self.failedRemoveSystemStockageTag.targetFolderFileCount == source.folderFileCount
        assert self.failedRemoveSystemStockageTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRemoveSystemStockageTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRemoveSystemStockageTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRemoveSystemStockageTag.set_target_from_instance(badSource) == False
        assert self.failedRemoveSystemStockageTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveSystemStockageTag.set_target_from_instance(source) == False

        self.failedRemoveSystemStockageTag.lock()
        assert self.failedRemoveSystemStockageTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRemoveSystemStockageTag.set_target_from_component(source) == True
        assert self.failedRemoveSystemStockageTag.targetId == 55
        assert self.failedRemoveSystemStockageTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemStockageTag.targetClassName == source.className
        assert self.failedRemoveSystemStockageTag.targetClassId == 12
        assert self.failedRemoveSystemStockageTag.targetClassCode == 0x120
        assert self.failedRemoveSystemStockageTag.targetComponentName == source.componentName
        assert self.failedRemoveSystemStockageTag.targetComponentType == source.componentType
        assert self.failedRemoveSystemStockageTag.targetSystemId == source.systemId
        assert self.failedRemoveSystemStockageTag.targetFolderPath == source.folderPath
        assert self.failedRemoveSystemStockageTag.targetFolderName == source.folderName
        assert self.failedRemoveSystemStockageTag.targetFolderSize == source.folderSize
        assert self.failedRemoveSystemStockageTag.targetFolderFileCount == source.folderFileCount
        assert self.failedRemoveSystemStockageTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRemoveSystemStockageTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRemoveSystemStockageTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRemoveSystemStockageTag.set_target_from_component(badSource) == False
        assert self.failedRemoveSystemStockageTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveSystemStockageTag.set_target_from_component(source) == False

        self.failedRemoveSystemStockageTag.lock()
        assert self.failedRemoveSystemStockageTag.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedRemoveSystemStockageTag.set_target_from_folder(source) == True
        assert self.failedRemoveSystemStockageTag.targetId == 55
        assert self.failedRemoveSystemStockageTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemStockageTag.targetClassName == source.className
        assert self.failedRemoveSystemStockageTag.targetClassId == 12
        assert self.failedRemoveSystemStockageTag.targetClassCode == 0x120
        assert self.failedRemoveSystemStockageTag.targetComponentName == source.componentName
        assert self.failedRemoveSystemStockageTag.targetComponentType == source.componentType
        assert self.failedRemoveSystemStockageTag.targetSystemId == source.systemId
        assert self.failedRemoveSystemStockageTag.targetFolderPath == source.folderPath
        assert self.failedRemoveSystemStockageTag.targetFolderName == source.folderName
        assert self.failedRemoveSystemStockageTag.targetFolderSize == source.folderSize
        assert self.failedRemoveSystemStockageTag.targetFolderFileCount == source.folderFileCount
        assert self.failedRemoveSystemStockageTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRemoveSystemStockageTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRemoveSystemStockageTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRemoveSystemStockageTag.set_target_from_folder(badSource) == False
        assert self.failedRemoveSystemStockageTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveSystemStockageTag.set_target_from_folder(source) == False

        self.failedRemoveSystemStockageTag.lock()
        assert self.failedRemoveSystemStockageTag.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRemoveSystemStockageTag.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.failedRemoveSystemStockageTag.targetTag == "home"
        assert self.failedRemoveSystemStockageTag.tagAction == "removed"
        assert self.failedRemoveSystemStockageTag.targetFolderPath == "data/new"
        assert self.failedRemoveSystemStockageTag.targetFolderName == "new"
        assert self.failedRemoveSystemStockageTag.targetFolderSize == 200
        assert self.failedRemoveSystemStockageTag.targetFolderFileCount == 13
        assert self.failedRemoveSystemStockageTag.targetStockageTotalMemory == 2000
        assert self.failedRemoveSystemStockageTag.targetStockageAvailableMemory == 100
        assert self.failedRemoveSystemStockageTag.targetStockageUsagePercentage == 95.5
        assert self.failedRemoveSystemStockageTag.targetComponentName == "new component"
        assert self.failedRemoveSystemStockageTag.targetComponentType == "soundCard"
        assert self.failedRemoveSystemStockageTag.targetSystemId == 8
        assert self.failedRemoveSystemStockageTag.targetId == 43
        assert self.failedRemoveSystemStockageTag.targetClassUuid == "new-target-uuid"
        assert self.failedRemoveSystemStockageTag.targetClassName == "NewTarget"
        assert self.failedRemoveSystemStockageTag.targetClassId == 11
        assert self.failedRemoveSystemStockageTag.targetClassCode == 257
        assert self.failedRemoveSystemStockageTag.description == "updated"

        assert self.failedRemoveSystemStockageTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveSystemStockageTag.update("not_a_dict") == False
        assert self.failedRemoveSystemStockageTag.update({"readOnly": True}) == True
        assert self.failedRemoveSystemStockageTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRemoveSystemStockageTag.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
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
        assert data["checksum"] == self.failedRemoveSystemStockageTag.checksum
        assert "checksum" not in self.failedRemoveSystemStockageTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRemoveSystemStockageTag(readOnly=False)
        assert target.from_dict(self.failedRemoveSystemStockageTag.to_dict()) == True
        assert target == self.failedRemoveSystemStockageTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRemoveSystemStockageTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRemoveSystemStockageTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRemoveSystemStockageTag)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.failedRemoveSystemStockageTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRemoveSystemStockageTag.uuid == "restored-uuid"
        assert self.failedRemoveSystemStockageTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRemoveSystemStockageTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRemoveSystemStockageTag.checksum
        assert self.failedRemoveSystemStockageTag.restore_identity({}) == False
        assert self.failedRemoveSystemStockageTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRemoveSystemStockageTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRemoveSystemStockageTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRemoveSystemStockageTag.clone()
            assert clone.uuid != self.failedRemoveSystemStockageTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRemoveSystemStockageTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRemoveSystemStockageTag = self.build_failedRemoveSystemStockageTag(readOnly=True)
        assert lockedFailedRemoveSystemStockageTag.unlock() == True
        assert lockedFailedRemoveSystemStockageTag.instanceVersion == 2
        assert lockedFailedRemoveSystemStockageTag.unlock() == False
        assert lockedFailedRemoveSystemStockageTag.instanceVersion == 2
