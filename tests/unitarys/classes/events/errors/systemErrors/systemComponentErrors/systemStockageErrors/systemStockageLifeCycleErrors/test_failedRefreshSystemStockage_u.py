"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedRefreshSystemStockage import *

class Test_failedRefreshSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedRefreshSystemStockage

            attribute:
                failedRefreshSystemStockage: class to test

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

    def build_failedRefreshSystemStockage(self, readOnly: bool = False):
        return FailedRefreshSystemStockage(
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
            eventType="failedRefreshSystemStockage",
            event="failed refresh system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshSystemStockage",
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
            self.failedRefreshSystemStockage = self.build_failedRefreshSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRefreshSystemStockage, FailedRefreshSystemStockage)
        assert isinstance(self.failedRefreshSystemStockage, SystemStockageLifeCycleError)
        assert isinstance(self.failedRefreshSystemStockage, SystemStockageError)
        assert isinstance(self.failedRefreshSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedRefreshSystemStockage, FolderLifeCycleError)
        assert isinstance(self.failedRefreshSystemStockage, FolderError)
        assert isinstance(self.failedRefreshSystemStockage, FolderEvent)
        assert isinstance(self.failedRefreshSystemStockage, FailedRefreshSystemComponent)
        assert isinstance(self.failedRefreshSystemStockage, SystemComponentLifeCycleError)
        assert isinstance(self.failedRefreshSystemStockage, SystemComponentError)
        assert isinstance(self.failedRefreshSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedRefreshSystemStockage, ClassLifeCycleError)
        assert isinstance(self.failedRefreshSystemStockage, ClassLifeCycleEvent)
        assert isinstance(self.failedRefreshSystemStockage, ClassError)
        assert isinstance(self.failedRefreshSystemStockage, ClassEvent)
        assert isinstance(self.failedRefreshSystemStockage, Error)
        assert isinstance(self.failedRefreshSystemStockage, Event)
        assert isinstance(self.failedRefreshSystemStockage, MainClass)
        assert isinstance(self.failedRefreshSystemStockage, Exception)

        assert self.failedRefreshSystemStockage.id == 1
        assert self.failedRefreshSystemStockage.targetFolderPath == "data/disk"
        assert self.failedRefreshSystemStockage.targetFolderName == "disk"
        assert self.failedRefreshSystemStockage.targetFolderSize == 100
        assert self.failedRefreshSystemStockage.targetFolderFileCount == 12
        assert self.failedRefreshSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedRefreshSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedRefreshSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedRefreshSystemStockage.targetComponentName == "test component"
        assert self.failedRefreshSystemStockage.targetComponentType == "graphicCard"
        assert self.failedRefreshSystemStockage.targetSystemId == 7
        assert self.failedRefreshSystemStockage.targetId == 42
        assert self.failedRefreshSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRefreshSystemStockage.targetClassName == "TestTarget"
        assert self.failedRefreshSystemStockage.targetClassId == 10
        assert self.failedRefreshSystemStockage.targetClassCode == 256
        assert self.failedRefreshSystemStockage.eventType == "failedRefreshSystemStockage"
        assert self.failedRefreshSystemStockage.event == "failed refresh system stockage"
        assert self.failedRefreshSystemStockage.classType == "FailedRefreshSystemStockage"
        assert self.failedRefreshSystemStockage.className == "FailedRefreshSystemStockage"
        assert self.failedRefreshSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedRefreshSystemStockage = FailedRefreshSystemStockage()
        assert defaultFailedRefreshSystemStockage.id == 0
        assert defaultFailedRefreshSystemStockage.readOnly == True
        assert defaultFailedRefreshSystemStockage.targetFolderPath == ""
        assert defaultFailedRefreshSystemStockage.targetFolderName == ""
        assert defaultFailedRefreshSystemStockage.targetFolderSize == -1
        assert defaultFailedRefreshSystemStockage.targetFolderFileCount == -1
        assert defaultFailedRefreshSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedRefreshSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedRefreshSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedRefreshSystemStockage.targetComponentName == ""
        assert defaultFailedRefreshSystemStockage.targetComponentType == ""
        assert defaultFailedRefreshSystemStockage.targetSystemId == 0
        assert defaultFailedRefreshSystemStockage.targetId == 0
        assert defaultFailedRefreshSystemStockage.targetClassUuid == ""
        assert defaultFailedRefreshSystemStockage.targetClassName == ""
        assert defaultFailedRefreshSystemStockage.targetClassId == 0
        assert defaultFailedRefreshSystemStockage.targetClassCode == 0
        assert defaultFailedRefreshSystemStockage.eventType == "systemStockageLifeCycleError"
        assert defaultFailedRefreshSystemStockage.event == "failed refresh system stockage"
        assert defaultFailedRefreshSystemStockage.eventCode == 500
        assert defaultFailedRefreshSystemStockage.eventLevel == 2
        assert defaultFailedRefreshSystemStockage.classType == "FailedRefreshSystemStockage"
        assert defaultFailedRefreshSystemStockage.className == "FailedRefreshSystemStockage"
        assert defaultFailedRefreshSystemStockage.isConform == True

        with self.assertRaises(FailedRefreshSystemStockage):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(FailedRefreshSystemComponent):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedRefreshSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedRefreshSystemStockage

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
                FailedRefreshSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRefreshSystemStockage.to_dict()
        createdFailedRefreshSystemStockage = FailedRefreshSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedRefreshSystemStockage, FailedRefreshSystemStockage)
        assert createdFailedRefreshSystemStockage == self.failedRefreshSystemStockage
        assert createdFailedRefreshSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRefreshSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRefreshSystemStockage = FailedRefreshSystemStockage.__init_from_json__(self.failedRefreshSystemStockage.to_json())
        assert isinstance(createdFailedRefreshSystemStockage, FailedRefreshSystemStockage)
        assert createdFailedRefreshSystemStockage == self.failedRefreshSystemStockage

        with self.assertRaises(TypeError):
            FailedRefreshSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRefreshSystemStockage = FailedRefreshSystemStockage.__init_from_bytes__(self.failedRefreshSystemStockage.to_bytes())
        assert isinstance(createdFailedRefreshSystemStockage, FailedRefreshSystemStockage)
        assert createdFailedRefreshSystemStockage == self.failedRefreshSystemStockage

        with self.assertRaises(TypeError):
            FailedRefreshSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRefreshSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRefreshSystemStockage, attributeName, newValue)
            assert getattr(self.failedRefreshSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRefreshSystemStockage, attributeName, badValue)
            assert getattr(self.failedRefreshSystemStockage, attributeName) == newValue

            self.failedRefreshSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRefreshSystemStockage, attributeName, newValue)
            self.failedRefreshSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRefreshSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedRefreshSystemStockage, attributeName)
            setattr(self.failedRefreshSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedRefreshSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedRefreshSystemStockage.check_attributes_conformity() == False
            assert self.failedRefreshSystemStockage.isConform == False
            assert str(self.failedRefreshSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedRefreshSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedRefreshSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedRefreshSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRefreshSystemStockage.set_target_from_instance(source) == True
        assert self.failedRefreshSystemStockage.targetId == 55
        assert self.failedRefreshSystemStockage.targetClassUuid == source.uuid
        assert self.failedRefreshSystemStockage.targetClassName == source.className
        assert self.failedRefreshSystemStockage.targetClassId == 12
        assert self.failedRefreshSystemStockage.targetClassCode == 0x120
        assert self.failedRefreshSystemStockage.targetComponentName == source.componentName
        assert self.failedRefreshSystemStockage.targetComponentType == source.componentType
        assert self.failedRefreshSystemStockage.targetSystemId == source.systemId
        assert self.failedRefreshSystemStockage.targetFolderPath == source.folderPath
        assert self.failedRefreshSystemStockage.targetFolderName == source.folderName
        assert self.failedRefreshSystemStockage.targetFolderSize == source.folderSize
        assert self.failedRefreshSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedRefreshSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRefreshSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRefreshSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRefreshSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedRefreshSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedRefreshSystemStockage.set_target_from_instance(source) == False

        self.failedRefreshSystemStockage.lock()
        assert self.failedRefreshSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRefreshSystemStockage.set_target_from_component(source) == True
        assert self.failedRefreshSystemStockage.targetId == 55
        assert self.failedRefreshSystemStockage.targetClassUuid == source.uuid
        assert self.failedRefreshSystemStockage.targetClassName == source.className
        assert self.failedRefreshSystemStockage.targetClassId == 12
        assert self.failedRefreshSystemStockage.targetClassCode == 0x120
        assert self.failedRefreshSystemStockage.targetComponentName == source.componentName
        assert self.failedRefreshSystemStockage.targetComponentType == source.componentType
        assert self.failedRefreshSystemStockage.targetSystemId == source.systemId
        assert self.failedRefreshSystemStockage.targetFolderPath == source.folderPath
        assert self.failedRefreshSystemStockage.targetFolderName == source.folderName
        assert self.failedRefreshSystemStockage.targetFolderSize == source.folderSize
        assert self.failedRefreshSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedRefreshSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRefreshSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRefreshSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRefreshSystemStockage.set_target_from_component(badSource) == False
        assert self.failedRefreshSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedRefreshSystemStockage.set_target_from_component(source) == False

        self.failedRefreshSystemStockage.lock()
        assert self.failedRefreshSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedRefreshSystemStockage.set_target_from_folder(source) == True
        assert self.failedRefreshSystemStockage.targetId == 55
        assert self.failedRefreshSystemStockage.targetClassUuid == source.uuid
        assert self.failedRefreshSystemStockage.targetClassName == source.className
        assert self.failedRefreshSystemStockage.targetClassId == 12
        assert self.failedRefreshSystemStockage.targetClassCode == 0x120
        assert self.failedRefreshSystemStockage.targetComponentName == source.componentName
        assert self.failedRefreshSystemStockage.targetComponentType == source.componentType
        assert self.failedRefreshSystemStockage.targetSystemId == source.systemId
        assert self.failedRefreshSystemStockage.targetFolderPath == source.folderPath
        assert self.failedRefreshSystemStockage.targetFolderName == source.folderName
        assert self.failedRefreshSystemStockage.targetFolderSize == source.folderSize
        assert self.failedRefreshSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedRefreshSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRefreshSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRefreshSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRefreshSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedRefreshSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedRefreshSystemStockage.set_target_from_folder(source) == False

        self.failedRefreshSystemStockage.lock()
        assert self.failedRefreshSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRefreshSystemStockage.update({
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
        assert self.failedRefreshSystemStockage.targetFolderPath == "data/new"
        assert self.failedRefreshSystemStockage.targetFolderName == "new"
        assert self.failedRefreshSystemStockage.targetFolderSize == 200
        assert self.failedRefreshSystemStockage.targetFolderFileCount == 13
        assert self.failedRefreshSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedRefreshSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedRefreshSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedRefreshSystemStockage.targetComponentName == "new component"
        assert self.failedRefreshSystemStockage.targetComponentType == "soundCard"
        assert self.failedRefreshSystemStockage.targetSystemId == 8
        assert self.failedRefreshSystemStockage.targetId == 43
        assert self.failedRefreshSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedRefreshSystemStockage.targetClassName == "NewTarget"
        assert self.failedRefreshSystemStockage.targetClassId == 11
        assert self.failedRefreshSystemStockage.targetClassCode == 257
        assert self.failedRefreshSystemStockage.description == "updated"

        assert self.failedRefreshSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedRefreshSystemStockage.update("not_a_dict") == False
        assert self.failedRefreshSystemStockage.update({"readOnly": True}) == True
        assert self.failedRefreshSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRefreshSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedRefreshSystemStockage.checksum
        assert "checksum" not in self.failedRefreshSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRefreshSystemStockage(readOnly=False)
        assert target.from_dict(self.failedRefreshSystemStockage.to_dict()) == True
        assert target == self.failedRefreshSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRefreshSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRefreshSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRefreshSystemStockage)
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
        assert self.failedRefreshSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRefreshSystemStockage.uuid == "restored-uuid"
        assert self.failedRefreshSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRefreshSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRefreshSystemStockage.checksum
        assert self.failedRefreshSystemStockage.restore_identity({}) == False
        assert self.failedRefreshSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRefreshSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRefreshSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRefreshSystemStockage.clone()
            assert clone.uuid != self.failedRefreshSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRefreshSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRefreshSystemStockage = self.build_failedRefreshSystemStockage(readOnly=True)
        assert lockedFailedRefreshSystemStockage.unlock() == True
        assert lockedFailedRefreshSystemStockage.instanceVersion == 2
        assert lockedFailedRefreshSystemStockage.unlock() == False
        assert lockedFailedRefreshSystemStockage.instanceVersion == 2
