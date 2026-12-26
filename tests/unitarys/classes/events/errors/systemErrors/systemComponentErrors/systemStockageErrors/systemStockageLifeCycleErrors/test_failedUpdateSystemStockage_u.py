"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockage import *

class Test_failedUpdateSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockage

            attribute:
                failedUpdateSystemStockage: class to test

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

    def build_failedUpdateSystemStockage(self, readOnly: bool = False):
        return FailedUpdateSystemStockage(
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
            eventType="failedUpdateSystemStockage",
            event="failed update system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockage",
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
            self.failedUpdateSystemStockage = self.build_failedUpdateSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemStockage, FailedUpdateSystemStockage)
        assert isinstance(self.failedUpdateSystemStockage, SystemStockageLifeCycleError)
        assert isinstance(self.failedUpdateSystemStockage, SystemStockageError)
        assert isinstance(self.failedUpdateSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedUpdateSystemStockage, FailedUpdateFolder)
        assert isinstance(self.failedUpdateSystemStockage, FolderLifeCycleError)
        assert isinstance(self.failedUpdateSystemStockage, FolderError)
        assert isinstance(self.failedUpdateSystemStockage, FolderEvent)
        assert isinstance(self.failedUpdateSystemStockage, FailedUpdateSystemComponent)
        assert isinstance(self.failedUpdateSystemStockage, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateSystemStockage, SystemComponentError)
        assert isinstance(self.failedUpdateSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemStockage, ClassLifeCycleError)
        assert isinstance(self.failedUpdateSystemStockage, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateSystemStockage, ClassError)
        assert isinstance(self.failedUpdateSystemStockage, ClassEvent)
        assert isinstance(self.failedUpdateSystemStockage, Error)
        assert isinstance(self.failedUpdateSystemStockage, Event)
        assert isinstance(self.failedUpdateSystemStockage, MainClass)
        assert isinstance(self.failedUpdateSystemStockage, Exception)

        assert self.failedUpdateSystemStockage.id == 1
        assert self.failedUpdateSystemStockage.targetFolderPath == "data/disk"
        assert self.failedUpdateSystemStockage.targetFolderName == "disk"
        assert self.failedUpdateSystemStockage.targetFolderSize == 100
        assert self.failedUpdateSystemStockage.targetFolderFileCount == 12
        assert self.failedUpdateSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedUpdateSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedUpdateSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateSystemStockage.targetComponentName == "test component"
        assert self.failedUpdateSystemStockage.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemStockage.targetSystemId == 7
        assert self.failedUpdateSystemStockage.targetId == 42
        assert self.failedUpdateSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemStockage.targetClassName == "TestTarget"
        assert self.failedUpdateSystemStockage.targetClassId == 10
        assert self.failedUpdateSystemStockage.targetClassCode == 256
        assert self.failedUpdateSystemStockage.eventType == "failedUpdateSystemStockage"
        assert self.failedUpdateSystemStockage.event == "failed update system stockage"
        assert self.failedUpdateSystemStockage.classType == "FailedUpdateSystemStockage"
        assert self.failedUpdateSystemStockage.className == "FailedUpdateSystemStockage"
        assert self.failedUpdateSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemStockage = FailedUpdateSystemStockage()
        assert defaultFailedUpdateSystemStockage.id == 0
        assert defaultFailedUpdateSystemStockage.readOnly == True
        assert defaultFailedUpdateSystemStockage.targetFolderPath == ""
        assert defaultFailedUpdateSystemStockage.targetFolderName == ""
        assert defaultFailedUpdateSystemStockage.targetFolderSize == -1
        assert defaultFailedUpdateSystemStockage.targetFolderFileCount == -1
        assert defaultFailedUpdateSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedUpdateSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateSystemStockage.targetComponentName == ""
        assert defaultFailedUpdateSystemStockage.targetComponentType == ""
        assert defaultFailedUpdateSystemStockage.targetSystemId == 0
        assert defaultFailedUpdateSystemStockage.targetId == 0
        assert defaultFailedUpdateSystemStockage.targetClassUuid == ""
        assert defaultFailedUpdateSystemStockage.targetClassName == ""
        assert defaultFailedUpdateSystemStockage.targetClassId == 0
        assert defaultFailedUpdateSystemStockage.targetClassCode == 0
        assert defaultFailedUpdateSystemStockage.eventType == "systemStockageLifeCycleError"
        assert defaultFailedUpdateSystemStockage.event == "failed update system stockage"
        assert defaultFailedUpdateSystemStockage.eventCode == 500
        assert defaultFailedUpdateSystemStockage.eventLevel == 2
        assert defaultFailedUpdateSystemStockage.classType == "FailedUpdateSystemStockage"
        assert defaultFailedUpdateSystemStockage.className == "FailedUpdateSystemStockage"
        assert defaultFailedUpdateSystemStockage.isConform == True

        with self.assertRaises(FailedUpdateSystemStockage):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(FailedUpdateFolder):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(FailedUpdateSystemComponent):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemStockage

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
                FailedUpdateSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemStockage.to_dict()
        createdFailedUpdateSystemStockage = FailedUpdateSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemStockage, FailedUpdateSystemStockage)
        assert createdFailedUpdateSystemStockage == self.failedUpdateSystemStockage
        assert createdFailedUpdateSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemStockage = FailedUpdateSystemStockage.__init_from_json__(self.failedUpdateSystemStockage.to_json())
        assert isinstance(createdFailedUpdateSystemStockage, FailedUpdateSystemStockage)
        assert createdFailedUpdateSystemStockage == self.failedUpdateSystemStockage

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemStockage = FailedUpdateSystemStockage.__init_from_bytes__(self.failedUpdateSystemStockage.to_bytes())
        assert isinstance(createdFailedUpdateSystemStockage, FailedUpdateSystemStockage)
        assert createdFailedUpdateSystemStockage == self.failedUpdateSystemStockage

        with self.assertRaises(TypeError):
            FailedUpdateSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemStockage, attributeName, newValue)
            assert getattr(self.failedUpdateSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemStockage, attributeName, badValue)
            assert getattr(self.failedUpdateSystemStockage, attributeName) == newValue

            self.failedUpdateSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockage, attributeName, newValue)
            self.failedUpdateSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemStockage, attributeName)
            setattr(self.failedUpdateSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemStockage.check_attributes_conformity() == False
            assert self.failedUpdateSystemStockage.isConform == False
            assert str(self.failedUpdateSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockage.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockage.targetId == 55
        assert self.failedUpdateSystemStockage.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockage.targetClassName == source.className
        assert self.failedUpdateSystemStockage.targetClassId == 12
        assert self.failedUpdateSystemStockage.targetClassCode == 0x120
        assert self.failedUpdateSystemStockage.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockage.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockage.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockage.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockage.set_target_from_instance(source) == False

        self.failedUpdateSystemStockage.lock()
        assert self.failedUpdateSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockage.set_target_from_component(source) == True
        assert self.failedUpdateSystemStockage.targetId == 55
        assert self.failedUpdateSystemStockage.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockage.targetClassName == source.className
        assert self.failedUpdateSystemStockage.targetClassId == 12
        assert self.failedUpdateSystemStockage.targetClassCode == 0x120
        assert self.failedUpdateSystemStockage.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockage.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockage.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockage.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockage.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockage.set_target_from_component(source) == False

        self.failedUpdateSystemStockage.lock()
        assert self.failedUpdateSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockage.set_target_from_folder(source) == True
        assert self.failedUpdateSystemStockage.targetId == 55
        assert self.failedUpdateSystemStockage.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockage.targetClassName == source.className
        assert self.failedUpdateSystemStockage.targetClassId == 12
        assert self.failedUpdateSystemStockage.targetClassCode == 0x120
        assert self.failedUpdateSystemStockage.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockage.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockage.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockage.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUpdateSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedUpdateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemStockage.set_target_from_folder(source) == False

        self.failedUpdateSystemStockage.lock()
        assert self.failedUpdateSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemStockage.update({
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
        assert self.failedUpdateSystemStockage.targetFolderPath == "data/new"
        assert self.failedUpdateSystemStockage.targetFolderName == "new"
        assert self.failedUpdateSystemStockage.targetFolderSize == 200
        assert self.failedUpdateSystemStockage.targetFolderFileCount == 13
        assert self.failedUpdateSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedUpdateSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedUpdateSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateSystemStockage.targetComponentName == "new component"
        assert self.failedUpdateSystemStockage.targetComponentType == "soundCard"
        assert self.failedUpdateSystemStockage.targetSystemId == 8
        assert self.failedUpdateSystemStockage.targetId == 43
        assert self.failedUpdateSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemStockage.targetClassName == "NewTarget"
        assert self.failedUpdateSystemStockage.targetClassId == 11
        assert self.failedUpdateSystemStockage.targetClassCode == 257
        assert self.failedUpdateSystemStockage.description == "updated"

        assert self.failedUpdateSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemStockage.update("not_a_dict") == False
        assert self.failedUpdateSystemStockage.update({"readOnly": True}) == True
        assert self.failedUpdateSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemStockage.checksum
        assert "checksum" not in self.failedUpdateSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemStockage(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemStockage.to_dict()) == True
        assert target == self.failedUpdateSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemStockage)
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
        assert self.failedUpdateSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemStockage.uuid == "restored-uuid"
        assert self.failedUpdateSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemStockage.checksum
        assert self.failedUpdateSystemStockage.restore_identity({}) == False
        assert self.failedUpdateSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemStockage.clone()
            assert clone.uuid != self.failedUpdateSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemStockage = self.build_failedUpdateSystemStockage(readOnly=True)
        assert lockedFailedUpdateSystemStockage.unlock() == True
        assert lockedFailedUpdateSystemStockage.instanceVersion == 2
        assert lockedFailedUpdateSystemStockage.unlock() == False
        assert lockedFailedUpdateSystemStockage.instanceVersion == 2
