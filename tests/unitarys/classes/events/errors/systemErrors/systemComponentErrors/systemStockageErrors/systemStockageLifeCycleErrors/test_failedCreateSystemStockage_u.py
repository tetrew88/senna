"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCreateSystemStockage import *

class Test_failedCreateSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedCreateSystemStockage

            attribute:
                failedCreateSystemStockage: class to test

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

    def build_failedCreateSystemStockage(self, readOnly: bool = False):
        return FailedCreateSystemStockage(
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
            eventType="failedCreateSystemStockage",
            event="failed create system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCreateSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCreateSystemStockage",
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
            self.failedCreateSystemStockage = self.build_failedCreateSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCreateSystemStockage, FailedCreateSystemStockage)
        assert isinstance(self.failedCreateSystemStockage, SystemStockageLifeCycleError)
        assert isinstance(self.failedCreateSystemStockage, SystemStockageError)
        assert isinstance(self.failedCreateSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedCreateSystemStockage, FailedCreateFolder)
        assert isinstance(self.failedCreateSystemStockage, FolderLifeCycleError)
        assert isinstance(self.failedCreateSystemStockage, FolderError)
        assert isinstance(self.failedCreateSystemStockage, FolderEvent)
        assert isinstance(self.failedCreateSystemStockage, FailedCreateSystemComponent)
        assert isinstance(self.failedCreateSystemStockage, SystemComponentLifeCycleError)
        assert isinstance(self.failedCreateSystemStockage, SystemComponentError)
        assert isinstance(self.failedCreateSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedCreateSystemStockage, ClassLifeCycleError)
        assert isinstance(self.failedCreateSystemStockage, ClassLifeCycleEvent)
        assert isinstance(self.failedCreateSystemStockage, ClassError)
        assert isinstance(self.failedCreateSystemStockage, ClassEvent)
        assert isinstance(self.failedCreateSystemStockage, Error)
        assert isinstance(self.failedCreateSystemStockage, Event)
        assert isinstance(self.failedCreateSystemStockage, MainClass)
        assert isinstance(self.failedCreateSystemStockage, Exception)

        assert self.failedCreateSystemStockage.id == 1
        assert self.failedCreateSystemStockage.targetFolderPath == "data/disk"
        assert self.failedCreateSystemStockage.targetFolderName == "disk"
        assert self.failedCreateSystemStockage.targetFolderSize == 100
        assert self.failedCreateSystemStockage.targetFolderFileCount == 12
        assert self.failedCreateSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedCreateSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedCreateSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedCreateSystemStockage.targetComponentName == "test component"
        assert self.failedCreateSystemStockage.targetComponentType == "graphicCard"
        assert self.failedCreateSystemStockage.targetSystemId == 7
        assert self.failedCreateSystemStockage.targetId == 42
        assert self.failedCreateSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCreateSystemStockage.targetClassName == "TestTarget"
        assert self.failedCreateSystemStockage.targetClassId == 10
        assert self.failedCreateSystemStockage.targetClassCode == 256
        assert self.failedCreateSystemStockage.eventType == "failedCreateSystemStockage"
        assert self.failedCreateSystemStockage.event == "failed create system stockage"
        assert self.failedCreateSystemStockage.classType == "FailedCreateSystemStockage"
        assert self.failedCreateSystemStockage.className == "FailedCreateSystemStockage"
        assert self.failedCreateSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedCreateSystemStockage = FailedCreateSystemStockage()
        assert defaultFailedCreateSystemStockage.id == 0
        assert defaultFailedCreateSystemStockage.readOnly == True
        assert defaultFailedCreateSystemStockage.targetFolderPath == ""
        assert defaultFailedCreateSystemStockage.targetFolderName == ""
        assert defaultFailedCreateSystemStockage.targetFolderSize == -1
        assert defaultFailedCreateSystemStockage.targetFolderFileCount == -1
        assert defaultFailedCreateSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedCreateSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedCreateSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedCreateSystemStockage.targetComponentName == ""
        assert defaultFailedCreateSystemStockage.targetComponentType == ""
        assert defaultFailedCreateSystemStockage.targetSystemId == 0
        assert defaultFailedCreateSystemStockage.targetId == 0
        assert defaultFailedCreateSystemStockage.targetClassUuid == ""
        assert defaultFailedCreateSystemStockage.targetClassName == ""
        assert defaultFailedCreateSystemStockage.targetClassId == 0
        assert defaultFailedCreateSystemStockage.targetClassCode == 0
        assert defaultFailedCreateSystemStockage.eventType == "systemStockageLifeCycleError"
        assert defaultFailedCreateSystemStockage.event == "failed create system stockage"
        assert defaultFailedCreateSystemStockage.eventCode == 500
        assert defaultFailedCreateSystemStockage.eventLevel == 2
        assert defaultFailedCreateSystemStockage.classType == "FailedCreateSystemStockage"
        assert defaultFailedCreateSystemStockage.className == "FailedCreateSystemStockage"
        assert defaultFailedCreateSystemStockage.isConform == True

        with self.assertRaises(FailedCreateSystemStockage):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(FailedCreateFolder):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(FailedCreateSystemComponent):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedCreateSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedCreateSystemStockage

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
                FailedCreateSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCreateSystemStockage.to_dict()
        createdFailedCreateSystemStockage = FailedCreateSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedCreateSystemStockage, FailedCreateSystemStockage)
        assert createdFailedCreateSystemStockage == self.failedCreateSystemStockage
        assert createdFailedCreateSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCreateSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCreateSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCreateSystemStockage = FailedCreateSystemStockage.__init_from_json__(self.failedCreateSystemStockage.to_json())
        assert isinstance(createdFailedCreateSystemStockage, FailedCreateSystemStockage)
        assert createdFailedCreateSystemStockage == self.failedCreateSystemStockage

        with self.assertRaises(TypeError):
            FailedCreateSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCreateSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCreateSystemStockage = FailedCreateSystemStockage.__init_from_bytes__(self.failedCreateSystemStockage.to_bytes())
        assert isinstance(createdFailedCreateSystemStockage, FailedCreateSystemStockage)
        assert createdFailedCreateSystemStockage == self.failedCreateSystemStockage

        with self.assertRaises(TypeError):
            FailedCreateSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCreateSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCreateSystemStockage, attributeName, newValue)
            assert getattr(self.failedCreateSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCreateSystemStockage, attributeName, badValue)
            assert getattr(self.failedCreateSystemStockage, attributeName) == newValue

            self.failedCreateSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCreateSystemStockage, attributeName, newValue)
            self.failedCreateSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCreateSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedCreateSystemStockage, attributeName)
            setattr(self.failedCreateSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedCreateSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedCreateSystemStockage.check_attributes_conformity() == False
            assert self.failedCreateSystemStockage.isConform == False
            assert str(self.failedCreateSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedCreateSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedCreateSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedCreateSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCreateSystemStockage.set_target_from_instance(source) == True
        assert self.failedCreateSystemStockage.targetId == 55
        assert self.failedCreateSystemStockage.targetClassUuid == source.uuid
        assert self.failedCreateSystemStockage.targetClassName == source.className
        assert self.failedCreateSystemStockage.targetClassId == 12
        assert self.failedCreateSystemStockage.targetClassCode == 0x120
        assert self.failedCreateSystemStockage.targetComponentName == source.componentName
        assert self.failedCreateSystemStockage.targetComponentType == source.componentType
        assert self.failedCreateSystemStockage.targetSystemId == source.systemId
        assert self.failedCreateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedCreateSystemStockage.targetFolderName == source.folderName
        assert self.failedCreateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedCreateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedCreateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCreateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCreateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCreateSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedCreateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedCreateSystemStockage.set_target_from_instance(source) == False

        self.failedCreateSystemStockage.lock()
        assert self.failedCreateSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCreateSystemStockage.set_target_from_component(source) == True
        assert self.failedCreateSystemStockage.targetId == 55
        assert self.failedCreateSystemStockage.targetClassUuid == source.uuid
        assert self.failedCreateSystemStockage.targetClassName == source.className
        assert self.failedCreateSystemStockage.targetClassId == 12
        assert self.failedCreateSystemStockage.targetClassCode == 0x120
        assert self.failedCreateSystemStockage.targetComponentName == source.componentName
        assert self.failedCreateSystemStockage.targetComponentType == source.componentType
        assert self.failedCreateSystemStockage.targetSystemId == source.systemId
        assert self.failedCreateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedCreateSystemStockage.targetFolderName == source.folderName
        assert self.failedCreateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedCreateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedCreateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCreateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCreateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCreateSystemStockage.set_target_from_component(badSource) == False
        assert self.failedCreateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedCreateSystemStockage.set_target_from_component(source) == False

        self.failedCreateSystemStockage.lock()
        assert self.failedCreateSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedCreateSystemStockage.set_target_from_folder(source) == True
        assert self.failedCreateSystemStockage.targetId == 55
        assert self.failedCreateSystemStockage.targetClassUuid == source.uuid
        assert self.failedCreateSystemStockage.targetClassName == source.className
        assert self.failedCreateSystemStockage.targetClassId == 12
        assert self.failedCreateSystemStockage.targetClassCode == 0x120
        assert self.failedCreateSystemStockage.targetComponentName == source.componentName
        assert self.failedCreateSystemStockage.targetComponentType == source.componentType
        assert self.failedCreateSystemStockage.targetSystemId == source.systemId
        assert self.failedCreateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedCreateSystemStockage.targetFolderName == source.folderName
        assert self.failedCreateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedCreateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedCreateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCreateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCreateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCreateSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedCreateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedCreateSystemStockage.set_target_from_folder(source) == False

        self.failedCreateSystemStockage.lock()
        assert self.failedCreateSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCreateSystemStockage.update({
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
        assert self.failedCreateSystemStockage.targetFolderPath == "data/new"
        assert self.failedCreateSystemStockage.targetFolderName == "new"
        assert self.failedCreateSystemStockage.targetFolderSize == 200
        assert self.failedCreateSystemStockage.targetFolderFileCount == 13
        assert self.failedCreateSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedCreateSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedCreateSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedCreateSystemStockage.targetComponentName == "new component"
        assert self.failedCreateSystemStockage.targetComponentType == "soundCard"
        assert self.failedCreateSystemStockage.targetSystemId == 8
        assert self.failedCreateSystemStockage.targetId == 43
        assert self.failedCreateSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedCreateSystemStockage.targetClassName == "NewTarget"
        assert self.failedCreateSystemStockage.targetClassId == 11
        assert self.failedCreateSystemStockage.targetClassCode == 257
        assert self.failedCreateSystemStockage.description == "updated"

        assert self.failedCreateSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedCreateSystemStockage.update("not_a_dict") == False
        assert self.failedCreateSystemStockage.update({"readOnly": True}) == True
        assert self.failedCreateSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCreateSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedCreateSystemStockage.checksum
        assert "checksum" not in self.failedCreateSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCreateSystemStockage(readOnly=False)
        assert target.from_dict(self.failedCreateSystemStockage.to_dict()) == True
        assert target == self.failedCreateSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCreateSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCreateSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCreateSystemStockage)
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
        assert self.failedCreateSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCreateSystemStockage.uuid == "restored-uuid"
        assert self.failedCreateSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCreateSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCreateSystemStockage.checksum
        assert self.failedCreateSystemStockage.restore_identity({}) == False
        assert self.failedCreateSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCreateSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCreateSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCreateSystemStockage.clone()
            assert clone.uuid != self.failedCreateSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCreateSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCreateSystemStockage = self.build_failedCreateSystemStockage(readOnly=True)
        assert lockedFailedCreateSystemStockage.unlock() == True
        assert lockedFailedCreateSystemStockage.instanceVersion == 2
        assert lockedFailedCreateSystemStockage.unlock() == False
        assert lockedFailedCreateSystemStockage.instanceVersion == 2
