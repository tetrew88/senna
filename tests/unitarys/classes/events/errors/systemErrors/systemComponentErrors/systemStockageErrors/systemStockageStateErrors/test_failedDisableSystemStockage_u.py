"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedDisableSystemStockage import *

class Test_failedDisableSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedDisableSystemStockage

            attribute:
                failedDisableSystemStockage: class to test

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

    def build_failedDisableSystemStockage(self, readOnly: bool = False):
        return FailedDisableSystemStockage(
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
            eventType="failedDisableSystemStockage",
            event="failed disable system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableSystemStockage",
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
            self.failedDisableSystemStockage = self.build_failedDisableSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDisableSystemStockage, FailedDisableSystemStockage)
        assert isinstance(self.failedDisableSystemStockage, SystemStockageStateError)
        assert isinstance(self.failedDisableSystemStockage, SystemStockageError)
        assert isinstance(self.failedDisableSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedDisableSystemStockage, FailedDisableFolder)
        assert isinstance(self.failedDisableSystemStockage, FolderStateError)
        assert isinstance(self.failedDisableSystemStockage, FolderError)
        assert isinstance(self.failedDisableSystemStockage, FolderEvent)
        assert isinstance(self.failedDisableSystemStockage, FailedDisableSystemComponent)
        assert isinstance(self.failedDisableSystemStockage, SystemComponentStateError)
        assert isinstance(self.failedDisableSystemStockage, SystemComponentError)
        assert isinstance(self.failedDisableSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedDisableSystemStockage, ClassStateError)
        assert isinstance(self.failedDisableSystemStockage, ClassStateEvent)
        assert isinstance(self.failedDisableSystemStockage, ClassError)
        assert isinstance(self.failedDisableSystemStockage, ClassEvent)
        assert isinstance(self.failedDisableSystemStockage, Error)
        assert isinstance(self.failedDisableSystemStockage, Event)
        assert isinstance(self.failedDisableSystemStockage, MainClass)
        assert isinstance(self.failedDisableSystemStockage, Exception)

        assert self.failedDisableSystemStockage.id == 1
        assert self.failedDisableSystemStockage.stateName == "readOnly"
        assert self.failedDisableSystemStockage.oldState == "False"
        assert self.failedDisableSystemStockage.newState == "True"
        assert self.failedDisableSystemStockage.targetFolderPath == "data/disk"
        assert self.failedDisableSystemStockage.targetFolderName == "disk"
        assert self.failedDisableSystemStockage.targetFolderSize == 100
        assert self.failedDisableSystemStockage.targetFolderFileCount == 12
        assert self.failedDisableSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedDisableSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedDisableSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedDisableSystemStockage.targetComponentName == "test component"
        assert self.failedDisableSystemStockage.targetComponentType == "graphicCard"
        assert self.failedDisableSystemStockage.targetSystemId == 7
        assert self.failedDisableSystemStockage.targetId == 42
        assert self.failedDisableSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDisableSystemStockage.targetClassName == "TestTarget"
        assert self.failedDisableSystemStockage.targetClassId == 10
        assert self.failedDisableSystemStockage.targetClassCode == 256
        assert self.failedDisableSystemStockage.eventType == "failedDisableSystemStockage"
        assert self.failedDisableSystemStockage.event == "failed disable system stockage"
        assert self.failedDisableSystemStockage.classType == "FailedDisableSystemStockage"
        assert self.failedDisableSystemStockage.className == "FailedDisableSystemStockage"
        assert self.failedDisableSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedDisableSystemStockage = FailedDisableSystemStockage()
        assert defaultFailedDisableSystemStockage.id == 0
        assert defaultFailedDisableSystemStockage.readOnly == True
        assert defaultFailedDisableSystemStockage.stateName == "isActive"
        assert defaultFailedDisableSystemStockage.oldState == "True"
        assert defaultFailedDisableSystemStockage.newState == "False"
        assert defaultFailedDisableSystemStockage.targetFolderPath == ""
        assert defaultFailedDisableSystemStockage.targetFolderName == ""
        assert defaultFailedDisableSystemStockage.targetFolderSize == -1
        assert defaultFailedDisableSystemStockage.targetFolderFileCount == -1
        assert defaultFailedDisableSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedDisableSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedDisableSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedDisableSystemStockage.targetComponentName == ""
        assert defaultFailedDisableSystemStockage.targetComponentType == ""
        assert defaultFailedDisableSystemStockage.targetSystemId == 0
        assert defaultFailedDisableSystemStockage.targetId == 0
        assert defaultFailedDisableSystemStockage.targetClassUuid == ""
        assert defaultFailedDisableSystemStockage.targetClassName == ""
        assert defaultFailedDisableSystemStockage.targetClassId == 0
        assert defaultFailedDisableSystemStockage.targetClassCode == 0
        assert defaultFailedDisableSystemStockage.eventType == "systemStockageStateError"
        assert defaultFailedDisableSystemStockage.event == "failed disable system stockage"
        assert defaultFailedDisableSystemStockage.eventCode == 500
        assert defaultFailedDisableSystemStockage.eventLevel == 2
        assert defaultFailedDisableSystemStockage.classType == "FailedDisableSystemStockage"
        assert defaultFailedDisableSystemStockage.className == "FailedDisableSystemStockage"
        assert defaultFailedDisableSystemStockage.isConform == True

        with self.assertRaises(FailedDisableSystemStockage):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(FailedDisableFolder):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(FolderStateError):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(FailedDisableSystemComponent):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(ClassStateError):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedDisableSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedDisableSystemStockage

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
                FailedDisableSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDisableSystemStockage.to_dict()
        createdFailedDisableSystemStockage = FailedDisableSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedDisableSystemStockage, FailedDisableSystemStockage)
        assert createdFailedDisableSystemStockage == self.failedDisableSystemStockage
        assert createdFailedDisableSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDisableSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDisableSystemStockage = FailedDisableSystemStockage.__init_from_json__(self.failedDisableSystemStockage.to_json())
        assert isinstance(createdFailedDisableSystemStockage, FailedDisableSystemStockage)
        assert createdFailedDisableSystemStockage == self.failedDisableSystemStockage

        with self.assertRaises(TypeError):
            FailedDisableSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDisableSystemStockage = FailedDisableSystemStockage.__init_from_bytes__(self.failedDisableSystemStockage.to_bytes())
        assert isinstance(createdFailedDisableSystemStockage, FailedDisableSystemStockage)
        assert createdFailedDisableSystemStockage == self.failedDisableSystemStockage

        with self.assertRaises(TypeError):
            FailedDisableSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedDisableSystemStockage, attributeName, newValue)
            assert getattr(self.failedDisableSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDisableSystemStockage, attributeName, badValue)
            assert getattr(self.failedDisableSystemStockage, attributeName) == newValue

            self.failedDisableSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDisableSystemStockage, attributeName, newValue)
            self.failedDisableSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDisableSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedDisableSystemStockage, attributeName)
            setattr(self.failedDisableSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedDisableSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedDisableSystemStockage.check_attributes_conformity() == False
            assert self.failedDisableSystemStockage.isConform == False
            assert str(self.failedDisableSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedDisableSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedDisableSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedDisableSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDisableSystemStockage.set_target_from_instance(source) == True
        assert self.failedDisableSystemStockage.targetId == 55
        assert self.failedDisableSystemStockage.targetClassUuid == source.uuid
        assert self.failedDisableSystemStockage.targetClassName == source.className
        assert self.failedDisableSystemStockage.targetClassId == 12
        assert self.failedDisableSystemStockage.targetClassCode == 0x120
        assert self.failedDisableSystemStockage.targetComponentName == source.componentName
        assert self.failedDisableSystemStockage.targetComponentType == source.componentType
        assert self.failedDisableSystemStockage.targetSystemId == source.systemId
        assert self.failedDisableSystemStockage.targetFolderPath == source.folderPath
        assert self.failedDisableSystemStockage.targetFolderName == source.folderName
        assert self.failedDisableSystemStockage.targetFolderSize == source.folderSize
        assert self.failedDisableSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedDisableSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDisableSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDisableSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedDisableSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedDisableSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedDisableSystemStockage.set_target_from_instance(source) == False

        self.failedDisableSystemStockage.lock()
        assert self.failedDisableSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDisableSystemStockage.set_target_from_component(source) == True
        assert self.failedDisableSystemStockage.targetId == 55
        assert self.failedDisableSystemStockage.targetClassUuid == source.uuid
        assert self.failedDisableSystemStockage.targetClassName == source.className
        assert self.failedDisableSystemStockage.targetClassId == 12
        assert self.failedDisableSystemStockage.targetClassCode == 0x120
        assert self.failedDisableSystemStockage.targetComponentName == source.componentName
        assert self.failedDisableSystemStockage.targetComponentType == source.componentType
        assert self.failedDisableSystemStockage.targetSystemId == source.systemId
        assert self.failedDisableSystemStockage.targetFolderPath == source.folderPath
        assert self.failedDisableSystemStockage.targetFolderName == source.folderName
        assert self.failedDisableSystemStockage.targetFolderSize == source.folderSize
        assert self.failedDisableSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedDisableSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDisableSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDisableSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedDisableSystemStockage.set_target_from_component(badSource) == False
        assert self.failedDisableSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedDisableSystemStockage.set_target_from_component(source) == False

        self.failedDisableSystemStockage.lock()
        assert self.failedDisableSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedDisableSystemStockage.set_target_from_folder(source) == True
        assert self.failedDisableSystemStockage.targetId == 55
        assert self.failedDisableSystemStockage.targetClassUuid == source.uuid
        assert self.failedDisableSystemStockage.targetClassName == source.className
        assert self.failedDisableSystemStockage.targetClassId == 12
        assert self.failedDisableSystemStockage.targetClassCode == 0x120
        assert self.failedDisableSystemStockage.targetComponentName == source.componentName
        assert self.failedDisableSystemStockage.targetComponentType == source.componentType
        assert self.failedDisableSystemStockage.targetSystemId == source.systemId
        assert self.failedDisableSystemStockage.targetFolderPath == source.folderPath
        assert self.failedDisableSystemStockage.targetFolderName == source.folderName
        assert self.failedDisableSystemStockage.targetFolderSize == source.folderSize
        assert self.failedDisableSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedDisableSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDisableSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDisableSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedDisableSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedDisableSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedDisableSystemStockage.set_target_from_folder(source) == False

        self.failedDisableSystemStockage.lock()
        assert self.failedDisableSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDisableSystemStockage.update({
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
        assert self.failedDisableSystemStockage.stateName == "isActive"
        assert self.failedDisableSystemStockage.oldState == "old"
        assert self.failedDisableSystemStockage.newState == "new"
        assert self.failedDisableSystemStockage.targetFolderPath == "data/new"
        assert self.failedDisableSystemStockage.targetFolderName == "new"
        assert self.failedDisableSystemStockage.targetFolderSize == 200
        assert self.failedDisableSystemStockage.targetFolderFileCount == 13
        assert self.failedDisableSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedDisableSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedDisableSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedDisableSystemStockage.targetComponentName == "new component"
        assert self.failedDisableSystemStockage.targetComponentType == "soundCard"
        assert self.failedDisableSystemStockage.targetSystemId == 8
        assert self.failedDisableSystemStockage.targetId == 43
        assert self.failedDisableSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedDisableSystemStockage.targetClassName == "NewTarget"
        assert self.failedDisableSystemStockage.targetClassId == 11
        assert self.failedDisableSystemStockage.targetClassCode == 257
        assert self.failedDisableSystemStockage.description == "updated"

        assert self.failedDisableSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedDisableSystemStockage.update("not_a_dict") == False
        assert self.failedDisableSystemStockage.update({"readOnly": True}) == True
        assert self.failedDisableSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDisableSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedDisableSystemStockage.checksum
        assert "checksum" not in self.failedDisableSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDisableSystemStockage(readOnly=False)
        assert target.from_dict(self.failedDisableSystemStockage.to_dict()) == True
        assert target == self.failedDisableSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDisableSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDisableSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDisableSystemStockage)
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
        assert self.failedDisableSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDisableSystemStockage.uuid == "restored-uuid"
        assert self.failedDisableSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDisableSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDisableSystemStockage.checksum
        assert self.failedDisableSystemStockage.restore_identity({}) == False
        assert self.failedDisableSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDisableSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDisableSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDisableSystemStockage.clone()
            assert clone.uuid != self.failedDisableSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDisableSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDisableSystemStockage = self.build_failedDisableSystemStockage(readOnly=True)
        assert lockedFailedDisableSystemStockage.unlock() == True
        assert lockedFailedDisableSystemStockage.instanceVersion == 2
        assert lockedFailedDisableSystemStockage.unlock() == False
        assert lockedFailedDisableSystemStockage.instanceVersion == 2
