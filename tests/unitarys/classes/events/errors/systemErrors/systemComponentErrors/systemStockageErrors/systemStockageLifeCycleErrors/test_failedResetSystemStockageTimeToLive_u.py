"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedResetSystemStockageTimeToLive import *

class Test_failedResetSystemStockageTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetSystemStockageTimeToLive

            attribute:
                failedResetSystemStockageTimeToLive: class to test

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

    def build_failedResetSystemStockageTimeToLive(self, readOnly: bool = False):
        return FailedResetSystemStockageTimeToLive(
            id=1,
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
            eventType="failedResetSystemStockageTimeToLive",
            event="failed reset system stockage time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetSystemStockageTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetSystemStockageTimeToLive",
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
            self.failedResetSystemStockageTimeToLive = self.build_failedResetSystemStockageTimeToLive()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedResetSystemStockageTimeToLive, FailedResetSystemStockageTimeToLive)
        assert isinstance(self.failedResetSystemStockageTimeToLive, SystemStockageLifeCycleError)
        assert isinstance(self.failedResetSystemStockageTimeToLive, SystemStockageError)
        assert isinstance(self.failedResetSystemStockageTimeToLive, SystemStockageEvent)
        assert isinstance(self.failedResetSystemStockageTimeToLive, FailedResetFolderTimeToLive)
        assert isinstance(self.failedResetSystemStockageTimeToLive, FolderLifeCycleError)
        assert isinstance(self.failedResetSystemStockageTimeToLive, FolderError)
        assert isinstance(self.failedResetSystemStockageTimeToLive, FolderEvent)
        assert isinstance(self.failedResetSystemStockageTimeToLive, FailedResetSystemComponentTimeToLive)
        assert isinstance(self.failedResetSystemStockageTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedResetSystemStockageTimeToLive, SystemComponentError)
        assert isinstance(self.failedResetSystemStockageTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedResetSystemStockageTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetSystemStockageTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetSystemStockageTimeToLive, ClassError)
        assert isinstance(self.failedResetSystemStockageTimeToLive, ClassEvent)
        assert isinstance(self.failedResetSystemStockageTimeToLive, Error)
        assert isinstance(self.failedResetSystemStockageTimeToLive, Event)
        assert isinstance(self.failedResetSystemStockageTimeToLive, MainClass)
        assert isinstance(self.failedResetSystemStockageTimeToLive, Exception)

        assert self.failedResetSystemStockageTimeToLive.id == 1
        assert self.failedResetSystemStockageTimeToLive.targetFolderPath == "data/disk"
        assert self.failedResetSystemStockageTimeToLive.targetFolderName == "disk"
        assert self.failedResetSystemStockageTimeToLive.targetFolderSize == 100
        assert self.failedResetSystemStockageTimeToLive.targetFolderFileCount == 12
        assert self.failedResetSystemStockageTimeToLive.targetStockageTotalMemory == 1000
        assert self.failedResetSystemStockageTimeToLive.targetStockageAvailableMemory == 750
        assert self.failedResetSystemStockageTimeToLive.targetStockageUsagePercentage == 25.0
        assert self.failedResetSystemStockageTimeToLive.targetComponentName == "test component"
        assert self.failedResetSystemStockageTimeToLive.targetComponentType == "graphicCard"
        assert self.failedResetSystemStockageTimeToLive.targetSystemId == 7
        assert self.failedResetSystemStockageTimeToLive.targetId == 42
        assert self.failedResetSystemStockageTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedResetSystemStockageTimeToLive.targetClassName == "TestTarget"
        assert self.failedResetSystemStockageTimeToLive.targetClassId == 10
        assert self.failedResetSystemStockageTimeToLive.targetClassCode == 256
        assert self.failedResetSystemStockageTimeToLive.eventType == "failedResetSystemStockageTimeToLive"
        assert self.failedResetSystemStockageTimeToLive.event == "failed reset system stockage time to live"
        assert self.failedResetSystemStockageTimeToLive.classType == "FailedResetSystemStockageTimeToLive"
        assert self.failedResetSystemStockageTimeToLive.className == "FailedResetSystemStockageTimeToLive"
        assert self.failedResetSystemStockageTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedResetSystemStockageTimeToLive = FailedResetSystemStockageTimeToLive()
        assert defaultFailedResetSystemStockageTimeToLive.id == 0
        assert defaultFailedResetSystemStockageTimeToLive.readOnly == True
        assert defaultFailedResetSystemStockageTimeToLive.targetFolderPath == ""
        assert defaultFailedResetSystemStockageTimeToLive.targetFolderName == ""
        assert defaultFailedResetSystemStockageTimeToLive.targetFolderSize == -1
        assert defaultFailedResetSystemStockageTimeToLive.targetFolderFileCount == -1
        assert defaultFailedResetSystemStockageTimeToLive.targetStockageTotalMemory == -1
        assert defaultFailedResetSystemStockageTimeToLive.targetStockageAvailableMemory == -1
        assert defaultFailedResetSystemStockageTimeToLive.targetStockageUsagePercentage == -1.0
        assert defaultFailedResetSystemStockageTimeToLive.targetComponentName == ""
        assert defaultFailedResetSystemStockageTimeToLive.targetComponentType == ""
        assert defaultFailedResetSystemStockageTimeToLive.targetSystemId == 0
        assert defaultFailedResetSystemStockageTimeToLive.targetId == 0
        assert defaultFailedResetSystemStockageTimeToLive.targetClassUuid == ""
        assert defaultFailedResetSystemStockageTimeToLive.targetClassName == ""
        assert defaultFailedResetSystemStockageTimeToLive.targetClassId == 0
        assert defaultFailedResetSystemStockageTimeToLive.targetClassCode == 0
        assert defaultFailedResetSystemStockageTimeToLive.eventType == "systemStockageLifeCycleError"
        assert defaultFailedResetSystemStockageTimeToLive.event == "failed reset system stockage time to live"
        assert defaultFailedResetSystemStockageTimeToLive.eventCode == 500
        assert defaultFailedResetSystemStockageTimeToLive.eventLevel == 2
        assert defaultFailedResetSystemStockageTimeToLive.classType == "FailedResetSystemStockageTimeToLive"
        assert defaultFailedResetSystemStockageTimeToLive.className == "FailedResetSystemStockageTimeToLive"
        assert defaultFailedResetSystemStockageTimeToLive.isConform == True

        with self.assertRaises(FailedResetSystemStockageTimeToLive):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(SystemStockageError):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(FailedResetFolderTimeToLive):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(FolderError):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(FolderEvent):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(FailedResetSystemComponentTimeToLive):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedResetSystemStockageTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedResetSystemStockageTimeToLive

        for attributeName, badValue in [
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
                FailedResetSystemStockageTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedResetSystemStockageTimeToLive.to_dict()
        createdFailedResetSystemStockageTimeToLive = FailedResetSystemStockageTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedResetSystemStockageTimeToLive, FailedResetSystemStockageTimeToLive)
        assert createdFailedResetSystemStockageTimeToLive == self.failedResetSystemStockageTimeToLive
        assert createdFailedResetSystemStockageTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedResetSystemStockageTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemStockageTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedResetSystemStockageTimeToLive = FailedResetSystemStockageTimeToLive.__init_from_json__(self.failedResetSystemStockageTimeToLive.to_json())
        assert isinstance(createdFailedResetSystemStockageTimeToLive, FailedResetSystemStockageTimeToLive)
        assert createdFailedResetSystemStockageTimeToLive == self.failedResetSystemStockageTimeToLive

        with self.assertRaises(TypeError):
            FailedResetSystemStockageTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemStockageTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedResetSystemStockageTimeToLive = FailedResetSystemStockageTimeToLive.__init_from_bytes__(self.failedResetSystemStockageTimeToLive.to_bytes())
        assert isinstance(createdFailedResetSystemStockageTimeToLive, FailedResetSystemStockageTimeToLive)
        assert createdFailedResetSystemStockageTimeToLive == self.failedResetSystemStockageTimeToLive

        with self.assertRaises(TypeError):
            FailedResetSystemStockageTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemStockageTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.failedResetSystemStockageTimeToLive, attributeName, newValue)
            assert getattr(self.failedResetSystemStockageTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetSystemStockageTimeToLive, attributeName, badValue)
            assert getattr(self.failedResetSystemStockageTimeToLive, attributeName) == newValue

            self.failedResetSystemStockageTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedResetSystemStockageTimeToLive, attributeName, newValue)
            self.failedResetSystemStockageTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedResetSystemStockageTimeToLive.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.failedResetSystemStockageTimeToLive, attributeName)
            setattr(self.failedResetSystemStockageTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedResetSystemStockageTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedResetSystemStockageTimeToLive.check_attributes_conformity() == False
            assert self.failedResetSystemStockageTimeToLive.isConform == False
            assert str(self.failedResetSystemStockageTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedResetSystemStockageTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedResetSystemStockageTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedResetSystemStockageTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedResetSystemStockageTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetSystemStockageTimeToLive.targetId == 55
        assert self.failedResetSystemStockageTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemStockageTimeToLive.targetClassName == source.className
        assert self.failedResetSystemStockageTimeToLive.targetClassId == 12
        assert self.failedResetSystemStockageTimeToLive.targetClassCode == 0x120
        assert self.failedResetSystemStockageTimeToLive.targetComponentName == source.componentName
        assert self.failedResetSystemStockageTimeToLive.targetComponentType == source.componentType
        assert self.failedResetSystemStockageTimeToLive.targetSystemId == source.systemId
        assert self.failedResetSystemStockageTimeToLive.targetFolderPath == source.folderPath
        assert self.failedResetSystemStockageTimeToLive.targetFolderName == source.folderName
        assert self.failedResetSystemStockageTimeToLive.targetFolderSize == source.folderSize
        assert self.failedResetSystemStockageTimeToLive.targetFolderFileCount == source.folderFileCount
        assert self.failedResetSystemStockageTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedResetSystemStockageTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedResetSystemStockageTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedResetSystemStockageTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedResetSystemStockageTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetSystemStockageTimeToLive.set_target_from_instance(source) == False

        self.failedResetSystemStockageTimeToLive.lock()
        assert self.failedResetSystemStockageTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedResetSystemStockageTimeToLive.set_target_from_component(source) == True
        assert self.failedResetSystemStockageTimeToLive.targetId == 55
        assert self.failedResetSystemStockageTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemStockageTimeToLive.targetClassName == source.className
        assert self.failedResetSystemStockageTimeToLive.targetClassId == 12
        assert self.failedResetSystemStockageTimeToLive.targetClassCode == 0x120
        assert self.failedResetSystemStockageTimeToLive.targetComponentName == source.componentName
        assert self.failedResetSystemStockageTimeToLive.targetComponentType == source.componentType
        assert self.failedResetSystemStockageTimeToLive.targetSystemId == source.systemId
        assert self.failedResetSystemStockageTimeToLive.targetFolderPath == source.folderPath
        assert self.failedResetSystemStockageTimeToLive.targetFolderName == source.folderName
        assert self.failedResetSystemStockageTimeToLive.targetFolderSize == source.folderSize
        assert self.failedResetSystemStockageTimeToLive.targetFolderFileCount == source.folderFileCount
        assert self.failedResetSystemStockageTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedResetSystemStockageTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedResetSystemStockageTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedResetSystemStockageTimeToLive.set_target_from_component(badSource) == False
        assert self.failedResetSystemStockageTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetSystemStockageTimeToLive.set_target_from_component(source) == False

        self.failedResetSystemStockageTimeToLive.lock()
        assert self.failedResetSystemStockageTimeToLive.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedResetSystemStockageTimeToLive.set_target_from_folder(source) == True
        assert self.failedResetSystemStockageTimeToLive.targetId == 55
        assert self.failedResetSystemStockageTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemStockageTimeToLive.targetClassName == source.className
        assert self.failedResetSystemStockageTimeToLive.targetClassId == 12
        assert self.failedResetSystemStockageTimeToLive.targetClassCode == 0x120
        assert self.failedResetSystemStockageTimeToLive.targetComponentName == source.componentName
        assert self.failedResetSystemStockageTimeToLive.targetComponentType == source.componentType
        assert self.failedResetSystemStockageTimeToLive.targetSystemId == source.systemId
        assert self.failedResetSystemStockageTimeToLive.targetFolderPath == source.folderPath
        assert self.failedResetSystemStockageTimeToLive.targetFolderName == source.folderName
        assert self.failedResetSystemStockageTimeToLive.targetFolderSize == source.folderSize
        assert self.failedResetSystemStockageTimeToLive.targetFolderFileCount == source.folderFileCount
        assert self.failedResetSystemStockageTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedResetSystemStockageTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedResetSystemStockageTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedResetSystemStockageTimeToLive.set_target_from_folder(badSource) == False
        assert self.failedResetSystemStockageTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetSystemStockageTimeToLive.set_target_from_folder(source) == False

        self.failedResetSystemStockageTimeToLive.lock()
        assert self.failedResetSystemStockageTimeToLive.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedResetSystemStockageTimeToLive.update({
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
        assert self.failedResetSystemStockageTimeToLive.targetFolderPath == "data/new"
        assert self.failedResetSystemStockageTimeToLive.targetFolderName == "new"
        assert self.failedResetSystemStockageTimeToLive.targetFolderSize == 200
        assert self.failedResetSystemStockageTimeToLive.targetFolderFileCount == 13
        assert self.failedResetSystemStockageTimeToLive.targetStockageTotalMemory == 2000
        assert self.failedResetSystemStockageTimeToLive.targetStockageAvailableMemory == 100
        assert self.failedResetSystemStockageTimeToLive.targetStockageUsagePercentage == 95.5
        assert self.failedResetSystemStockageTimeToLive.targetComponentName == "new component"
        assert self.failedResetSystemStockageTimeToLive.targetComponentType == "soundCard"
        assert self.failedResetSystemStockageTimeToLive.targetSystemId == 8
        assert self.failedResetSystemStockageTimeToLive.targetId == 43
        assert self.failedResetSystemStockageTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedResetSystemStockageTimeToLive.targetClassName == "NewTarget"
        assert self.failedResetSystemStockageTimeToLive.targetClassId == 11
        assert self.failedResetSystemStockageTimeToLive.targetClassCode == 257
        assert self.failedResetSystemStockageTimeToLive.description == "updated"

        assert self.failedResetSystemStockageTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedResetSystemStockageTimeToLive.update("not_a_dict") == False
        assert self.failedResetSystemStockageTimeToLive.update({"readOnly": True}) == True
        assert self.failedResetSystemStockageTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedResetSystemStockageTimeToLive.to_dict()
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
        assert data["checksum"] == self.failedResetSystemStockageTimeToLive.checksum
        assert "checksum" not in self.failedResetSystemStockageTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedResetSystemStockageTimeToLive(readOnly=False)
        assert target.from_dict(self.failedResetSystemStockageTimeToLive.to_dict()) == True
        assert target == self.failedResetSystemStockageTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedResetSystemStockageTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedResetSystemStockageTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedResetSystemStockageTimeToLive)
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
        assert self.failedResetSystemStockageTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedResetSystemStockageTimeToLive.uuid == "restored-uuid"
        assert self.failedResetSystemStockageTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedResetSystemStockageTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedResetSystemStockageTimeToLive.checksum
        assert self.failedResetSystemStockageTimeToLive.restore_identity({}) == False
        assert self.failedResetSystemStockageTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedResetSystemStockageTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedResetSystemStockageTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedResetSystemStockageTimeToLive.clone()
            assert clone.uuid != self.failedResetSystemStockageTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedResetSystemStockageTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedResetSystemStockageTimeToLive = self.build_failedResetSystemStockageTimeToLive(readOnly=True)
        assert lockedFailedResetSystemStockageTimeToLive.unlock() == True
        assert lockedFailedResetSystemStockageTimeToLive.instanceVersion == 2
        assert lockedFailedResetSystemStockageTimeToLive.unlock() == False
        assert lockedFailedResetSystemStockageTimeToLive.instanceVersion == 2
