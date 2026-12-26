"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedUpdateSystemStockageTags import *

class Test_failedUpdateSystemStockageTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageTags

            attribute:
                failedUpdateSystemStockageTags: class to test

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

    def build_failedUpdateSystemStockageTags(self, readOnly: bool = False):
        return FailedUpdateSystemStockageTags(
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
            eventType="failedUpdateSystemStockageTags",
            event="failed update system stockage tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageTags",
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
            self.failedUpdateSystemStockageTags = self.build_failedUpdateSystemStockageTags()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemStockageTags, FailedUpdateSystemStockageTags)
        assert isinstance(self.failedUpdateSystemStockageTags, SystemStockageTagsError)
        assert isinstance(self.failedUpdateSystemStockageTags, SystemStockageError)
        assert isinstance(self.failedUpdateSystemStockageTags, SystemStockageEvent)
        assert isinstance(self.failedUpdateSystemStockageTags, FailedUpdateFolderTags)
        assert isinstance(self.failedUpdateSystemStockageTags, FolderTagsError)
        assert isinstance(self.failedUpdateSystemStockageTags, FolderError)
        assert isinstance(self.failedUpdateSystemStockageTags, FolderEvent)
        assert isinstance(self.failedUpdateSystemStockageTags, FailedUpdateSystemComponentTags)
        assert isinstance(self.failedUpdateSystemStockageTags, SystemComponentTagsError)
        assert isinstance(self.failedUpdateSystemStockageTags, SystemComponentError)
        assert isinstance(self.failedUpdateSystemStockageTags, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemStockageTags, ClassTagsError)
        assert isinstance(self.failedUpdateSystemStockageTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateSystemStockageTags, ClassError)
        assert isinstance(self.failedUpdateSystemStockageTags, ClassEvent)
        assert isinstance(self.failedUpdateSystemStockageTags, Error)
        assert isinstance(self.failedUpdateSystemStockageTags, Event)
        assert isinstance(self.failedUpdateSystemStockageTags, MainClass)
        assert isinstance(self.failedUpdateSystemStockageTags, Exception)

        assert self.failedUpdateSystemStockageTags.id == 1
        assert self.failedUpdateSystemStockageTags.targetTag == "office"
        assert self.failedUpdateSystemStockageTags.tagAction == "added"
        assert self.failedUpdateSystemStockageTags.targetFolderPath == "data/disk"
        assert self.failedUpdateSystemStockageTags.targetFolderName == "disk"
        assert self.failedUpdateSystemStockageTags.targetFolderSize == 100
        assert self.failedUpdateSystemStockageTags.targetFolderFileCount == 12
        assert self.failedUpdateSystemStockageTags.targetStockageTotalMemory == 1000
        assert self.failedUpdateSystemStockageTags.targetStockageAvailableMemory == 750
        assert self.failedUpdateSystemStockageTags.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateSystemStockageTags.targetComponentName == "test component"
        assert self.failedUpdateSystemStockageTags.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemStockageTags.targetSystemId == 7
        assert self.failedUpdateSystemStockageTags.targetId == 42
        assert self.failedUpdateSystemStockageTags.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemStockageTags.targetClassName == "TestTarget"
        assert self.failedUpdateSystemStockageTags.targetClassId == 10
        assert self.failedUpdateSystemStockageTags.targetClassCode == 256
        assert self.failedUpdateSystemStockageTags.eventType == "failedUpdateSystemStockageTags"
        assert self.failedUpdateSystemStockageTags.event == "failed update system stockage tags"
        assert self.failedUpdateSystemStockageTags.classType == "FailedUpdateSystemStockageTags"
        assert self.failedUpdateSystemStockageTags.className == "FailedUpdateSystemStockageTags"
        assert self.failedUpdateSystemStockageTags.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemStockageTags = FailedUpdateSystemStockageTags()
        assert defaultFailedUpdateSystemStockageTags.id == 0
        assert defaultFailedUpdateSystemStockageTags.readOnly == True
        assert defaultFailedUpdateSystemStockageTags.targetTag == ""
        assert defaultFailedUpdateSystemStockageTags.tagAction == "update"
        assert defaultFailedUpdateSystemStockageTags.targetFolderPath == ""
        assert defaultFailedUpdateSystemStockageTags.targetFolderName == ""
        assert defaultFailedUpdateSystemStockageTags.targetFolderSize == -1
        assert defaultFailedUpdateSystemStockageTags.targetFolderFileCount == -1
        assert defaultFailedUpdateSystemStockageTags.targetStockageTotalMemory == -1
        assert defaultFailedUpdateSystemStockageTags.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateSystemStockageTags.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateSystemStockageTags.targetComponentName == ""
        assert defaultFailedUpdateSystemStockageTags.targetComponentType == ""
        assert defaultFailedUpdateSystemStockageTags.targetSystemId == 0
        assert defaultFailedUpdateSystemStockageTags.targetId == 0
        assert defaultFailedUpdateSystemStockageTags.targetClassUuid == ""
        assert defaultFailedUpdateSystemStockageTags.targetClassName == ""
        assert defaultFailedUpdateSystemStockageTags.targetClassId == 0
        assert defaultFailedUpdateSystemStockageTags.targetClassCode == 0
        assert defaultFailedUpdateSystemStockageTags.eventType == "systemStockageTagsError"
        assert defaultFailedUpdateSystemStockageTags.event == "failed update system stockage tags"
        assert defaultFailedUpdateSystemStockageTags.eventCode == 500
        assert defaultFailedUpdateSystemStockageTags.eventLevel == 2
        assert defaultFailedUpdateSystemStockageTags.classType == "FailedUpdateSystemStockageTags"
        assert defaultFailedUpdateSystemStockageTags.className == "FailedUpdateSystemStockageTags"
        assert defaultFailedUpdateSystemStockageTags.isConform == True

        with self.assertRaises(FailedUpdateSystemStockageTags):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(SystemStockageTagsError):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(FailedUpdateFolderTags):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(FolderTagsError):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(FailedUpdateSystemComponentTags):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(ClassTagsError):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemStockageTags
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemStockageTags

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
                FailedUpdateSystemStockageTags(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemStockageTags.to_dict()
        createdFailedUpdateSystemStockageTags = FailedUpdateSystemStockageTags.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemStockageTags, FailedUpdateSystemStockageTags)
        assert createdFailedUpdateSystemStockageTags == self.failedUpdateSystemStockageTags
        assert createdFailedUpdateSystemStockageTags.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageTags.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemStockageTags = FailedUpdateSystemStockageTags.__init_from_json__(self.failedUpdateSystemStockageTags.to_json())
        assert isinstance(createdFailedUpdateSystemStockageTags, FailedUpdateSystemStockageTags)
        assert createdFailedUpdateSystemStockageTags == self.failedUpdateSystemStockageTags

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageTags.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemStockageTags = FailedUpdateSystemStockageTags.__init_from_bytes__(self.failedUpdateSystemStockageTags.to_bytes())
        assert isinstance(createdFailedUpdateSystemStockageTags, FailedUpdateSystemStockageTags)
        assert createdFailedUpdateSystemStockageTags == self.failedUpdateSystemStockageTags

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageTags.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemStockageTags, attributeName, newValue)
            assert getattr(self.failedUpdateSystemStockageTags, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemStockageTags, attributeName, badValue)
            assert getattr(self.failedUpdateSystemStockageTags, attributeName) == newValue

            self.failedUpdateSystemStockageTags.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockageTags, attributeName, newValue)
            self.failedUpdateSystemStockageTags.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemStockageTags.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemStockageTags, attributeName)
            setattr(self.failedUpdateSystemStockageTags, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemStockageTags, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemStockageTags.check_attributes_conformity() == False
            assert self.failedUpdateSystemStockageTags.isConform == False
            assert str(self.failedUpdateSystemStockageTags) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemStockageTags, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemStockageTags, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemStockageTags.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageTags.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageTags.targetId == 55
        assert self.failedUpdateSystemStockageTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageTags.targetClassName == source.className
        assert self.failedUpdateSystemStockageTags.targetClassId == 12
        assert self.failedUpdateSystemStockageTags.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageTags.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageTags.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageTags.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageTags.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageTags.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageTags.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageTags.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageTags.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageTags.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageTags.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageTags.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemStockageTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageTags.set_target_from_instance(source) == False

        self.failedUpdateSystemStockageTags.lock()
        assert self.failedUpdateSystemStockageTags.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageTags.set_target_from_component(source) == True
        assert self.failedUpdateSystemStockageTags.targetId == 55
        assert self.failedUpdateSystemStockageTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageTags.targetClassName == source.className
        assert self.failedUpdateSystemStockageTags.targetClassId == 12
        assert self.failedUpdateSystemStockageTags.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageTags.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageTags.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageTags.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageTags.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageTags.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageTags.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageTags.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageTags.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageTags.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageTags.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageTags.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemStockageTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageTags.set_target_from_component(source) == False

        self.failedUpdateSystemStockageTags.lock()
        assert self.failedUpdateSystemStockageTags.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageTags.set_target_from_folder(source) == True
        assert self.failedUpdateSystemStockageTags.targetId == 55
        assert self.failedUpdateSystemStockageTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageTags.targetClassName == source.className
        assert self.failedUpdateSystemStockageTags.targetClassId == 12
        assert self.failedUpdateSystemStockageTags.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageTags.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageTags.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageTags.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageTags.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageTags.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageTags.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageTags.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageTags.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageTags.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageTags.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageTags.set_target_from_folder(badSource) == False
        assert self.failedUpdateSystemStockageTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageTags.set_target_from_folder(source) == False

        self.failedUpdateSystemStockageTags.lock()
        assert self.failedUpdateSystemStockageTags.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemStockageTags.update({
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
        assert self.failedUpdateSystemStockageTags.targetTag == "home"
        assert self.failedUpdateSystemStockageTags.tagAction == "removed"
        assert self.failedUpdateSystemStockageTags.targetFolderPath == "data/new"
        assert self.failedUpdateSystemStockageTags.targetFolderName == "new"
        assert self.failedUpdateSystemStockageTags.targetFolderSize == 200
        assert self.failedUpdateSystemStockageTags.targetFolderFileCount == 13
        assert self.failedUpdateSystemStockageTags.targetStockageTotalMemory == 2000
        assert self.failedUpdateSystemStockageTags.targetStockageAvailableMemory == 100
        assert self.failedUpdateSystemStockageTags.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateSystemStockageTags.targetComponentName == "new component"
        assert self.failedUpdateSystemStockageTags.targetComponentType == "soundCard"
        assert self.failedUpdateSystemStockageTags.targetSystemId == 8
        assert self.failedUpdateSystemStockageTags.targetId == 43
        assert self.failedUpdateSystemStockageTags.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemStockageTags.targetClassName == "NewTarget"
        assert self.failedUpdateSystemStockageTags.targetClassId == 11
        assert self.failedUpdateSystemStockageTags.targetClassCode == 257
        assert self.failedUpdateSystemStockageTags.description == "updated"

        assert self.failedUpdateSystemStockageTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemStockageTags.update("not_a_dict") == False
        assert self.failedUpdateSystemStockageTags.update({"readOnly": True}) == True
        assert self.failedUpdateSystemStockageTags.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemStockageTags.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemStockageTags.checksum
        assert "checksum" not in self.failedUpdateSystemStockageTags.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemStockageTags(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemStockageTags.to_dict()) == True
        assert target == self.failedUpdateSystemStockageTags

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemStockageTags.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemStockageTags.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemStockageTags)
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
        assert self.failedUpdateSystemStockageTags.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemStockageTags.uuid == "restored-uuid"
        assert self.failedUpdateSystemStockageTags.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemStockageTags.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemStockageTags.checksum
        assert self.failedUpdateSystemStockageTags.restore_identity({}) == False
        assert self.failedUpdateSystemStockageTags.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemStockageTags.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemStockageTags.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemStockageTags.clone()
            assert clone.uuid != self.failedUpdateSystemStockageTags.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemStockageTags.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemStockageTags = self.build_failedUpdateSystemStockageTags(readOnly=True)
        assert lockedFailedUpdateSystemStockageTags.unlock() == True
        assert lockedFailedUpdateSystemStockageTags.instanceVersion == 2
        assert lockedFailedUpdateSystemStockageTags.unlock() == False
        assert lockedFailedUpdateSystemStockageTags.instanceVersion == 2
