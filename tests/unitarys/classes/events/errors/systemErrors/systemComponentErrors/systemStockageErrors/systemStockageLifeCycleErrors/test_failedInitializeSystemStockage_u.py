"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedInitializeSystemStockage import *

class Test_failedInitializeSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedInitializeSystemStockage

            attribute:
                failedInitializeSystemStockage: class to test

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

    def build_failedInitializeSystemStockage(self, readOnly: bool = False):
        return FailedInitializeSystemStockage(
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
            eventType="failedInitializeSystemStockage",
            event="failed initialize system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeSystemStockage",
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
            self.failedInitializeSystemStockage = self.build_failedInitializeSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInitializeSystemStockage, FailedInitializeSystemStockage)
        assert isinstance(self.failedInitializeSystemStockage, SystemStockageLifeCycleError)
        assert isinstance(self.failedInitializeSystemStockage, SystemStockageError)
        assert isinstance(self.failedInitializeSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedInitializeSystemStockage, FailedInitializeFolder)
        assert isinstance(self.failedInitializeSystemStockage, FolderLifeCycleError)
        assert isinstance(self.failedInitializeSystemStockage, FolderError)
        assert isinstance(self.failedInitializeSystemStockage, FolderEvent)
        assert isinstance(self.failedInitializeSystemStockage, FailedInitializeSystemComponent)
        assert isinstance(self.failedInitializeSystemStockage, SystemComponentLifeCycleError)
        assert isinstance(self.failedInitializeSystemStockage, SystemComponentError)
        assert isinstance(self.failedInitializeSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedInitializeSystemStockage, ClassLifeCycleError)
        assert isinstance(self.failedInitializeSystemStockage, ClassLifeCycleEvent)
        assert isinstance(self.failedInitializeSystemStockage, ClassError)
        assert isinstance(self.failedInitializeSystemStockage, ClassEvent)
        assert isinstance(self.failedInitializeSystemStockage, Error)
        assert isinstance(self.failedInitializeSystemStockage, Event)
        assert isinstance(self.failedInitializeSystemStockage, MainClass)
        assert isinstance(self.failedInitializeSystemStockage, Exception)

        assert self.failedInitializeSystemStockage.id == 1
        assert self.failedInitializeSystemStockage.targetFolderPath == "data/disk"
        assert self.failedInitializeSystemStockage.targetFolderName == "disk"
        assert self.failedInitializeSystemStockage.targetFolderSize == 100
        assert self.failedInitializeSystemStockage.targetFolderFileCount == 12
        assert self.failedInitializeSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedInitializeSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedInitializeSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedInitializeSystemStockage.targetComponentName == "test component"
        assert self.failedInitializeSystemStockage.targetComponentType == "graphicCard"
        assert self.failedInitializeSystemStockage.targetSystemId == 7
        assert self.failedInitializeSystemStockage.targetId == 42
        assert self.failedInitializeSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInitializeSystemStockage.targetClassName == "TestTarget"
        assert self.failedInitializeSystemStockage.targetClassId == 10
        assert self.failedInitializeSystemStockage.targetClassCode == 256
        assert self.failedInitializeSystemStockage.eventType == "failedInitializeSystemStockage"
        assert self.failedInitializeSystemStockage.event == "failed initialize system stockage"
        assert self.failedInitializeSystemStockage.classType == "FailedInitializeSystemStockage"
        assert self.failedInitializeSystemStockage.className == "FailedInitializeSystemStockage"
        assert self.failedInitializeSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedInitializeSystemStockage = FailedInitializeSystemStockage()
        assert defaultFailedInitializeSystemStockage.id == 0
        assert defaultFailedInitializeSystemStockage.readOnly == True
        assert defaultFailedInitializeSystemStockage.targetFolderPath == ""
        assert defaultFailedInitializeSystemStockage.targetFolderName == ""
        assert defaultFailedInitializeSystemStockage.targetFolderSize == -1
        assert defaultFailedInitializeSystemStockage.targetFolderFileCount == -1
        assert defaultFailedInitializeSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedInitializeSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedInitializeSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedInitializeSystemStockage.targetComponentName == ""
        assert defaultFailedInitializeSystemStockage.targetComponentType == ""
        assert defaultFailedInitializeSystemStockage.targetSystemId == 0
        assert defaultFailedInitializeSystemStockage.targetId == 0
        assert defaultFailedInitializeSystemStockage.targetClassUuid == ""
        assert defaultFailedInitializeSystemStockage.targetClassName == ""
        assert defaultFailedInitializeSystemStockage.targetClassId == 0
        assert defaultFailedInitializeSystemStockage.targetClassCode == 0
        assert defaultFailedInitializeSystemStockage.eventType == "systemStockageLifeCycleError"
        assert defaultFailedInitializeSystemStockage.event == "failed initialize system stockage"
        assert defaultFailedInitializeSystemStockage.eventCode == 500
        assert defaultFailedInitializeSystemStockage.eventLevel == 2
        assert defaultFailedInitializeSystemStockage.classType == "FailedInitializeSystemStockage"
        assert defaultFailedInitializeSystemStockage.className == "FailedInitializeSystemStockage"
        assert defaultFailedInitializeSystemStockage.isConform == True

        with self.assertRaises(FailedInitializeSystemStockage):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(FailedInitializeFolder):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(FailedInitializeSystemComponent):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedInitializeSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedInitializeSystemStockage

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
                FailedInitializeSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInitializeSystemStockage.to_dict()
        createdFailedInitializeSystemStockage = FailedInitializeSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedInitializeSystemStockage, FailedInitializeSystemStockage)
        assert createdFailedInitializeSystemStockage == self.failedInitializeSystemStockage
        assert createdFailedInitializeSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInitializeSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInitializeSystemStockage = FailedInitializeSystemStockage.__init_from_json__(self.failedInitializeSystemStockage.to_json())
        assert isinstance(createdFailedInitializeSystemStockage, FailedInitializeSystemStockage)
        assert createdFailedInitializeSystemStockage == self.failedInitializeSystemStockage

        with self.assertRaises(TypeError):
            FailedInitializeSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInitializeSystemStockage = FailedInitializeSystemStockage.__init_from_bytes__(self.failedInitializeSystemStockage.to_bytes())
        assert isinstance(createdFailedInitializeSystemStockage, FailedInitializeSystemStockage)
        assert createdFailedInitializeSystemStockage == self.failedInitializeSystemStockage

        with self.assertRaises(TypeError):
            FailedInitializeSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInitializeSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInitializeSystemStockage, attributeName, newValue)
            assert getattr(self.failedInitializeSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInitializeSystemStockage, attributeName, badValue)
            assert getattr(self.failedInitializeSystemStockage, attributeName) == newValue

            self.failedInitializeSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInitializeSystemStockage, attributeName, newValue)
            self.failedInitializeSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInitializeSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedInitializeSystemStockage, attributeName)
            setattr(self.failedInitializeSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedInitializeSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedInitializeSystemStockage.check_attributes_conformity() == False
            assert self.failedInitializeSystemStockage.isConform == False
            assert str(self.failedInitializeSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedInitializeSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedInitializeSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedInitializeSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInitializeSystemStockage.set_target_from_instance(source) == True
        assert self.failedInitializeSystemStockage.targetId == 55
        assert self.failedInitializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedInitializeSystemStockage.targetClassName == source.className
        assert self.failedInitializeSystemStockage.targetClassId == 12
        assert self.failedInitializeSystemStockage.targetClassCode == 0x120
        assert self.failedInitializeSystemStockage.targetComponentName == source.componentName
        assert self.failedInitializeSystemStockage.targetComponentType == source.componentType
        assert self.failedInitializeSystemStockage.targetSystemId == source.systemId
        assert self.failedInitializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedInitializeSystemStockage.targetFolderName == source.folderName
        assert self.failedInitializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedInitializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedInitializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInitializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInitializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedInitializeSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedInitializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedInitializeSystemStockage.set_target_from_instance(source) == False

        self.failedInitializeSystemStockage.lock()
        assert self.failedInitializeSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInitializeSystemStockage.set_target_from_component(source) == True
        assert self.failedInitializeSystemStockage.targetId == 55
        assert self.failedInitializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedInitializeSystemStockage.targetClassName == source.className
        assert self.failedInitializeSystemStockage.targetClassId == 12
        assert self.failedInitializeSystemStockage.targetClassCode == 0x120
        assert self.failedInitializeSystemStockage.targetComponentName == source.componentName
        assert self.failedInitializeSystemStockage.targetComponentType == source.componentType
        assert self.failedInitializeSystemStockage.targetSystemId == source.systemId
        assert self.failedInitializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedInitializeSystemStockage.targetFolderName == source.folderName
        assert self.failedInitializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedInitializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedInitializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInitializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInitializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedInitializeSystemStockage.set_target_from_component(badSource) == False
        assert self.failedInitializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedInitializeSystemStockage.set_target_from_component(source) == False

        self.failedInitializeSystemStockage.lock()
        assert self.failedInitializeSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedInitializeSystemStockage.set_target_from_folder(source) == True
        assert self.failedInitializeSystemStockage.targetId == 55
        assert self.failedInitializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedInitializeSystemStockage.targetClassName == source.className
        assert self.failedInitializeSystemStockage.targetClassId == 12
        assert self.failedInitializeSystemStockage.targetClassCode == 0x120
        assert self.failedInitializeSystemStockage.targetComponentName == source.componentName
        assert self.failedInitializeSystemStockage.targetComponentType == source.componentType
        assert self.failedInitializeSystemStockage.targetSystemId == source.systemId
        assert self.failedInitializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedInitializeSystemStockage.targetFolderName == source.folderName
        assert self.failedInitializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedInitializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedInitializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInitializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInitializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedInitializeSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedInitializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedInitializeSystemStockage.set_target_from_folder(source) == False

        self.failedInitializeSystemStockage.lock()
        assert self.failedInitializeSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInitializeSystemStockage.update({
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
        assert self.failedInitializeSystemStockage.targetFolderPath == "data/new"
        assert self.failedInitializeSystemStockage.targetFolderName == "new"
        assert self.failedInitializeSystemStockage.targetFolderSize == 200
        assert self.failedInitializeSystemStockage.targetFolderFileCount == 13
        assert self.failedInitializeSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedInitializeSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedInitializeSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedInitializeSystemStockage.targetComponentName == "new component"
        assert self.failedInitializeSystemStockage.targetComponentType == "soundCard"
        assert self.failedInitializeSystemStockage.targetSystemId == 8
        assert self.failedInitializeSystemStockage.targetId == 43
        assert self.failedInitializeSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedInitializeSystemStockage.targetClassName == "NewTarget"
        assert self.failedInitializeSystemStockage.targetClassId == 11
        assert self.failedInitializeSystemStockage.targetClassCode == 257
        assert self.failedInitializeSystemStockage.description == "updated"

        assert self.failedInitializeSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedInitializeSystemStockage.update("not_a_dict") == False
        assert self.failedInitializeSystemStockage.update({"readOnly": True}) == True
        assert self.failedInitializeSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInitializeSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedInitializeSystemStockage.checksum
        assert "checksum" not in self.failedInitializeSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInitializeSystemStockage(readOnly=False)
        assert target.from_dict(self.failedInitializeSystemStockage.to_dict()) == True
        assert target == self.failedInitializeSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInitializeSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInitializeSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInitializeSystemStockage)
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
        assert self.failedInitializeSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInitializeSystemStockage.uuid == "restored-uuid"
        assert self.failedInitializeSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInitializeSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInitializeSystemStockage.checksum
        assert self.failedInitializeSystemStockage.restore_identity({}) == False
        assert self.failedInitializeSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInitializeSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInitializeSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInitializeSystemStockage.clone()
            assert clone.uuid != self.failedInitializeSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInitializeSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInitializeSystemStockage = self.build_failedInitializeSystemStockage(readOnly=True)
        assert lockedFailedInitializeSystemStockage.unlock() == True
        assert lockedFailedInitializeSystemStockage.instanceVersion == 2
        assert lockedFailedInitializeSystemStockage.unlock() == False
        assert lockedFailedInitializeSystemStockage.instanceVersion == 2
