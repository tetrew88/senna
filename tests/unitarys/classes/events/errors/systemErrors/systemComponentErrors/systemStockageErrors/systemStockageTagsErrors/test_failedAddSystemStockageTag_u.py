"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedAddSystemStockageTag import *

class Test_failedAddSystemStockageTag_u(unittest.TestCase):
    """
        testing class of the FailedAddSystemStockageTag

            attribute:
                failedAddSystemStockageTag: class to test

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

    def build_failedAddSystemStockageTag(self, readOnly: bool = False):
        return FailedAddSystemStockageTag(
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
            eventType="failedAddSystemStockageTag",
            event="failed add system stockage tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemStockageTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemStockageTag",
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
            self.failedAddSystemStockageTag = self.build_failedAddSystemStockageTag()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedAddSystemStockageTag, FailedAddSystemStockageTag)
        assert isinstance(self.failedAddSystemStockageTag, SystemStockageTagsError)
        assert isinstance(self.failedAddSystemStockageTag, SystemStockageError)
        assert isinstance(self.failedAddSystemStockageTag, SystemStockageEvent)
        assert isinstance(self.failedAddSystemStockageTag, FailedAddFolderTag)
        assert isinstance(self.failedAddSystemStockageTag, FolderTagsError)
        assert isinstance(self.failedAddSystemStockageTag, FolderError)
        assert isinstance(self.failedAddSystemStockageTag, FolderEvent)
        assert isinstance(self.failedAddSystemStockageTag, FailedAddSystemComponentTag)
        assert isinstance(self.failedAddSystemStockageTag, SystemComponentTagsError)
        assert isinstance(self.failedAddSystemStockageTag, SystemComponentError)
        assert isinstance(self.failedAddSystemStockageTag, SystemComponentEvent)
        assert isinstance(self.failedAddSystemStockageTag, ClassTagsError)
        assert isinstance(self.failedAddSystemStockageTag, ClassTagsEvent)
        assert isinstance(self.failedAddSystemStockageTag, ClassError)
        assert isinstance(self.failedAddSystemStockageTag, ClassEvent)
        assert isinstance(self.failedAddSystemStockageTag, Error)
        assert isinstance(self.failedAddSystemStockageTag, Event)
        assert isinstance(self.failedAddSystemStockageTag, MainClass)
        assert isinstance(self.failedAddSystemStockageTag, Exception)

        assert self.failedAddSystemStockageTag.id == 1
        assert self.failedAddSystemStockageTag.targetTag == "office"
        assert self.failedAddSystemStockageTag.tagAction == "added"
        assert self.failedAddSystemStockageTag.targetFolderPath == "data/disk"
        assert self.failedAddSystemStockageTag.targetFolderName == "disk"
        assert self.failedAddSystemStockageTag.targetFolderSize == 100
        assert self.failedAddSystemStockageTag.targetFolderFileCount == 12
        assert self.failedAddSystemStockageTag.targetStockageTotalMemory == 1000
        assert self.failedAddSystemStockageTag.targetStockageAvailableMemory == 750
        assert self.failedAddSystemStockageTag.targetStockageUsagePercentage == 25.0
        assert self.failedAddSystemStockageTag.targetComponentName == "test component"
        assert self.failedAddSystemStockageTag.targetComponentType == "graphicCard"
        assert self.failedAddSystemStockageTag.targetSystemId == 7
        assert self.failedAddSystemStockageTag.targetId == 42
        assert self.failedAddSystemStockageTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedAddSystemStockageTag.targetClassName == "TestTarget"
        assert self.failedAddSystemStockageTag.targetClassId == 10
        assert self.failedAddSystemStockageTag.targetClassCode == 256
        assert self.failedAddSystemStockageTag.eventType == "failedAddSystemStockageTag"
        assert self.failedAddSystemStockageTag.event == "failed add system stockage tag"
        assert self.failedAddSystemStockageTag.classType == "FailedAddSystemStockageTag"
        assert self.failedAddSystemStockageTag.className == "FailedAddSystemStockageTag"
        assert self.failedAddSystemStockageTag.isConform == True

    def test_creation(self):
        defaultFailedAddSystemStockageTag = FailedAddSystemStockageTag()
        assert defaultFailedAddSystemStockageTag.id == 0
        assert defaultFailedAddSystemStockageTag.readOnly == True
        assert defaultFailedAddSystemStockageTag.targetTag == ""
        assert defaultFailedAddSystemStockageTag.tagAction == "add"
        assert defaultFailedAddSystemStockageTag.targetFolderPath == ""
        assert defaultFailedAddSystemStockageTag.targetFolderName == ""
        assert defaultFailedAddSystemStockageTag.targetFolderSize == -1
        assert defaultFailedAddSystemStockageTag.targetFolderFileCount == -1
        assert defaultFailedAddSystemStockageTag.targetStockageTotalMemory == -1
        assert defaultFailedAddSystemStockageTag.targetStockageAvailableMemory == -1
        assert defaultFailedAddSystemStockageTag.targetStockageUsagePercentage == -1.0
        assert defaultFailedAddSystemStockageTag.targetComponentName == ""
        assert defaultFailedAddSystemStockageTag.targetComponentType == ""
        assert defaultFailedAddSystemStockageTag.targetSystemId == 0
        assert defaultFailedAddSystemStockageTag.targetId == 0
        assert defaultFailedAddSystemStockageTag.targetClassUuid == ""
        assert defaultFailedAddSystemStockageTag.targetClassName == ""
        assert defaultFailedAddSystemStockageTag.targetClassId == 0
        assert defaultFailedAddSystemStockageTag.targetClassCode == 0
        assert defaultFailedAddSystemStockageTag.eventType == "systemStockageTagsError"
        assert defaultFailedAddSystemStockageTag.event == "failed add system stockage tag"
        assert defaultFailedAddSystemStockageTag.eventCode == 500
        assert defaultFailedAddSystemStockageTag.eventLevel == 2
        assert defaultFailedAddSystemStockageTag.classType == "FailedAddSystemStockageTag"
        assert defaultFailedAddSystemStockageTag.className == "FailedAddSystemStockageTag"
        assert defaultFailedAddSystemStockageTag.isConform == True

        with self.assertRaises(FailedAddSystemStockageTag):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(SystemStockageTagsError):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(SystemStockageError):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(FailedAddFolderTag):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(FolderTagsError):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(FolderError):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(FolderEvent):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(FailedAddSystemComponentTag):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(ClassError):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(Error):
            raise defaultFailedAddSystemStockageTag
        with self.assertRaises(Event):
            raise defaultFailedAddSystemStockageTag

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
                FailedAddSystemStockageTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedAddSystemStockageTag.to_dict()
        createdFailedAddSystemStockageTag = FailedAddSystemStockageTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedAddSystemStockageTag, FailedAddSystemStockageTag)
        assert createdFailedAddSystemStockageTag == self.failedAddSystemStockageTag
        assert createdFailedAddSystemStockageTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedAddSystemStockageTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemStockageTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedAddSystemStockageTag = FailedAddSystemStockageTag.__init_from_json__(self.failedAddSystemStockageTag.to_json())
        assert isinstance(createdFailedAddSystemStockageTag, FailedAddSystemStockageTag)
        assert createdFailedAddSystemStockageTag == self.failedAddSystemStockageTag

        with self.assertRaises(TypeError):
            FailedAddSystemStockageTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemStockageTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedAddSystemStockageTag = FailedAddSystemStockageTag.__init_from_bytes__(self.failedAddSystemStockageTag.to_bytes())
        assert isinstance(createdFailedAddSystemStockageTag, FailedAddSystemStockageTag)
        assert createdFailedAddSystemStockageTag == self.failedAddSystemStockageTag

        with self.assertRaises(TypeError):
            FailedAddSystemStockageTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemStockageTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedAddSystemStockageTag, attributeName, newValue)
            assert getattr(self.failedAddSystemStockageTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddSystemStockageTag, attributeName, badValue)
            assert getattr(self.failedAddSystemStockageTag, attributeName) == newValue

            self.failedAddSystemStockageTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedAddSystemStockageTag, attributeName, newValue)
            self.failedAddSystemStockageTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedAddSystemStockageTag.check_attributes_conformity() == True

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
            value = getattr(self.failedAddSystemStockageTag, attributeName)
            setattr(self.failedAddSystemStockageTag, f"_{attributeName}", badValue)
            assert getattr(self.failedAddSystemStockageTag, f"check_{attributeName}_conformity")() == False
            assert self.failedAddSystemStockageTag.check_attributes_conformity() == False
            assert self.failedAddSystemStockageTag.isConform == False
            assert str(self.failedAddSystemStockageTag) == NOT_CONFORM_TEXT

            setattr(self.failedAddSystemStockageTag, f"_{attributeName}", value)
            assert getattr(self.failedAddSystemStockageTag, f"check_{attributeName}_conformity")() == True
            assert self.failedAddSystemStockageTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedAddSystemStockageTag.set_target_from_instance(source) == True
        assert self.failedAddSystemStockageTag.targetId == 55
        assert self.failedAddSystemStockageTag.targetClassUuid == source.uuid
        assert self.failedAddSystemStockageTag.targetClassName == source.className
        assert self.failedAddSystemStockageTag.targetClassId == 12
        assert self.failedAddSystemStockageTag.targetClassCode == 0x120
        assert self.failedAddSystemStockageTag.targetComponentName == source.componentName
        assert self.failedAddSystemStockageTag.targetComponentType == source.componentType
        assert self.failedAddSystemStockageTag.targetSystemId == source.systemId
        assert self.failedAddSystemStockageTag.targetFolderPath == source.folderPath
        assert self.failedAddSystemStockageTag.targetFolderName == source.folderName
        assert self.failedAddSystemStockageTag.targetFolderSize == source.folderSize
        assert self.failedAddSystemStockageTag.targetFolderFileCount == source.folderFileCount
        assert self.failedAddSystemStockageTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedAddSystemStockageTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedAddSystemStockageTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedAddSystemStockageTag.set_target_from_instance(badSource) == False
        assert self.failedAddSystemStockageTag.targetId == 55

        source._componentName = 123
        assert self.failedAddSystemStockageTag.set_target_from_instance(source) == False

        self.failedAddSystemStockageTag.lock()
        assert self.failedAddSystemStockageTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedAddSystemStockageTag.set_target_from_component(source) == True
        assert self.failedAddSystemStockageTag.targetId == 55
        assert self.failedAddSystemStockageTag.targetClassUuid == source.uuid
        assert self.failedAddSystemStockageTag.targetClassName == source.className
        assert self.failedAddSystemStockageTag.targetClassId == 12
        assert self.failedAddSystemStockageTag.targetClassCode == 0x120
        assert self.failedAddSystemStockageTag.targetComponentName == source.componentName
        assert self.failedAddSystemStockageTag.targetComponentType == source.componentType
        assert self.failedAddSystemStockageTag.targetSystemId == source.systemId
        assert self.failedAddSystemStockageTag.targetFolderPath == source.folderPath
        assert self.failedAddSystemStockageTag.targetFolderName == source.folderName
        assert self.failedAddSystemStockageTag.targetFolderSize == source.folderSize
        assert self.failedAddSystemStockageTag.targetFolderFileCount == source.folderFileCount
        assert self.failedAddSystemStockageTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedAddSystemStockageTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedAddSystemStockageTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedAddSystemStockageTag.set_target_from_component(badSource) == False
        assert self.failedAddSystemStockageTag.targetId == 55

        source._componentName = 123
        assert self.failedAddSystemStockageTag.set_target_from_component(source) == False

        self.failedAddSystemStockageTag.lock()
        assert self.failedAddSystemStockageTag.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedAddSystemStockageTag.set_target_from_folder(source) == True
        assert self.failedAddSystemStockageTag.targetId == 55
        assert self.failedAddSystemStockageTag.targetClassUuid == source.uuid
        assert self.failedAddSystemStockageTag.targetClassName == source.className
        assert self.failedAddSystemStockageTag.targetClassId == 12
        assert self.failedAddSystemStockageTag.targetClassCode == 0x120
        assert self.failedAddSystemStockageTag.targetComponentName == source.componentName
        assert self.failedAddSystemStockageTag.targetComponentType == source.componentType
        assert self.failedAddSystemStockageTag.targetSystemId == source.systemId
        assert self.failedAddSystemStockageTag.targetFolderPath == source.folderPath
        assert self.failedAddSystemStockageTag.targetFolderName == source.folderName
        assert self.failedAddSystemStockageTag.targetFolderSize == source.folderSize
        assert self.failedAddSystemStockageTag.targetFolderFileCount == source.folderFileCount
        assert self.failedAddSystemStockageTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedAddSystemStockageTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedAddSystemStockageTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedAddSystemStockageTag.set_target_from_folder(badSource) == False
        assert self.failedAddSystemStockageTag.targetId == 55

        source._componentName = 123
        assert self.failedAddSystemStockageTag.set_target_from_folder(source) == False

        self.failedAddSystemStockageTag.lock()
        assert self.failedAddSystemStockageTag.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedAddSystemStockageTag.update({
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
        assert self.failedAddSystemStockageTag.targetTag == "home"
        assert self.failedAddSystemStockageTag.tagAction == "removed"
        assert self.failedAddSystemStockageTag.targetFolderPath == "data/new"
        assert self.failedAddSystemStockageTag.targetFolderName == "new"
        assert self.failedAddSystemStockageTag.targetFolderSize == 200
        assert self.failedAddSystemStockageTag.targetFolderFileCount == 13
        assert self.failedAddSystemStockageTag.targetStockageTotalMemory == 2000
        assert self.failedAddSystemStockageTag.targetStockageAvailableMemory == 100
        assert self.failedAddSystemStockageTag.targetStockageUsagePercentage == 95.5
        assert self.failedAddSystemStockageTag.targetComponentName == "new component"
        assert self.failedAddSystemStockageTag.targetComponentType == "soundCard"
        assert self.failedAddSystemStockageTag.targetSystemId == 8
        assert self.failedAddSystemStockageTag.targetId == 43
        assert self.failedAddSystemStockageTag.targetClassUuid == "new-target-uuid"
        assert self.failedAddSystemStockageTag.targetClassName == "NewTarget"
        assert self.failedAddSystemStockageTag.targetClassId == 11
        assert self.failedAddSystemStockageTag.targetClassCode == 257
        assert self.failedAddSystemStockageTag.description == "updated"

        assert self.failedAddSystemStockageTag.update({"unknownKey": 1}) == False
        assert self.failedAddSystemStockageTag.update("not_a_dict") == False
        assert self.failedAddSystemStockageTag.update({"readOnly": True}) == True
        assert self.failedAddSystemStockageTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedAddSystemStockageTag.to_dict()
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
        assert data["checksum"] == self.failedAddSystemStockageTag.checksum
        assert "checksum" not in self.failedAddSystemStockageTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedAddSystemStockageTag(readOnly=False)
        assert target.from_dict(self.failedAddSystemStockageTag.to_dict()) == True
        assert target == self.failedAddSystemStockageTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedAddSystemStockageTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedAddSystemStockageTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedAddSystemStockageTag)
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
        assert self.failedAddSystemStockageTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedAddSystemStockageTag.uuid == "restored-uuid"
        assert self.failedAddSystemStockageTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedAddSystemStockageTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedAddSystemStockageTag.checksum
        assert self.failedAddSystemStockageTag.restore_identity({}) == False
        assert self.failedAddSystemStockageTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedAddSystemStockageTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedAddSystemStockageTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedAddSystemStockageTag.clone()
            assert clone.uuid != self.failedAddSystemStockageTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedAddSystemStockageTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedAddSystemStockageTag = self.build_failedAddSystemStockageTag(readOnly=True)
        assert lockedFailedAddSystemStockageTag.unlock() == True
        assert lockedFailedAddSystemStockageTag.instanceVersion == 2
        assert lockedFailedAddSystemStockageTag.unlock() == False
        assert lockedFailedAddSystemStockageTag.instanceVersion == 2
