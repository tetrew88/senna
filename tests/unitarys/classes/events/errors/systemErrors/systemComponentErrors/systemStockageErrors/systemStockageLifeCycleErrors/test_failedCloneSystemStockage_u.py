"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCloneSystemStockage import *

class Test_failedCloneSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedCloneSystemStockage

            attribute:
                failedCloneSystemStockage: class to test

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

    def build_failedCloneSystemStockage(self, readOnly: bool = False):
        return FailedCloneSystemStockage(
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
            eventType="failedCloneSystemStockage",
            event="failed clone system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneSystemStockage",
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
            self.failedCloneSystemStockage = self.build_failedCloneSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCloneSystemStockage, FailedCloneSystemStockage)
        assert isinstance(self.failedCloneSystemStockage, SystemStockageLifeCycleError)
        assert isinstance(self.failedCloneSystemStockage, SystemStockageError)
        assert isinstance(self.failedCloneSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedCloneSystemStockage, FailedCloneFolder)
        assert isinstance(self.failedCloneSystemStockage, FolderLifeCycleError)
        assert isinstance(self.failedCloneSystemStockage, FolderError)
        assert isinstance(self.failedCloneSystemStockage, FolderEvent)
        assert isinstance(self.failedCloneSystemStockage, FailedCloneSystemComponent)
        assert isinstance(self.failedCloneSystemStockage, SystemComponentLifeCycleError)
        assert isinstance(self.failedCloneSystemStockage, SystemComponentError)
        assert isinstance(self.failedCloneSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedCloneSystemStockage, ClassLifeCycleError)
        assert isinstance(self.failedCloneSystemStockage, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneSystemStockage, ClassError)
        assert isinstance(self.failedCloneSystemStockage, ClassEvent)
        assert isinstance(self.failedCloneSystemStockage, Error)
        assert isinstance(self.failedCloneSystemStockage, Event)
        assert isinstance(self.failedCloneSystemStockage, MainClass)
        assert isinstance(self.failedCloneSystemStockage, Exception)

        assert self.failedCloneSystemStockage.id == 1
        assert self.failedCloneSystemStockage.targetFolderPath == "data/disk"
        assert self.failedCloneSystemStockage.targetFolderName == "disk"
        assert self.failedCloneSystemStockage.targetFolderSize == 100
        assert self.failedCloneSystemStockage.targetFolderFileCount == 12
        assert self.failedCloneSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedCloneSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedCloneSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedCloneSystemStockage.targetComponentName == "test component"
        assert self.failedCloneSystemStockage.targetComponentType == "graphicCard"
        assert self.failedCloneSystemStockage.targetSystemId == 7
        assert self.failedCloneSystemStockage.targetId == 42
        assert self.failedCloneSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCloneSystemStockage.targetClassName == "TestTarget"
        assert self.failedCloneSystemStockage.targetClassId == 10
        assert self.failedCloneSystemStockage.targetClassCode == 256
        assert self.failedCloneSystemStockage.eventType == "failedCloneSystemStockage"
        assert self.failedCloneSystemStockage.event == "failed clone system stockage"
        assert self.failedCloneSystemStockage.classType == "FailedCloneSystemStockage"
        assert self.failedCloneSystemStockage.className == "FailedCloneSystemStockage"
        assert self.failedCloneSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedCloneSystemStockage = FailedCloneSystemStockage()
        assert defaultFailedCloneSystemStockage.id == 0
        assert defaultFailedCloneSystemStockage.readOnly == True
        assert defaultFailedCloneSystemStockage.targetFolderPath == ""
        assert defaultFailedCloneSystemStockage.targetFolderName == ""
        assert defaultFailedCloneSystemStockage.targetFolderSize == -1
        assert defaultFailedCloneSystemStockage.targetFolderFileCount == -1
        assert defaultFailedCloneSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedCloneSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedCloneSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedCloneSystemStockage.targetComponentName == ""
        assert defaultFailedCloneSystemStockage.targetComponentType == ""
        assert defaultFailedCloneSystemStockage.targetSystemId == 0
        assert defaultFailedCloneSystemStockage.targetId == 0
        assert defaultFailedCloneSystemStockage.targetClassUuid == ""
        assert defaultFailedCloneSystemStockage.targetClassName == ""
        assert defaultFailedCloneSystemStockage.targetClassId == 0
        assert defaultFailedCloneSystemStockage.targetClassCode == 0
        assert defaultFailedCloneSystemStockage.eventType == "systemStockageLifeCycleError"
        assert defaultFailedCloneSystemStockage.event == "failed clone system stockage"
        assert defaultFailedCloneSystemStockage.eventCode == 500
        assert defaultFailedCloneSystemStockage.eventLevel == 2
        assert defaultFailedCloneSystemStockage.classType == "FailedCloneSystemStockage"
        assert defaultFailedCloneSystemStockage.className == "FailedCloneSystemStockage"
        assert defaultFailedCloneSystemStockage.isConform == True

        with self.assertRaises(FailedCloneSystemStockage):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(FailedCloneFolder):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(FailedCloneSystemComponent):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedCloneSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedCloneSystemStockage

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
                FailedCloneSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCloneSystemStockage.to_dict()
        createdFailedCloneSystemStockage = FailedCloneSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedCloneSystemStockage, FailedCloneSystemStockage)
        assert createdFailedCloneSystemStockage == self.failedCloneSystemStockage
        assert createdFailedCloneSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCloneSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCloneSystemStockage = FailedCloneSystemStockage.__init_from_json__(self.failedCloneSystemStockage.to_json())
        assert isinstance(createdFailedCloneSystemStockage, FailedCloneSystemStockage)
        assert createdFailedCloneSystemStockage == self.failedCloneSystemStockage

        with self.assertRaises(TypeError):
            FailedCloneSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCloneSystemStockage = FailedCloneSystemStockage.__init_from_bytes__(self.failedCloneSystemStockage.to_bytes())
        assert isinstance(createdFailedCloneSystemStockage, FailedCloneSystemStockage)
        assert createdFailedCloneSystemStockage == self.failedCloneSystemStockage

        with self.assertRaises(TypeError):
            FailedCloneSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCloneSystemStockage, attributeName, newValue)
            assert getattr(self.failedCloneSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneSystemStockage, attributeName, badValue)
            assert getattr(self.failedCloneSystemStockage, attributeName) == newValue

            self.failedCloneSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCloneSystemStockage, attributeName, newValue)
            self.failedCloneSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCloneSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedCloneSystemStockage, attributeName)
            setattr(self.failedCloneSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedCloneSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedCloneSystemStockage.check_attributes_conformity() == False
            assert self.failedCloneSystemStockage.isConform == False
            assert str(self.failedCloneSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedCloneSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedCloneSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedCloneSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCloneSystemStockage.set_target_from_instance(source) == True
        assert self.failedCloneSystemStockage.targetId == 55
        assert self.failedCloneSystemStockage.targetClassUuid == source.uuid
        assert self.failedCloneSystemStockage.targetClassName == source.className
        assert self.failedCloneSystemStockage.targetClassId == 12
        assert self.failedCloneSystemStockage.targetClassCode == 0x120
        assert self.failedCloneSystemStockage.targetComponentName == source.componentName
        assert self.failedCloneSystemStockage.targetComponentType == source.componentType
        assert self.failedCloneSystemStockage.targetSystemId == source.systemId
        assert self.failedCloneSystemStockage.targetFolderPath == source.folderPath
        assert self.failedCloneSystemStockage.targetFolderName == source.folderName
        assert self.failedCloneSystemStockage.targetFolderSize == source.folderSize
        assert self.failedCloneSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedCloneSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCloneSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCloneSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCloneSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedCloneSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedCloneSystemStockage.set_target_from_instance(source) == False

        self.failedCloneSystemStockage.lock()
        assert self.failedCloneSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCloneSystemStockage.set_target_from_component(source) == True
        assert self.failedCloneSystemStockage.targetId == 55
        assert self.failedCloneSystemStockage.targetClassUuid == source.uuid
        assert self.failedCloneSystemStockage.targetClassName == source.className
        assert self.failedCloneSystemStockage.targetClassId == 12
        assert self.failedCloneSystemStockage.targetClassCode == 0x120
        assert self.failedCloneSystemStockage.targetComponentName == source.componentName
        assert self.failedCloneSystemStockage.targetComponentType == source.componentType
        assert self.failedCloneSystemStockage.targetSystemId == source.systemId
        assert self.failedCloneSystemStockage.targetFolderPath == source.folderPath
        assert self.failedCloneSystemStockage.targetFolderName == source.folderName
        assert self.failedCloneSystemStockage.targetFolderSize == source.folderSize
        assert self.failedCloneSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedCloneSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCloneSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCloneSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCloneSystemStockage.set_target_from_component(badSource) == False
        assert self.failedCloneSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedCloneSystemStockage.set_target_from_component(source) == False

        self.failedCloneSystemStockage.lock()
        assert self.failedCloneSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedCloneSystemStockage.set_target_from_folder(source) == True
        assert self.failedCloneSystemStockage.targetId == 55
        assert self.failedCloneSystemStockage.targetClassUuid == source.uuid
        assert self.failedCloneSystemStockage.targetClassName == source.className
        assert self.failedCloneSystemStockage.targetClassId == 12
        assert self.failedCloneSystemStockage.targetClassCode == 0x120
        assert self.failedCloneSystemStockage.targetComponentName == source.componentName
        assert self.failedCloneSystemStockage.targetComponentType == source.componentType
        assert self.failedCloneSystemStockage.targetSystemId == source.systemId
        assert self.failedCloneSystemStockage.targetFolderPath == source.folderPath
        assert self.failedCloneSystemStockage.targetFolderName == source.folderName
        assert self.failedCloneSystemStockage.targetFolderSize == source.folderSize
        assert self.failedCloneSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedCloneSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCloneSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCloneSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCloneSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedCloneSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedCloneSystemStockage.set_target_from_folder(source) == False

        self.failedCloneSystemStockage.lock()
        assert self.failedCloneSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCloneSystemStockage.update({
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
        assert self.failedCloneSystemStockage.targetFolderPath == "data/new"
        assert self.failedCloneSystemStockage.targetFolderName == "new"
        assert self.failedCloneSystemStockage.targetFolderSize == 200
        assert self.failedCloneSystemStockage.targetFolderFileCount == 13
        assert self.failedCloneSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedCloneSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedCloneSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedCloneSystemStockage.targetComponentName == "new component"
        assert self.failedCloneSystemStockage.targetComponentType == "soundCard"
        assert self.failedCloneSystemStockage.targetSystemId == 8
        assert self.failedCloneSystemStockage.targetId == 43
        assert self.failedCloneSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedCloneSystemStockage.targetClassName == "NewTarget"
        assert self.failedCloneSystemStockage.targetClassId == 11
        assert self.failedCloneSystemStockage.targetClassCode == 257
        assert self.failedCloneSystemStockage.description == "updated"

        assert self.failedCloneSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedCloneSystemStockage.update("not_a_dict") == False
        assert self.failedCloneSystemStockage.update({"readOnly": True}) == True
        assert self.failedCloneSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCloneSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedCloneSystemStockage.checksum
        assert "checksum" not in self.failedCloneSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCloneSystemStockage(readOnly=False)
        assert target.from_dict(self.failedCloneSystemStockage.to_dict()) == True
        assert target == self.failedCloneSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCloneSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCloneSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCloneSystemStockage)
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
        assert self.failedCloneSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCloneSystemStockage.uuid == "restored-uuid"
        assert self.failedCloneSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCloneSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCloneSystemStockage.checksum
        assert self.failedCloneSystemStockage.restore_identity({}) == False
        assert self.failedCloneSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCloneSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCloneSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCloneSystemStockage.clone()
            assert clone.uuid != self.failedCloneSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCloneSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCloneSystemStockage = self.build_failedCloneSystemStockage(readOnly=True)
        assert lockedFailedCloneSystemStockage.unlock() == True
        assert lockedFailedCloneSystemStockage.instanceVersion == 2
        assert lockedFailedCloneSystemStockage.unlock() == False
        assert lockedFailedCloneSystemStockage.instanceVersion == 2
