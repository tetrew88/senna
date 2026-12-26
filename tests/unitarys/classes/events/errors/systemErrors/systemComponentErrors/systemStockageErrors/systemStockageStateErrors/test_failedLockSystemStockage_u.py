"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedLockSystemStockage import *

class Test_failedLockSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedLockSystemStockage

            attribute:
                failedLockSystemStockage: class to test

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

    def build_failedLockSystemStockage(self, readOnly: bool = False):
        return FailedLockSystemStockage(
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
            eventType="failedLockSystemStockage",
            event="failed lock system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLockSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLockSystemStockage",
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
            self.failedLockSystemStockage = self.build_failedLockSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLockSystemStockage, FailedLockSystemStockage)
        assert isinstance(self.failedLockSystemStockage, SystemStockageStateError)
        assert isinstance(self.failedLockSystemStockage, SystemStockageError)
        assert isinstance(self.failedLockSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedLockSystemStockage, FailedLockFolder)
        assert isinstance(self.failedLockSystemStockage, FolderStateError)
        assert isinstance(self.failedLockSystemStockage, FolderError)
        assert isinstance(self.failedLockSystemStockage, FolderEvent)
        assert isinstance(self.failedLockSystemStockage, FailedLockSystemComponent)
        assert isinstance(self.failedLockSystemStockage, SystemComponentStateError)
        assert isinstance(self.failedLockSystemStockage, SystemComponentError)
        assert isinstance(self.failedLockSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedLockSystemStockage, ClassStateError)
        assert isinstance(self.failedLockSystemStockage, ClassStateEvent)
        assert isinstance(self.failedLockSystemStockage, ClassError)
        assert isinstance(self.failedLockSystemStockage, ClassEvent)
        assert isinstance(self.failedLockSystemStockage, Error)
        assert isinstance(self.failedLockSystemStockage, Event)
        assert isinstance(self.failedLockSystemStockage, MainClass)
        assert isinstance(self.failedLockSystemStockage, Exception)

        assert self.failedLockSystemStockage.id == 1
        assert self.failedLockSystemStockage.stateName == "readOnly"
        assert self.failedLockSystemStockage.oldState == "False"
        assert self.failedLockSystemStockage.newState == "True"
        assert self.failedLockSystemStockage.targetFolderPath == "data/disk"
        assert self.failedLockSystemStockage.targetFolderName == "disk"
        assert self.failedLockSystemStockage.targetFolderSize == 100
        assert self.failedLockSystemStockage.targetFolderFileCount == 12
        assert self.failedLockSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedLockSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedLockSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedLockSystemStockage.targetComponentName == "test component"
        assert self.failedLockSystemStockage.targetComponentType == "graphicCard"
        assert self.failedLockSystemStockage.targetSystemId == 7
        assert self.failedLockSystemStockage.targetId == 42
        assert self.failedLockSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLockSystemStockage.targetClassName == "TestTarget"
        assert self.failedLockSystemStockage.targetClassId == 10
        assert self.failedLockSystemStockage.targetClassCode == 256
        assert self.failedLockSystemStockage.eventType == "failedLockSystemStockage"
        assert self.failedLockSystemStockage.event == "failed lock system stockage"
        assert self.failedLockSystemStockage.classType == "FailedLockSystemStockage"
        assert self.failedLockSystemStockage.className == "FailedLockSystemStockage"
        assert self.failedLockSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedLockSystemStockage = FailedLockSystemStockage()
        assert defaultFailedLockSystemStockage.id == 0
        assert defaultFailedLockSystemStockage.readOnly == True
        assert defaultFailedLockSystemStockage.stateName == "readOnly"
        assert defaultFailedLockSystemStockage.oldState == "False"
        assert defaultFailedLockSystemStockage.newState == "True"
        assert defaultFailedLockSystemStockage.targetFolderPath == ""
        assert defaultFailedLockSystemStockage.targetFolderName == ""
        assert defaultFailedLockSystemStockage.targetFolderSize == -1
        assert defaultFailedLockSystemStockage.targetFolderFileCount == -1
        assert defaultFailedLockSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedLockSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedLockSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedLockSystemStockage.targetComponentName == ""
        assert defaultFailedLockSystemStockage.targetComponentType == ""
        assert defaultFailedLockSystemStockage.targetSystemId == 0
        assert defaultFailedLockSystemStockage.targetId == 0
        assert defaultFailedLockSystemStockage.targetClassUuid == ""
        assert defaultFailedLockSystemStockage.targetClassName == ""
        assert defaultFailedLockSystemStockage.targetClassId == 0
        assert defaultFailedLockSystemStockage.targetClassCode == 0
        assert defaultFailedLockSystemStockage.eventType == "systemStockageStateError"
        assert defaultFailedLockSystemStockage.event == "failed lock system stockage"
        assert defaultFailedLockSystemStockage.eventCode == 500
        assert defaultFailedLockSystemStockage.eventLevel == 2
        assert defaultFailedLockSystemStockage.classType == "FailedLockSystemStockage"
        assert defaultFailedLockSystemStockage.className == "FailedLockSystemStockage"
        assert defaultFailedLockSystemStockage.isConform == True

        with self.assertRaises(FailedLockSystemStockage):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(FailedLockFolder):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(FolderStateError):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(FailedLockSystemComponent):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(ClassStateError):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedLockSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedLockSystemStockage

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
                FailedLockSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLockSystemStockage.to_dict()
        createdFailedLockSystemStockage = FailedLockSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedLockSystemStockage, FailedLockSystemStockage)
        assert createdFailedLockSystemStockage == self.failedLockSystemStockage
        assert createdFailedLockSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLockSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLockSystemStockage = FailedLockSystemStockage.__init_from_json__(self.failedLockSystemStockage.to_json())
        assert isinstance(createdFailedLockSystemStockage, FailedLockSystemStockage)
        assert createdFailedLockSystemStockage == self.failedLockSystemStockage

        with self.assertRaises(TypeError):
            FailedLockSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLockSystemStockage = FailedLockSystemStockage.__init_from_bytes__(self.failedLockSystemStockage.to_bytes())
        assert isinstance(createdFailedLockSystemStockage, FailedLockSystemStockage)
        assert createdFailedLockSystemStockage == self.failedLockSystemStockage

        with self.assertRaises(TypeError):
            FailedLockSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLockSystemStockage, attributeName, newValue)
            assert getattr(self.failedLockSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockSystemStockage, attributeName, badValue)
            assert getattr(self.failedLockSystemStockage, attributeName) == newValue

            self.failedLockSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLockSystemStockage, attributeName, newValue)
            self.failedLockSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLockSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedLockSystemStockage, attributeName)
            setattr(self.failedLockSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedLockSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedLockSystemStockage.check_attributes_conformity() == False
            assert self.failedLockSystemStockage.isConform == False
            assert str(self.failedLockSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedLockSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedLockSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedLockSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLockSystemStockage.set_target_from_instance(source) == True
        assert self.failedLockSystemStockage.targetId == 55
        assert self.failedLockSystemStockage.targetClassUuid == source.uuid
        assert self.failedLockSystemStockage.targetClassName == source.className
        assert self.failedLockSystemStockage.targetClassId == 12
        assert self.failedLockSystemStockage.targetClassCode == 0x120
        assert self.failedLockSystemStockage.targetComponentName == source.componentName
        assert self.failedLockSystemStockage.targetComponentType == source.componentType
        assert self.failedLockSystemStockage.targetSystemId == source.systemId
        assert self.failedLockSystemStockage.targetFolderPath == source.folderPath
        assert self.failedLockSystemStockage.targetFolderName == source.folderName
        assert self.failedLockSystemStockage.targetFolderSize == source.folderSize
        assert self.failedLockSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedLockSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLockSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLockSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedLockSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedLockSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedLockSystemStockage.set_target_from_instance(source) == False

        self.failedLockSystemStockage.lock()
        assert self.failedLockSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLockSystemStockage.set_target_from_component(source) == True
        assert self.failedLockSystemStockage.targetId == 55
        assert self.failedLockSystemStockage.targetClassUuid == source.uuid
        assert self.failedLockSystemStockage.targetClassName == source.className
        assert self.failedLockSystemStockage.targetClassId == 12
        assert self.failedLockSystemStockage.targetClassCode == 0x120
        assert self.failedLockSystemStockage.targetComponentName == source.componentName
        assert self.failedLockSystemStockage.targetComponentType == source.componentType
        assert self.failedLockSystemStockage.targetSystemId == source.systemId
        assert self.failedLockSystemStockage.targetFolderPath == source.folderPath
        assert self.failedLockSystemStockage.targetFolderName == source.folderName
        assert self.failedLockSystemStockage.targetFolderSize == source.folderSize
        assert self.failedLockSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedLockSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLockSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLockSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedLockSystemStockage.set_target_from_component(badSource) == False
        assert self.failedLockSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedLockSystemStockage.set_target_from_component(source) == False

        self.failedLockSystemStockage.lock()
        assert self.failedLockSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedLockSystemStockage.set_target_from_folder(source) == True
        assert self.failedLockSystemStockage.targetId == 55
        assert self.failedLockSystemStockage.targetClassUuid == source.uuid
        assert self.failedLockSystemStockage.targetClassName == source.className
        assert self.failedLockSystemStockage.targetClassId == 12
        assert self.failedLockSystemStockage.targetClassCode == 0x120
        assert self.failedLockSystemStockage.targetComponentName == source.componentName
        assert self.failedLockSystemStockage.targetComponentType == source.componentType
        assert self.failedLockSystemStockage.targetSystemId == source.systemId
        assert self.failedLockSystemStockage.targetFolderPath == source.folderPath
        assert self.failedLockSystemStockage.targetFolderName == source.folderName
        assert self.failedLockSystemStockage.targetFolderSize == source.folderSize
        assert self.failedLockSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedLockSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLockSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLockSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedLockSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedLockSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedLockSystemStockage.set_target_from_folder(source) == False

        self.failedLockSystemStockage.lock()
        assert self.failedLockSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLockSystemStockage.update({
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
        assert self.failedLockSystemStockage.stateName == "isActive"
        assert self.failedLockSystemStockage.oldState == "old"
        assert self.failedLockSystemStockage.newState == "new"
        assert self.failedLockSystemStockage.targetFolderPath == "data/new"
        assert self.failedLockSystemStockage.targetFolderName == "new"
        assert self.failedLockSystemStockage.targetFolderSize == 200
        assert self.failedLockSystemStockage.targetFolderFileCount == 13
        assert self.failedLockSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedLockSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedLockSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedLockSystemStockage.targetComponentName == "new component"
        assert self.failedLockSystemStockage.targetComponentType == "soundCard"
        assert self.failedLockSystemStockage.targetSystemId == 8
        assert self.failedLockSystemStockage.targetId == 43
        assert self.failedLockSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedLockSystemStockage.targetClassName == "NewTarget"
        assert self.failedLockSystemStockage.targetClassId == 11
        assert self.failedLockSystemStockage.targetClassCode == 257
        assert self.failedLockSystemStockage.description == "updated"

        assert self.failedLockSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedLockSystemStockage.update("not_a_dict") == False
        assert self.failedLockSystemStockage.update({"readOnly": True}) == True
        assert self.failedLockSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLockSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedLockSystemStockage.checksum
        assert "checksum" not in self.failedLockSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLockSystemStockage(readOnly=False)
        assert target.from_dict(self.failedLockSystemStockage.to_dict()) == True
        assert target == self.failedLockSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLockSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLockSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLockSystemStockage)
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
        assert self.failedLockSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLockSystemStockage.uuid == "restored-uuid"
        assert self.failedLockSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLockSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLockSystemStockage.checksum
        assert self.failedLockSystemStockage.restore_identity({}) == False
        assert self.failedLockSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLockSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLockSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLockSystemStockage.clone()
            assert clone.uuid != self.failedLockSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLockSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLockSystemStockage = self.build_failedLockSystemStockage(readOnly=True)
        assert lockedFailedLockSystemStockage.unlock() == True
        assert lockedFailedLockSystemStockage.instanceVersion == 2
        assert lockedFailedLockSystemStockage.unlock() == False
        assert lockedFailedLockSystemStockage.instanceVersion == 2
