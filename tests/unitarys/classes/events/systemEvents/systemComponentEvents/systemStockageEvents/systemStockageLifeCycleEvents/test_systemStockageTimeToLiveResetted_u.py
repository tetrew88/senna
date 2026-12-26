"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveResetted import *

class Test_systemStockageTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the SystemStockageTimeToLiveResetted

            attribute:
                systemStockageTimeToLiveResetted: class to test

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

    def build_systemStockageTimeToLiveResetted(self, readOnly: bool = False):
        return SystemStockageTimeToLiveResetted(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="systemStockageTimeToLiveResetted",
            event="system stockage time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTimeToLiveResetted",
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
            self.systemStockageTimeToLiveResetted = self.build_systemStockageTimeToLiveResetted()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageTimeToLiveResetted, SystemStockageTimeToLiveResetted)
        assert isinstance(self.systemStockageTimeToLiveResetted, SystemStockageTimeToLiveUpdated)
        assert isinstance(self.systemStockageTimeToLiveResetted, SystemStockageLifeCycleEvent)
        assert isinstance(self.systemStockageTimeToLiveResetted, SystemStockageEvent)
        assert isinstance(self.systemStockageTimeToLiveResetted, FolderTimeToLiveResetted)
        assert isinstance(self.systemStockageTimeToLiveResetted, FolderTimeToLiveUpdated)
        assert isinstance(self.systemStockageTimeToLiveResetted, FolderLifeCycleEvent)
        assert isinstance(self.systemStockageTimeToLiveResetted, FolderEvent)
        assert isinstance(self.systemStockageTimeToLiveResetted, SystemComponentTimeToLiveResetted)
        assert isinstance(self.systemStockageTimeToLiveResetted, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.systemStockageTimeToLiveResetted, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemStockageTimeToLiveResetted, SystemComponentEvent)
        assert isinstance(self.systemStockageTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageTimeToLiveResetted, ClassEvent)
        assert isinstance(self.systemStockageTimeToLiveResetted, Event)
        assert isinstance(self.systemStockageTimeToLiveResetted, MainClass)
        assert isinstance(self.systemStockageTimeToLiveResetted, Exception)

        assert self.systemStockageTimeToLiveResetted.id == 1
        assert self.systemStockageTimeToLiveResetted.oldTimeToLive == 10
        assert self.systemStockageTimeToLiveResetted.newTimeToLive == 30
        assert self.systemStockageTimeToLiveResetted.targetFolderPath == "data/disk"
        assert self.systemStockageTimeToLiveResetted.targetFolderName == "disk"
        assert self.systemStockageTimeToLiveResetted.targetFolderSize == 100
        assert self.systemStockageTimeToLiveResetted.targetFolderFileCount == 12
        assert self.systemStockageTimeToLiveResetted.targetStockageTotalMemory == 1000
        assert self.systemStockageTimeToLiveResetted.targetStockageAvailableMemory == 750
        assert self.systemStockageTimeToLiveResetted.targetStockageUsagePercentage == 25.0
        assert self.systemStockageTimeToLiveResetted.targetComponentName == "test component"
        assert self.systemStockageTimeToLiveResetted.targetComponentType == "graphicCard"
        assert self.systemStockageTimeToLiveResetted.targetSystemId == 7
        assert self.systemStockageTimeToLiveResetted.targetId == 42
        assert self.systemStockageTimeToLiveResetted.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageTimeToLiveResetted.targetClassName == "TestTarget"
        assert self.systemStockageTimeToLiveResetted.targetClassId == 10
        assert self.systemStockageTimeToLiveResetted.targetClassCode == 256
        assert self.systemStockageTimeToLiveResetted.eventType == "systemStockageTimeToLiveResetted"
        assert self.systemStockageTimeToLiveResetted.event == "system stockage time to live resetted"
        assert self.systemStockageTimeToLiveResetted.classType == "SystemStockageTimeToLiveResetted"
        assert self.systemStockageTimeToLiveResetted.className == "SystemStockageTimeToLiveResetted"
        assert self.systemStockageTimeToLiveResetted.isConform == True

    def test_creation(self):
        defaultSystemStockageTimeToLiveResetted = SystemStockageTimeToLiveResetted()
        assert defaultSystemStockageTimeToLiveResetted.id == 0
        assert defaultSystemStockageTimeToLiveResetted.readOnly == True
        assert defaultSystemStockageTimeToLiveResetted.oldTimeToLive == 0
        assert defaultSystemStockageTimeToLiveResetted.newTimeToLive == 0
        assert defaultSystemStockageTimeToLiveResetted.targetFolderPath == ""
        assert defaultSystemStockageTimeToLiveResetted.targetFolderName == ""
        assert defaultSystemStockageTimeToLiveResetted.targetFolderSize == -1
        assert defaultSystemStockageTimeToLiveResetted.targetFolderFileCount == -1
        assert defaultSystemStockageTimeToLiveResetted.targetStockageTotalMemory == -1
        assert defaultSystemStockageTimeToLiveResetted.targetStockageAvailableMemory == -1
        assert defaultSystemStockageTimeToLiveResetted.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageTimeToLiveResetted.targetComponentName == ""
        assert defaultSystemStockageTimeToLiveResetted.targetComponentType == ""
        assert defaultSystemStockageTimeToLiveResetted.targetSystemId == 0
        assert defaultSystemStockageTimeToLiveResetted.targetId == 0
        assert defaultSystemStockageTimeToLiveResetted.targetClassUuid == ""
        assert defaultSystemStockageTimeToLiveResetted.targetClassName == ""
        assert defaultSystemStockageTimeToLiveResetted.targetClassId == 0
        assert defaultSystemStockageTimeToLiveResetted.targetClassCode == 0
        assert defaultSystemStockageTimeToLiveResetted.eventType == "systemStockageLifeCycleEvent"
        assert defaultSystemStockageTimeToLiveResetted.event == "system stockage time to live resetted"
        assert defaultSystemStockageTimeToLiveResetted.eventCode == 0
        assert defaultSystemStockageTimeToLiveResetted.eventLevel == 0
        assert defaultSystemStockageTimeToLiveResetted.classType == "SystemStockageTimeToLiveResetted"
        assert defaultSystemStockageTimeToLiveResetted.className == "SystemStockageTimeToLiveResetted"
        assert defaultSystemStockageTimeToLiveResetted.isConform == True

        with self.assertRaises(SystemStockageTimeToLiveResetted):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(SystemStockageTimeToLiveUpdated):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(FolderTimeToLiveResetted):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(FolderTimeToLiveUpdated):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageTimeToLiveResetted
        with self.assertRaises(Event):
            raise defaultSystemStockageTimeToLiveResetted

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
                SystemStockageTimeToLiveResetted(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageTimeToLiveResetted.to_dict()
        createdSystemStockageTimeToLiveResetted = SystemStockageTimeToLiveResetted.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageTimeToLiveResetted, SystemStockageTimeToLiveResetted)
        assert createdSystemStockageTimeToLiveResetted == self.systemStockageTimeToLiveResetted
        assert createdSystemStockageTimeToLiveResetted.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageTimeToLiveResetted.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageTimeToLiveResetted = SystemStockageTimeToLiveResetted.__init_from_json__(self.systemStockageTimeToLiveResetted.to_json())
        assert isinstance(createdSystemStockageTimeToLiveResetted, SystemStockageTimeToLiveResetted)
        assert createdSystemStockageTimeToLiveResetted == self.systemStockageTimeToLiveResetted

        with self.assertRaises(TypeError):
            SystemStockageTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageTimeToLiveResetted.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageTimeToLiveResetted = SystemStockageTimeToLiveResetted.__init_from_bytes__(self.systemStockageTimeToLiveResetted.to_bytes())
        assert isinstance(createdSystemStockageTimeToLiveResetted, SystemStockageTimeToLiveResetted)
        assert createdSystemStockageTimeToLiveResetted == self.systemStockageTimeToLiveResetted

        with self.assertRaises(TypeError):
            SystemStockageTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageTimeToLiveResetted.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("oldTimeToLive", 20, "bad_int"),
            ("newTimeToLive", 40, "bad_int"),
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
            setattr(self.systemStockageTimeToLiveResetted, attributeName, newValue)
            assert getattr(self.systemStockageTimeToLiveResetted, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageTimeToLiveResetted, attributeName, badValue)
            assert getattr(self.systemStockageTimeToLiveResetted, attributeName) == newValue

            self.systemStockageTimeToLiveResetted.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageTimeToLiveResetted, attributeName, newValue)
            self.systemStockageTimeToLiveResetted.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageTimeToLiveResetted.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
            value = getattr(self.systemStockageTimeToLiveResetted, attributeName)
            setattr(self.systemStockageTimeToLiveResetted, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageTimeToLiveResetted, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageTimeToLiveResetted.check_attributes_conformity() == False
            assert self.systemStockageTimeToLiveResetted.isConform == False
            assert str(self.systemStockageTimeToLiveResetted) == NOT_CONFORM_TEXT

            setattr(self.systemStockageTimeToLiveResetted, f"_{attributeName}", value)
            assert getattr(self.systemStockageTimeToLiveResetted, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageTimeToLiveResetted.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.systemStockageTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.systemStockageTimeToLiveResetted.targetId == 55
        assert self.systemStockageTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemStockageTimeToLiveResetted.targetClassName == source.className
        assert self.systemStockageTimeToLiveResetted.targetClassId == 12
        assert self.systemStockageTimeToLiveResetted.targetClassCode == 0x120
        assert self.systemStockageTimeToLiveResetted.targetComponentName == source.componentName
        assert self.systemStockageTimeToLiveResetted.targetComponentType == source.componentType
        assert self.systemStockageTimeToLiveResetted.targetSystemId == source.systemId
        assert self.systemStockageTimeToLiveResetted.targetFolderPath == source.folderPath
        assert self.systemStockageTimeToLiveResetted.targetFolderName == source.folderName
        assert self.systemStockageTimeToLiveResetted.targetFolderSize == source.folderSize
        assert self.systemStockageTimeToLiveResetted.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTimeToLiveResetted.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTimeToLiveResetted.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTimeToLiveResetted.targetStockageUsagePercentage == source.stockageUsagePercentage
        assert self.systemStockageTimeToLiveResetted.oldTimeToLive == 90
        assert self.systemStockageTimeToLiveResetted.newTimeToLive == 90

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTimeToLiveResetted.set_target_from_instance(badSource) == False
        assert self.systemStockageTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.systemStockageTimeToLiveResetted.set_target_from_instance(source) == False

        self.systemStockageTimeToLiveResetted.lock()
        assert self.systemStockageTimeToLiveResetted.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.systemStockageTimeToLiveResetted.set_target_from_component(source) == True
        assert self.systemStockageTimeToLiveResetted.targetId == 55
        assert self.systemStockageTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemStockageTimeToLiveResetted.targetClassName == source.className
        assert self.systemStockageTimeToLiveResetted.targetClassId == 12
        assert self.systemStockageTimeToLiveResetted.targetClassCode == 0x120
        assert self.systemStockageTimeToLiveResetted.targetComponentName == source.componentName
        assert self.systemStockageTimeToLiveResetted.targetComponentType == source.componentType
        assert self.systemStockageTimeToLiveResetted.targetSystemId == source.systemId
        assert self.systemStockageTimeToLiveResetted.targetFolderPath == source.folderPath
        assert self.systemStockageTimeToLiveResetted.targetFolderName == source.folderName
        assert self.systemStockageTimeToLiveResetted.targetFolderSize == source.folderSize
        assert self.systemStockageTimeToLiveResetted.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTimeToLiveResetted.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTimeToLiveResetted.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTimeToLiveResetted.targetStockageUsagePercentage == source.stockageUsagePercentage
        assert self.systemStockageTimeToLiveResetted.oldTimeToLive == 90
        assert self.systemStockageTimeToLiveResetted.newTimeToLive == 90

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTimeToLiveResetted.set_target_from_component(badSource) == False
        assert self.systemStockageTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.systemStockageTimeToLiveResetted.set_target_from_component(source) == False

        self.systemStockageTimeToLiveResetted.lock()
        assert self.systemStockageTimeToLiveResetted.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.systemStockageTimeToLiveResetted.set_target_from_folder(source) == True
        assert self.systemStockageTimeToLiveResetted.targetId == 55
        assert self.systemStockageTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemStockageTimeToLiveResetted.targetClassName == source.className
        assert self.systemStockageTimeToLiveResetted.targetClassId == 12
        assert self.systemStockageTimeToLiveResetted.targetClassCode == 0x120
        assert self.systemStockageTimeToLiveResetted.targetComponentName == source.componentName
        assert self.systemStockageTimeToLiveResetted.targetComponentType == source.componentType
        assert self.systemStockageTimeToLiveResetted.targetSystemId == source.systemId
        assert self.systemStockageTimeToLiveResetted.targetFolderPath == source.folderPath
        assert self.systemStockageTimeToLiveResetted.targetFolderName == source.folderName
        assert self.systemStockageTimeToLiveResetted.targetFolderSize == source.folderSize
        assert self.systemStockageTimeToLiveResetted.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTimeToLiveResetted.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTimeToLiveResetted.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTimeToLiveResetted.targetStockageUsagePercentage == source.stockageUsagePercentage
        assert self.systemStockageTimeToLiveResetted.oldTimeToLive == 90
        assert self.systemStockageTimeToLiveResetted.newTimeToLive == 90

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTimeToLiveResetted.set_target_from_folder(badSource) == False
        assert self.systemStockageTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.systemStockageTimeToLiveResetted.set_target_from_folder(source) == False

        self.systemStockageTimeToLiveResetted.lock()
        assert self.systemStockageTimeToLiveResetted.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageTimeToLiveResetted.update({
            "oldTimeToLive": 20,
            "newTimeToLive": 40,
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
        assert self.systemStockageTimeToLiveResetted.oldTimeToLive == 20
        assert self.systemStockageTimeToLiveResetted.newTimeToLive == 40
        assert self.systemStockageTimeToLiveResetted.targetFolderPath == "data/new"
        assert self.systemStockageTimeToLiveResetted.targetFolderName == "new"
        assert self.systemStockageTimeToLiveResetted.targetFolderSize == 200
        assert self.systemStockageTimeToLiveResetted.targetFolderFileCount == 13
        assert self.systemStockageTimeToLiveResetted.targetStockageTotalMemory == 2000
        assert self.systemStockageTimeToLiveResetted.targetStockageAvailableMemory == 100
        assert self.systemStockageTimeToLiveResetted.targetStockageUsagePercentage == 95.5
        assert self.systemStockageTimeToLiveResetted.targetComponentName == "new component"
        assert self.systemStockageTimeToLiveResetted.targetComponentType == "soundCard"
        assert self.systemStockageTimeToLiveResetted.targetSystemId == 8
        assert self.systemStockageTimeToLiveResetted.targetId == 43
        assert self.systemStockageTimeToLiveResetted.targetClassUuid == "new-target-uuid"
        assert self.systemStockageTimeToLiveResetted.targetClassName == "NewTarget"
        assert self.systemStockageTimeToLiveResetted.targetClassId == 11
        assert self.systemStockageTimeToLiveResetted.targetClassCode == 257
        assert self.systemStockageTimeToLiveResetted.description == "updated"

        assert self.systemStockageTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.systemStockageTimeToLiveResetted.update("not_a_dict") == False
        assert self.systemStockageTimeToLiveResetted.update({"readOnly": True}) == True
        assert self.systemStockageTimeToLiveResetted.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageTimeToLiveResetted.to_dict()
        assert data["oldTimeToLive"] == 10
        assert data["newTimeToLive"] == 30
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
        assert data["checksum"] == self.systemStockageTimeToLiveResetted.checksum
        assert "checksum" not in self.systemStockageTimeToLiveResetted.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageTimeToLiveResetted(readOnly=False)
        assert target.from_dict(self.systemStockageTimeToLiveResetted.to_dict()) == True
        assert target == self.systemStockageTimeToLiveResetted

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageTimeToLiveResetted.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageTimeToLiveResetted.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageTimeToLiveResetted)
        assert "oldTimeToLive: 10" in text
        assert "newTimeToLive: 30" in text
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
        assert self.systemStockageTimeToLiveResetted.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageTimeToLiveResetted.uuid == "restored-uuid"
        assert self.systemStockageTimeToLiveResetted.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageTimeToLiveResetted.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageTimeToLiveResetted.checksum
        assert self.systemStockageTimeToLiveResetted.restore_identity({}) == False
        assert self.systemStockageTimeToLiveResetted.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageTimeToLiveResetted.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageTimeToLiveResetted.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageTimeToLiveResetted.clone()
            assert clone.uuid != self.systemStockageTimeToLiveResetted.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageTimeToLiveResetted.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageTimeToLiveResetted = self.build_systemStockageTimeToLiveResetted(readOnly=True)
        assert lockedSystemStockageTimeToLiveResetted.unlock() == True
        assert lockedSystemStockageTimeToLiveResetted.instanceVersion == 2
        assert lockedSystemStockageTimeToLiveResetted.unlock() == False
        assert lockedSystemStockageTimeToLiveResetted.instanceVersion == 2
