"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockageTimeToLive import *

class Test_failedUpdateSystemStockageTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageTimeToLive

            attribute:
                failedUpdateSystemStockageTimeToLive: class to test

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

    def build_failedUpdateSystemStockageTimeToLive(self, readOnly: bool = False):
        return FailedUpdateSystemStockageTimeToLive(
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
            eventType="failedUpdateSystemStockageTimeToLive",
            event="failed update system stockage time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageTimeToLive",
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
            self.failedUpdateSystemStockageTimeToLive = self.build_failedUpdateSystemStockageTimeToLive()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, FailedUpdateSystemStockageTimeToLive)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, SystemStockageLifeCycleError)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, SystemStockageError)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, SystemStockageEvent)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, FailedUpdateFolderTimeToLive)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, FolderLifeCycleError)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, FolderError)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, FolderEvent)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, FailedUpdateSystemComponentTimeToLive)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, SystemComponentError)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, ClassError)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, Error)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, Event)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, MainClass)
        assert isinstance(self.failedUpdateSystemStockageTimeToLive, Exception)

        assert self.failedUpdateSystemStockageTimeToLive.id == 1
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderPath == "data/disk"
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderName == "disk"
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderSize == 100
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderFileCount == 12
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageTotalMemory == 1000
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageAvailableMemory == 750
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentName == "test component"
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemStockageTimeToLive.targetSystemId == 7
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 42
        assert self.failedUpdateSystemStockageTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemStockageTimeToLive.targetClassName == "TestTarget"
        assert self.failedUpdateSystemStockageTimeToLive.targetClassId == 10
        assert self.failedUpdateSystemStockageTimeToLive.targetClassCode == 256
        assert self.failedUpdateSystemStockageTimeToLive.eventType == "failedUpdateSystemStockageTimeToLive"
        assert self.failedUpdateSystemStockageTimeToLive.event == "failed update system stockage time to live"
        assert self.failedUpdateSystemStockageTimeToLive.classType == "FailedUpdateSystemStockageTimeToLive"
        assert self.failedUpdateSystemStockageTimeToLive.className == "FailedUpdateSystemStockageTimeToLive"
        assert self.failedUpdateSystemStockageTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemStockageTimeToLive = FailedUpdateSystemStockageTimeToLive()
        assert defaultFailedUpdateSystemStockageTimeToLive.id == 0
        assert defaultFailedUpdateSystemStockageTimeToLive.readOnly == True
        assert defaultFailedUpdateSystemStockageTimeToLive.targetFolderPath == ""
        assert defaultFailedUpdateSystemStockageTimeToLive.targetFolderName == ""
        assert defaultFailedUpdateSystemStockageTimeToLive.targetFolderSize == -1
        assert defaultFailedUpdateSystemStockageTimeToLive.targetFolderFileCount == -1
        assert defaultFailedUpdateSystemStockageTimeToLive.targetStockageTotalMemory == -1
        assert defaultFailedUpdateSystemStockageTimeToLive.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateSystemStockageTimeToLive.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateSystemStockageTimeToLive.targetComponentName == ""
        assert defaultFailedUpdateSystemStockageTimeToLive.targetComponentType == ""
        assert defaultFailedUpdateSystemStockageTimeToLive.targetSystemId == 0
        assert defaultFailedUpdateSystemStockageTimeToLive.targetId == 0
        assert defaultFailedUpdateSystemStockageTimeToLive.targetClassUuid == ""
        assert defaultFailedUpdateSystemStockageTimeToLive.targetClassName == ""
        assert defaultFailedUpdateSystemStockageTimeToLive.targetClassId == 0
        assert defaultFailedUpdateSystemStockageTimeToLive.targetClassCode == 0
        assert defaultFailedUpdateSystemStockageTimeToLive.eventType == "systemStockageLifeCycleError"
        assert defaultFailedUpdateSystemStockageTimeToLive.event == "failed update system stockage time to live"
        assert defaultFailedUpdateSystemStockageTimeToLive.eventCode == 500
        assert defaultFailedUpdateSystemStockageTimeToLive.eventLevel == 2
        assert defaultFailedUpdateSystemStockageTimeToLive.classType == "FailedUpdateSystemStockageTimeToLive"
        assert defaultFailedUpdateSystemStockageTimeToLive.className == "FailedUpdateSystemStockageTimeToLive"
        assert defaultFailedUpdateSystemStockageTimeToLive.isConform == True

        with self.assertRaises(FailedUpdateSystemStockageTimeToLive):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(FailedUpdateFolderTimeToLive):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemStockageTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemStockageTimeToLive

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
                FailedUpdateSystemStockageTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemStockageTimeToLive.to_dict()
        createdFailedUpdateSystemStockageTimeToLive = FailedUpdateSystemStockageTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemStockageTimeToLive, FailedUpdateSystemStockageTimeToLive)
        assert createdFailedUpdateSystemStockageTimeToLive == self.failedUpdateSystemStockageTimeToLive
        assert createdFailedUpdateSystemStockageTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemStockageTimeToLive = FailedUpdateSystemStockageTimeToLive.__init_from_json__(self.failedUpdateSystemStockageTimeToLive.to_json())
        assert isinstance(createdFailedUpdateSystemStockageTimeToLive, FailedUpdateSystemStockageTimeToLive)
        assert createdFailedUpdateSystemStockageTimeToLive == self.failedUpdateSystemStockageTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemStockageTimeToLive = FailedUpdateSystemStockageTimeToLive.__init_from_bytes__(self.failedUpdateSystemStockageTimeToLive.to_bytes())
        assert isinstance(createdFailedUpdateSystemStockageTimeToLive, FailedUpdateSystemStockageTimeToLive)
        assert createdFailedUpdateSystemStockageTimeToLive == self.failedUpdateSystemStockageTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockageTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockageTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemStockageTimeToLive, attributeName, newValue)
            assert getattr(self.failedUpdateSystemStockageTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemStockageTimeToLive, attributeName, badValue)
            assert getattr(self.failedUpdateSystemStockageTimeToLive, attributeName) == newValue

            self.failedUpdateSystemStockageTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockageTimeToLive, attributeName, newValue)
            self.failedUpdateSystemStockageTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemStockageTimeToLive.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemStockageTimeToLive, attributeName)
            setattr(self.failedUpdateSystemStockageTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemStockageTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemStockageTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateSystemStockageTimeToLive.isConform == False
            assert str(self.failedUpdateSystemStockageTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemStockageTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemStockageTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemStockageTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 55
        assert self.failedUpdateSystemStockageTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageTimeToLive.targetClassName == source.className
        assert self.failedUpdateSystemStockageTimeToLive.targetClassId == 12
        assert self.failedUpdateSystemStockageTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_instance(source) == False

        self.failedUpdateSystemStockageTimeToLive.lock()
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_component(source) == True
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 55
        assert self.failedUpdateSystemStockageTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageTimeToLive.targetClassName == source.className
        assert self.failedUpdateSystemStockageTimeToLive.targetClassId == 12
        assert self.failedUpdateSystemStockageTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageTimeToLive.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_component(source) == False

        self.failedUpdateSystemStockageTimeToLive.lock()
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_folder(source) == True
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 55
        assert self.failedUpdateSystemStockageTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageTimeToLive.targetClassName == source.className
        assert self.failedUpdateSystemStockageTimeToLive.targetClassId == 12
        assert self.failedUpdateSystemStockageTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockageTimeToLive.set_target_from_folder(badSource) == False
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_folder(source) == False

        self.failedUpdateSystemStockageTimeToLive.lock()
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemStockageTimeToLive.update({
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
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderPath == "data/new"
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderName == "new"
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderSize == 200
        assert self.failedUpdateSystemStockageTimeToLive.targetFolderFileCount == 13
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageTotalMemory == 2000
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageAvailableMemory == 100
        assert self.failedUpdateSystemStockageTimeToLive.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentName == "new component"
        assert self.failedUpdateSystemStockageTimeToLive.targetComponentType == "soundCard"
        assert self.failedUpdateSystemStockageTimeToLive.targetSystemId == 8
        assert self.failedUpdateSystemStockageTimeToLive.targetId == 43
        assert self.failedUpdateSystemStockageTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemStockageTimeToLive.targetClassName == "NewTarget"
        assert self.failedUpdateSystemStockageTimeToLive.targetClassId == 11
        assert self.failedUpdateSystemStockageTimeToLive.targetClassCode == 257
        assert self.failedUpdateSystemStockageTimeToLive.description == "updated"

        assert self.failedUpdateSystemStockageTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemStockageTimeToLive.update("not_a_dict") == False
        assert self.failedUpdateSystemStockageTimeToLive.update({"readOnly": True}) == True
        assert self.failedUpdateSystemStockageTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemStockageTimeToLive.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemStockageTimeToLive.checksum
        assert "checksum" not in self.failedUpdateSystemStockageTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemStockageTimeToLive(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemStockageTimeToLive.to_dict()) == True
        assert target == self.failedUpdateSystemStockageTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemStockageTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemStockageTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemStockageTimeToLive)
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
        assert self.failedUpdateSystemStockageTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemStockageTimeToLive.uuid == "restored-uuid"
        assert self.failedUpdateSystemStockageTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemStockageTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemStockageTimeToLive.checksum
        assert self.failedUpdateSystemStockageTimeToLive.restore_identity({}) == False
        assert self.failedUpdateSystemStockageTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemStockageTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemStockageTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemStockageTimeToLive.clone()
            assert clone.uuid != self.failedUpdateSystemStockageTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemStockageTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemStockageTimeToLive = self.build_failedUpdateSystemStockageTimeToLive(readOnly=True)
        assert lockedFailedUpdateSystemStockageTimeToLive.unlock() == True
        assert lockedFailedUpdateSystemStockageTimeToLive.instanceVersion == 2
        assert lockedFailedUpdateSystemStockageTimeToLive.unlock() == False
        assert lockedFailedUpdateSystemStockageTimeToLive.instanceVersion == 2
