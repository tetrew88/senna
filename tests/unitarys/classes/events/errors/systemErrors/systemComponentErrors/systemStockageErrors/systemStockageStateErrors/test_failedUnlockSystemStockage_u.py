"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedUnlockSystemStockage import *

class Test_failedUnlockSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedUnlockSystemStockage

            attribute:
                failedUnlockSystemStockage: class to test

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

    def build_failedUnlockSystemStockage(self, readOnly: bool = False):
        return FailedUnlockSystemStockage(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="failedUnlockSystemStockage",
            event="failed unlock system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockSystemStockage",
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
            self.failedUnlockSystemStockage = self.build_failedUnlockSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnlockSystemStockage, FailedUnlockSystemStockage)
        assert isinstance(self.failedUnlockSystemStockage, SystemStockageStateError)
        assert isinstance(self.failedUnlockSystemStockage, SystemStockageError)
        assert isinstance(self.failedUnlockSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedUnlockSystemStockage, FailedUnlockFolder)
        assert isinstance(self.failedUnlockSystemStockage, FolderStateError)
        assert isinstance(self.failedUnlockSystemStockage, FolderError)
        assert isinstance(self.failedUnlockSystemStockage, FolderEvent)
        assert isinstance(self.failedUnlockSystemStockage, FailedUnlockSystemComponent)
        assert isinstance(self.failedUnlockSystemStockage, SystemComponentStateError)
        assert isinstance(self.failedUnlockSystemStockage, SystemComponentError)
        assert isinstance(self.failedUnlockSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedUnlockSystemStockage, ClassStateError)
        assert isinstance(self.failedUnlockSystemStockage, ClassStateEvent)
        assert isinstance(self.failedUnlockSystemStockage, ClassError)
        assert isinstance(self.failedUnlockSystemStockage, ClassEvent)
        assert isinstance(self.failedUnlockSystemStockage, Error)
        assert isinstance(self.failedUnlockSystemStockage, Event)
        assert isinstance(self.failedUnlockSystemStockage, MainClass)
        assert isinstance(self.failedUnlockSystemStockage, Exception)

        assert self.failedUnlockSystemStockage.id == 1
        assert self.failedUnlockSystemStockage.stateName == "readOnly"
        assert self.failedUnlockSystemStockage.oldState == "False"
        assert self.failedUnlockSystemStockage.newState == "True"
        assert self.failedUnlockSystemStockage.targetFolderPath == "data/disk"
        assert self.failedUnlockSystemStockage.targetFolderName == "disk"
        assert self.failedUnlockSystemStockage.targetFolderSize == 100
        assert self.failedUnlockSystemStockage.targetFolderFileCount == 12
        assert self.failedUnlockSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedUnlockSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedUnlockSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedUnlockSystemStockage.targetComponentName == "test component"
        assert self.failedUnlockSystemStockage.targetComponentType == "graphicCard"
        assert self.failedUnlockSystemStockage.targetSystemId == 7
        assert self.failedUnlockSystemStockage.targetId == 42
        assert self.failedUnlockSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnlockSystemStockage.targetClassName == "TestTarget"
        assert self.failedUnlockSystemStockage.targetClassId == 10
        assert self.failedUnlockSystemStockage.targetClassCode == 256
        assert self.failedUnlockSystemStockage.eventType == "failedUnlockSystemStockage"
        assert self.failedUnlockSystemStockage.event == "failed unlock system stockage"
        assert self.failedUnlockSystemStockage.classType == "FailedUnlockSystemStockage"
        assert self.failedUnlockSystemStockage.className == "FailedUnlockSystemStockage"
        assert self.failedUnlockSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedUnlockSystemStockage = FailedUnlockSystemStockage()
        assert defaultFailedUnlockSystemStockage.id == 0
        assert defaultFailedUnlockSystemStockage.readOnly == True
        assert defaultFailedUnlockSystemStockage.stateName == "readOnly"
        assert defaultFailedUnlockSystemStockage.oldState == "True"
        assert defaultFailedUnlockSystemStockage.newState == "False"
        assert defaultFailedUnlockSystemStockage.targetFolderPath == ""
        assert defaultFailedUnlockSystemStockage.targetFolderName == ""
        assert defaultFailedUnlockSystemStockage.targetFolderSize == -1
        assert defaultFailedUnlockSystemStockage.targetFolderFileCount == -1
        assert defaultFailedUnlockSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedUnlockSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedUnlockSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedUnlockSystemStockage.targetComponentName == ""
        assert defaultFailedUnlockSystemStockage.targetComponentType == ""
        assert defaultFailedUnlockSystemStockage.targetSystemId == 0
        assert defaultFailedUnlockSystemStockage.targetId == 0
        assert defaultFailedUnlockSystemStockage.targetClassUuid == ""
        assert defaultFailedUnlockSystemStockage.targetClassName == ""
        assert defaultFailedUnlockSystemStockage.targetClassId == 0
        assert defaultFailedUnlockSystemStockage.targetClassCode == 0
        assert defaultFailedUnlockSystemStockage.eventType == "systemStockageStateError"
        assert defaultFailedUnlockSystemStockage.event == "failed unlock system stockage"
        assert defaultFailedUnlockSystemStockage.eventCode == 500
        assert defaultFailedUnlockSystemStockage.eventLevel == 2
        assert defaultFailedUnlockSystemStockage.classType == "FailedUnlockSystemStockage"
        assert defaultFailedUnlockSystemStockage.className == "FailedUnlockSystemStockage"
        assert defaultFailedUnlockSystemStockage.isConform == True

        with self.assertRaises(FailedUnlockSystemStockage):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(FailedUnlockFolder):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(FolderStateError):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(FailedUnlockSystemComponent):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(ClassStateError):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedUnlockSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedUnlockSystemStockage

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                FailedUnlockSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnlockSystemStockage.to_dict()
        createdFailedUnlockSystemStockage = FailedUnlockSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnlockSystemStockage, FailedUnlockSystemStockage)
        assert createdFailedUnlockSystemStockage == self.failedUnlockSystemStockage
        assert createdFailedUnlockSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnlockSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnlockSystemStockage = FailedUnlockSystemStockage.__init_from_json__(self.failedUnlockSystemStockage.to_json())
        assert isinstance(createdFailedUnlockSystemStockage, FailedUnlockSystemStockage)
        assert createdFailedUnlockSystemStockage == self.failedUnlockSystemStockage

        with self.assertRaises(TypeError):
            FailedUnlockSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnlockSystemStockage = FailedUnlockSystemStockage.__init_from_bytes__(self.failedUnlockSystemStockage.to_bytes())
        assert isinstance(createdFailedUnlockSystemStockage, FailedUnlockSystemStockage)
        assert createdFailedUnlockSystemStockage == self.failedUnlockSystemStockage

        with self.assertRaises(TypeError):
            FailedUnlockSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnlockSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.failedUnlockSystemStockage, attributeName, newValue)
            assert getattr(self.failedUnlockSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnlockSystemStockage, attributeName, badValue)
            assert getattr(self.failedUnlockSystemStockage, attributeName) == newValue

            self.failedUnlockSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnlockSystemStockage, attributeName, newValue)
            self.failedUnlockSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnlockSystemStockage.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.failedUnlockSystemStockage, attributeName)
            setattr(self.failedUnlockSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedUnlockSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedUnlockSystemStockage.check_attributes_conformity() == False
            assert self.failedUnlockSystemStockage.isConform == False
            assert str(self.failedUnlockSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedUnlockSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedUnlockSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedUnlockSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnlockSystemStockage.set_target_from_instance(source) == True
        assert self.failedUnlockSystemStockage.targetId == 55
        assert self.failedUnlockSystemStockage.targetClassUuid == source.uuid
        assert self.failedUnlockSystemStockage.targetClassName == source.className
        assert self.failedUnlockSystemStockage.targetClassId == 12
        assert self.failedUnlockSystemStockage.targetClassCode == 0x120
        assert self.failedUnlockSystemStockage.targetComponentName == source.componentName
        assert self.failedUnlockSystemStockage.targetComponentType == source.componentType
        assert self.failedUnlockSystemStockage.targetSystemId == source.systemId
        assert self.failedUnlockSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUnlockSystemStockage.targetFolderName == source.folderName
        assert self.failedUnlockSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUnlockSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUnlockSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnlockSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnlockSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUnlockSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedUnlockSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUnlockSystemStockage.set_target_from_instance(source) == False

        self.failedUnlockSystemStockage.lock()
        assert self.failedUnlockSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnlockSystemStockage.set_target_from_component(source) == True
        assert self.failedUnlockSystemStockage.targetId == 55
        assert self.failedUnlockSystemStockage.targetClassUuid == source.uuid
        assert self.failedUnlockSystemStockage.targetClassName == source.className
        assert self.failedUnlockSystemStockage.targetClassId == 12
        assert self.failedUnlockSystemStockage.targetClassCode == 0x120
        assert self.failedUnlockSystemStockage.targetComponentName == source.componentName
        assert self.failedUnlockSystemStockage.targetComponentType == source.componentType
        assert self.failedUnlockSystemStockage.targetSystemId == source.systemId
        assert self.failedUnlockSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUnlockSystemStockage.targetFolderName == source.folderName
        assert self.failedUnlockSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUnlockSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUnlockSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnlockSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnlockSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUnlockSystemStockage.set_target_from_component(badSource) == False
        assert self.failedUnlockSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUnlockSystemStockage.set_target_from_component(source) == False

        self.failedUnlockSystemStockage.lock()
        assert self.failedUnlockSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUnlockSystemStockage.set_target_from_folder(source) == True
        assert self.failedUnlockSystemStockage.targetId == 55
        assert self.failedUnlockSystemStockage.targetClassUuid == source.uuid
        assert self.failedUnlockSystemStockage.targetClassName == source.className
        assert self.failedUnlockSystemStockage.targetClassId == 12
        assert self.failedUnlockSystemStockage.targetClassCode == 0x120
        assert self.failedUnlockSystemStockage.targetComponentName == source.componentName
        assert self.failedUnlockSystemStockage.targetComponentType == source.componentType
        assert self.failedUnlockSystemStockage.targetSystemId == source.systemId
        assert self.failedUnlockSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUnlockSystemStockage.targetFolderName == source.folderName
        assert self.failedUnlockSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUnlockSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUnlockSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnlockSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnlockSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUnlockSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedUnlockSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUnlockSystemStockage.set_target_from_folder(source) == False

        self.failedUnlockSystemStockage.lock()
        assert self.failedUnlockSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnlockSystemStockage.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.failedUnlockSystemStockage.stateName == "isActive"
        assert self.failedUnlockSystemStockage.oldState == "old"
        assert self.failedUnlockSystemStockage.newState == "new"
        assert self.failedUnlockSystemStockage.targetFolderPath == "data/new"
        assert self.failedUnlockSystemStockage.targetFolderName == "new"
        assert self.failedUnlockSystemStockage.targetFolderSize == 200
        assert self.failedUnlockSystemStockage.targetFolderFileCount == 13
        assert self.failedUnlockSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedUnlockSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedUnlockSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedUnlockSystemStockage.targetComponentName == "new component"
        assert self.failedUnlockSystemStockage.targetComponentType == "soundCard"
        assert self.failedUnlockSystemStockage.targetSystemId == 8
        assert self.failedUnlockSystemStockage.targetId == 43
        assert self.failedUnlockSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedUnlockSystemStockage.targetClassName == "NewTarget"
        assert self.failedUnlockSystemStockage.targetClassId == 11
        assert self.failedUnlockSystemStockage.targetClassCode == 257
        assert self.failedUnlockSystemStockage.description == "updated"

        assert self.failedUnlockSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedUnlockSystemStockage.update("not_a_dict") == False
        assert self.failedUnlockSystemStockage.update({"readOnly": True}) == True
        assert self.failedUnlockSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnlockSystemStockage.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.failedUnlockSystemStockage.checksum
        assert "checksum" not in self.failedUnlockSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnlockSystemStockage(readOnly=False)
        assert target.from_dict(self.failedUnlockSystemStockage.to_dict()) == True
        assert target == self.failedUnlockSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnlockSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnlockSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnlockSystemStockage)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.failedUnlockSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnlockSystemStockage.uuid == "restored-uuid"
        assert self.failedUnlockSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnlockSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnlockSystemStockage.checksum
        assert self.failedUnlockSystemStockage.restore_identity({}) == False
        assert self.failedUnlockSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnlockSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnlockSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnlockSystemStockage.clone()
            assert clone.uuid != self.failedUnlockSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnlockSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnlockSystemStockage = self.build_failedUnlockSystemStockage(readOnly=True)
        assert lockedFailedUnlockSystemStockage.unlock() == True
        assert lockedFailedUnlockSystemStockage.instanceVersion == 2
        assert lockedFailedUnlockSystemStockage.unlock() == False
        assert lockedFailedUnlockSystemStockage.instanceVersion == 2
