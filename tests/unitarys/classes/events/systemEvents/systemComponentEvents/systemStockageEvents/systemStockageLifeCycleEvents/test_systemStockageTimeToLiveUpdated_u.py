"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveUpdated import *

class Test_systemStockageTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the SystemStockageTimeToLiveUpdated

            attribute:
                systemStockageTimeToLiveUpdated: class to test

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

    def build_systemStockageTimeToLiveUpdated(self, readOnly: bool = False):
        return SystemStockageTimeToLiveUpdated(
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
            eventType="systemStockageTimeToLiveUpdated",
            event="system stockage time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTimeToLiveUpdated",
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
            self.systemStockageTimeToLiveUpdated = self.build_systemStockageTimeToLiveUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageTimeToLiveUpdated, SystemStockageTimeToLiveUpdated)
        assert isinstance(self.systemStockageTimeToLiveUpdated, SystemStockageLifeCycleEvent)
        assert isinstance(self.systemStockageTimeToLiveUpdated, SystemStockageEvent)
        assert isinstance(self.systemStockageTimeToLiveUpdated, FolderTimeToLiveUpdated)
        assert isinstance(self.systemStockageTimeToLiveUpdated, FolderLifeCycleEvent)
        assert isinstance(self.systemStockageTimeToLiveUpdated, FolderEvent)
        assert isinstance(self.systemStockageTimeToLiveUpdated, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.systemStockageTimeToLiveUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemStockageTimeToLiveUpdated, SystemComponentEvent)
        assert isinstance(self.systemStockageTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.systemStockageTimeToLiveUpdated, Event)
        assert isinstance(self.systemStockageTimeToLiveUpdated, MainClass)
        assert isinstance(self.systemStockageTimeToLiveUpdated, Exception)

        assert self.systemStockageTimeToLiveUpdated.id == 1
        assert self.systemStockageTimeToLiveUpdated.oldTimeToLive == 10
        assert self.systemStockageTimeToLiveUpdated.newTimeToLive == 30
        assert self.systemStockageTimeToLiveUpdated.targetFolderPath == "data/disk"
        assert self.systemStockageTimeToLiveUpdated.targetFolderName == "disk"
        assert self.systemStockageTimeToLiveUpdated.targetFolderSize == 100
        assert self.systemStockageTimeToLiveUpdated.targetFolderFileCount == 12
        assert self.systemStockageTimeToLiveUpdated.targetStockageTotalMemory == 1000
        assert self.systemStockageTimeToLiveUpdated.targetStockageAvailableMemory == 750
        assert self.systemStockageTimeToLiveUpdated.targetStockageUsagePercentage == 25.0
        assert self.systemStockageTimeToLiveUpdated.targetComponentName == "test component"
        assert self.systemStockageTimeToLiveUpdated.targetComponentType == "graphicCard"
        assert self.systemStockageTimeToLiveUpdated.targetSystemId == 7
        assert self.systemStockageTimeToLiveUpdated.targetId == 42
        assert self.systemStockageTimeToLiveUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageTimeToLiveUpdated.targetClassName == "TestTarget"
        assert self.systemStockageTimeToLiveUpdated.targetClassId == 10
        assert self.systemStockageTimeToLiveUpdated.targetClassCode == 256
        assert self.systemStockageTimeToLiveUpdated.eventType == "systemStockageTimeToLiveUpdated"
        assert self.systemStockageTimeToLiveUpdated.event == "system stockage time to live updated"
        assert self.systemStockageTimeToLiveUpdated.classType == "SystemStockageTimeToLiveUpdated"
        assert self.systemStockageTimeToLiveUpdated.className == "SystemStockageTimeToLiveUpdated"
        assert self.systemStockageTimeToLiveUpdated.isConform == True

    def test_creation(self):
        defaultSystemStockageTimeToLiveUpdated = SystemStockageTimeToLiveUpdated()
        assert defaultSystemStockageTimeToLiveUpdated.id == 0
        assert defaultSystemStockageTimeToLiveUpdated.readOnly == True
        assert defaultSystemStockageTimeToLiveUpdated.oldTimeToLive == 0
        assert defaultSystemStockageTimeToLiveUpdated.newTimeToLive == 0
        assert defaultSystemStockageTimeToLiveUpdated.targetFolderPath == ""
        assert defaultSystemStockageTimeToLiveUpdated.targetFolderName == ""
        assert defaultSystemStockageTimeToLiveUpdated.targetFolderSize == -1
        assert defaultSystemStockageTimeToLiveUpdated.targetFolderFileCount == -1
        assert defaultSystemStockageTimeToLiveUpdated.targetStockageTotalMemory == -1
        assert defaultSystemStockageTimeToLiveUpdated.targetStockageAvailableMemory == -1
        assert defaultSystemStockageTimeToLiveUpdated.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageTimeToLiveUpdated.targetComponentName == ""
        assert defaultSystemStockageTimeToLiveUpdated.targetComponentType == ""
        assert defaultSystemStockageTimeToLiveUpdated.targetSystemId == 0
        assert defaultSystemStockageTimeToLiveUpdated.targetId == 0
        assert defaultSystemStockageTimeToLiveUpdated.targetClassUuid == ""
        assert defaultSystemStockageTimeToLiveUpdated.targetClassName == ""
        assert defaultSystemStockageTimeToLiveUpdated.targetClassId == 0
        assert defaultSystemStockageTimeToLiveUpdated.targetClassCode == 0
        assert defaultSystemStockageTimeToLiveUpdated.eventType == "systemStockageLifeCycleEvent"
        assert defaultSystemStockageTimeToLiveUpdated.event == "system stockage time to live updated"
        assert defaultSystemStockageTimeToLiveUpdated.eventCode == 0
        assert defaultSystemStockageTimeToLiveUpdated.eventLevel == 0
        assert defaultSystemStockageTimeToLiveUpdated.classType == "SystemStockageTimeToLiveUpdated"
        assert defaultSystemStockageTimeToLiveUpdated.className == "SystemStockageTimeToLiveUpdated"
        assert defaultSystemStockageTimeToLiveUpdated.isConform == True

        with self.assertRaises(SystemStockageTimeToLiveUpdated):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(FolderTimeToLiveUpdated):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageTimeToLiveUpdated
        with self.assertRaises(Event):
            raise defaultSystemStockageTimeToLiveUpdated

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
                SystemStockageTimeToLiveUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageTimeToLiveUpdated.to_dict()
        createdSystemStockageTimeToLiveUpdated = SystemStockageTimeToLiveUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageTimeToLiveUpdated, SystemStockageTimeToLiveUpdated)
        assert createdSystemStockageTimeToLiveUpdated == self.systemStockageTimeToLiveUpdated
        assert createdSystemStockageTimeToLiveUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageTimeToLiveUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageTimeToLiveUpdated = SystemStockageTimeToLiveUpdated.__init_from_json__(self.systemStockageTimeToLiveUpdated.to_json())
        assert isinstance(createdSystemStockageTimeToLiveUpdated, SystemStockageTimeToLiveUpdated)
        assert createdSystemStockageTimeToLiveUpdated == self.systemStockageTimeToLiveUpdated

        with self.assertRaises(TypeError):
            SystemStockageTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageTimeToLiveUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageTimeToLiveUpdated = SystemStockageTimeToLiveUpdated.__init_from_bytes__(self.systemStockageTimeToLiveUpdated.to_bytes())
        assert isinstance(createdSystemStockageTimeToLiveUpdated, SystemStockageTimeToLiveUpdated)
        assert createdSystemStockageTimeToLiveUpdated == self.systemStockageTimeToLiveUpdated

        with self.assertRaises(TypeError):
            SystemStockageTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageTimeToLiveUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageTimeToLiveUpdated, attributeName, newValue)
            assert getattr(self.systemStockageTimeToLiveUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageTimeToLiveUpdated, attributeName, badValue)
            assert getattr(self.systemStockageTimeToLiveUpdated, attributeName) == newValue

            self.systemStockageTimeToLiveUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageTimeToLiveUpdated, attributeName, newValue)
            self.systemStockageTimeToLiveUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageTimeToLiveUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageTimeToLiveUpdated, attributeName)
            setattr(self.systemStockageTimeToLiveUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageTimeToLiveUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.systemStockageTimeToLiveUpdated.isConform == False
            assert str(self.systemStockageTimeToLiveUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemStockageTimeToLiveUpdated, f"_{attributeName}", value)
            assert getattr(self.systemStockageTimeToLiveUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageTimeToLiveUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.systemStockageTimeToLiveUpdated.targetId == 55
        assert self.systemStockageTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemStockageTimeToLiveUpdated.targetClassName == source.className
        assert self.systemStockageTimeToLiveUpdated.targetClassId == 12
        assert self.systemStockageTimeToLiveUpdated.targetClassCode == 0x120
        assert self.systemStockageTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.systemStockageTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.systemStockageTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.systemStockageTimeToLiveUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageTimeToLiveUpdated.targetFolderName == source.folderName
        assert self.systemStockageTimeToLiveUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageTimeToLiveUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTimeToLiveUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTimeToLiveUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTimeToLiveUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTimeToLiveUpdated.set_target_from_instance(badSource) == False
        assert self.systemStockageTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageTimeToLiveUpdated.set_target_from_instance(source) == False

        self.systemStockageTimeToLiveUpdated.lock()
        assert self.systemStockageTimeToLiveUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageTimeToLiveUpdated.set_target_from_component(source) == True
        assert self.systemStockageTimeToLiveUpdated.targetId == 55
        assert self.systemStockageTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemStockageTimeToLiveUpdated.targetClassName == source.className
        assert self.systemStockageTimeToLiveUpdated.targetClassId == 12
        assert self.systemStockageTimeToLiveUpdated.targetClassCode == 0x120
        assert self.systemStockageTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.systemStockageTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.systemStockageTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.systemStockageTimeToLiveUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageTimeToLiveUpdated.targetFolderName == source.folderName
        assert self.systemStockageTimeToLiveUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageTimeToLiveUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTimeToLiveUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTimeToLiveUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTimeToLiveUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTimeToLiveUpdated.set_target_from_component(badSource) == False
        assert self.systemStockageTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageTimeToLiveUpdated.set_target_from_component(source) == False

        self.systemStockageTimeToLiveUpdated.lock()
        assert self.systemStockageTimeToLiveUpdated.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageTimeToLiveUpdated.set_target_from_folder(source) == True
        assert self.systemStockageTimeToLiveUpdated.targetId == 55
        assert self.systemStockageTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemStockageTimeToLiveUpdated.targetClassName == source.className
        assert self.systemStockageTimeToLiveUpdated.targetClassId == 12
        assert self.systemStockageTimeToLiveUpdated.targetClassCode == 0x120
        assert self.systemStockageTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.systemStockageTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.systemStockageTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.systemStockageTimeToLiveUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageTimeToLiveUpdated.targetFolderName == source.folderName
        assert self.systemStockageTimeToLiveUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageTimeToLiveUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTimeToLiveUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTimeToLiveUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTimeToLiveUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTimeToLiveUpdated.set_target_from_folder(badSource) == False
        assert self.systemStockageTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageTimeToLiveUpdated.set_target_from_folder(source) == False

        self.systemStockageTimeToLiveUpdated.lock()
        assert self.systemStockageTimeToLiveUpdated.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageTimeToLiveUpdated.update({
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
        assert self.systemStockageTimeToLiveUpdated.oldTimeToLive == 20
        assert self.systemStockageTimeToLiveUpdated.newTimeToLive == 40
        assert self.systemStockageTimeToLiveUpdated.targetFolderPath == "data/new"
        assert self.systemStockageTimeToLiveUpdated.targetFolderName == "new"
        assert self.systemStockageTimeToLiveUpdated.targetFolderSize == 200
        assert self.systemStockageTimeToLiveUpdated.targetFolderFileCount == 13
        assert self.systemStockageTimeToLiveUpdated.targetStockageTotalMemory == 2000
        assert self.systemStockageTimeToLiveUpdated.targetStockageAvailableMemory == 100
        assert self.systemStockageTimeToLiveUpdated.targetStockageUsagePercentage == 95.5
        assert self.systemStockageTimeToLiveUpdated.targetComponentName == "new component"
        assert self.systemStockageTimeToLiveUpdated.targetComponentType == "soundCard"
        assert self.systemStockageTimeToLiveUpdated.targetSystemId == 8
        assert self.systemStockageTimeToLiveUpdated.targetId == 43
        assert self.systemStockageTimeToLiveUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemStockageTimeToLiveUpdated.targetClassName == "NewTarget"
        assert self.systemStockageTimeToLiveUpdated.targetClassId == 11
        assert self.systemStockageTimeToLiveUpdated.targetClassCode == 257
        assert self.systemStockageTimeToLiveUpdated.description == "updated"

        assert self.systemStockageTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.systemStockageTimeToLiveUpdated.update("not_a_dict") == False
        assert self.systemStockageTimeToLiveUpdated.update({"readOnly": True}) == True
        assert self.systemStockageTimeToLiveUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageTimeToLiveUpdated.to_dict()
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
        assert data["checksum"] == self.systemStockageTimeToLiveUpdated.checksum
        assert "checksum" not in self.systemStockageTimeToLiveUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageTimeToLiveUpdated(readOnly=False)
        assert target.from_dict(self.systemStockageTimeToLiveUpdated.to_dict()) == True
        assert target == self.systemStockageTimeToLiveUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageTimeToLiveUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageTimeToLiveUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageTimeToLiveUpdated)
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
        assert self.systemStockageTimeToLiveUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageTimeToLiveUpdated.uuid == "restored-uuid"
        assert self.systemStockageTimeToLiveUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageTimeToLiveUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageTimeToLiveUpdated.checksum
        assert self.systemStockageTimeToLiveUpdated.restore_identity({}) == False
        assert self.systemStockageTimeToLiveUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageTimeToLiveUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageTimeToLiveUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageTimeToLiveUpdated.clone()
            assert clone.uuid != self.systemStockageTimeToLiveUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageTimeToLiveUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageTimeToLiveUpdated = self.build_systemStockageTimeToLiveUpdated(readOnly=True)
        assert lockedSystemStockageTimeToLiveUpdated.unlock() == True
        assert lockedSystemStockageTimeToLiveUpdated.instanceVersion == 2
        assert lockedSystemStockageTimeToLiveUpdated.unlock() == False
        assert lockedSystemStockageTimeToLiveUpdated.instanceVersion == 2
