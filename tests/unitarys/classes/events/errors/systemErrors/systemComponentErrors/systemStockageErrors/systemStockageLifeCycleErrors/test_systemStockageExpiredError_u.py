"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageExpiredError import *

class Test_systemStockageExpiredError_u(unittest.TestCase):
    """
        testing class of the SystemStockageExpiredError

            attribute:
                systemStockageExpiredError: class to test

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

    def build_systemStockageExpiredError(self, readOnly: bool = False):
        return SystemStockageExpiredError(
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
            eventType="systemStockageExpiredError",
            event="system stockage expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageExpiredError",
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
            self.systemStockageExpiredError = self.build_systemStockageExpiredError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageExpiredError, SystemStockageExpiredError)
        assert isinstance(self.systemStockageExpiredError, SystemStockageLifeCycleError)
        assert isinstance(self.systemStockageExpiredError, SystemStockageError)
        assert isinstance(self.systemStockageExpiredError, SystemStockageEvent)
        assert isinstance(self.systemStockageExpiredError, FolderExpiredError)
        assert isinstance(self.systemStockageExpiredError, FolderLifeCycleError)
        assert isinstance(self.systemStockageExpiredError, FolderError)
        assert isinstance(self.systemStockageExpiredError, FolderEvent)
        assert isinstance(self.systemStockageExpiredError, SystemComponentExpiredError)
        assert isinstance(self.systemStockageExpiredError, SystemComponentLifeCycleError)
        assert isinstance(self.systemStockageExpiredError, SystemComponentError)
        assert isinstance(self.systemStockageExpiredError, SystemComponentEvent)
        assert isinstance(self.systemStockageExpiredError, ClassLifeCycleError)
        assert isinstance(self.systemStockageExpiredError, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageExpiredError, ClassError)
        assert isinstance(self.systemStockageExpiredError, ClassEvent)
        assert isinstance(self.systemStockageExpiredError, Error)
        assert isinstance(self.systemStockageExpiredError, Event)
        assert isinstance(self.systemStockageExpiredError, MainClass)
        assert isinstance(self.systemStockageExpiredError, Exception)

        assert self.systemStockageExpiredError.id == 1
        assert self.systemStockageExpiredError.targetFolderPath == "data/disk"
        assert self.systemStockageExpiredError.targetFolderName == "disk"
        assert self.systemStockageExpiredError.targetFolderSize == 100
        assert self.systemStockageExpiredError.targetFolderFileCount == 12
        assert self.systemStockageExpiredError.targetStockageTotalMemory == 1000
        assert self.systemStockageExpiredError.targetStockageAvailableMemory == 750
        assert self.systemStockageExpiredError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageExpiredError.targetComponentName == "test component"
        assert self.systemStockageExpiredError.targetComponentType == "graphicCard"
        assert self.systemStockageExpiredError.targetSystemId == 7
        assert self.systemStockageExpiredError.targetId == 42
        assert self.systemStockageExpiredError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageExpiredError.targetClassName == "TestTarget"
        assert self.systemStockageExpiredError.targetClassId == 10
        assert self.systemStockageExpiredError.targetClassCode == 256
        assert self.systemStockageExpiredError.eventType == "systemStockageExpiredError"
        assert self.systemStockageExpiredError.event == "system stockage expired error"
        assert self.systemStockageExpiredError.classType == "SystemStockageExpiredError"
        assert self.systemStockageExpiredError.className == "SystemStockageExpiredError"
        assert self.systemStockageExpiredError.isConform == True

    def test_creation(self):
        defaultSystemStockageExpiredError = SystemStockageExpiredError()
        assert defaultSystemStockageExpiredError.id == 0
        assert defaultSystemStockageExpiredError.readOnly == True
        assert defaultSystemStockageExpiredError.targetFolderPath == ""
        assert defaultSystemStockageExpiredError.targetFolderName == ""
        assert defaultSystemStockageExpiredError.targetFolderSize == -1
        assert defaultSystemStockageExpiredError.targetFolderFileCount == -1
        assert defaultSystemStockageExpiredError.targetStockageTotalMemory == -1
        assert defaultSystemStockageExpiredError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageExpiredError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageExpiredError.targetComponentName == ""
        assert defaultSystemStockageExpiredError.targetComponentType == ""
        assert defaultSystemStockageExpiredError.targetSystemId == 0
        assert defaultSystemStockageExpiredError.targetId == 0
        assert defaultSystemStockageExpiredError.targetClassUuid == ""
        assert defaultSystemStockageExpiredError.targetClassName == ""
        assert defaultSystemStockageExpiredError.targetClassId == 0
        assert defaultSystemStockageExpiredError.targetClassCode == 0
        assert defaultSystemStockageExpiredError.eventType == "systemStockageLifeCycleError"
        assert defaultSystemStockageExpiredError.event == "system stockage expired error"
        assert defaultSystemStockageExpiredError.eventCode == 410
        assert defaultSystemStockageExpiredError.eventLevel == 2
        assert defaultSystemStockageExpiredError.classType == "SystemStockageExpiredError"
        assert defaultSystemStockageExpiredError.className == "SystemStockageExpiredError"
        assert defaultSystemStockageExpiredError.isConform == True

        with self.assertRaises(SystemStockageExpiredError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(FolderExpiredError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(FolderLifeCycleError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(SystemComponentExpiredError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(Error):
            raise defaultSystemStockageExpiredError
        with self.assertRaises(Event):
            raise defaultSystemStockageExpiredError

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
                SystemStockageExpiredError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageExpiredError.to_dict()
        createdSystemStockageExpiredError = SystemStockageExpiredError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageExpiredError, SystemStockageExpiredError)
        assert createdSystemStockageExpiredError == self.systemStockageExpiredError
        assert createdSystemStockageExpiredError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageExpiredError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageExpiredError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageExpiredError = SystemStockageExpiredError.__init_from_json__(self.systemStockageExpiredError.to_json())
        assert isinstance(createdSystemStockageExpiredError, SystemStockageExpiredError)
        assert createdSystemStockageExpiredError == self.systemStockageExpiredError

        with self.assertRaises(TypeError):
            SystemStockageExpiredError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageExpiredError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageExpiredError = SystemStockageExpiredError.__init_from_bytes__(self.systemStockageExpiredError.to_bytes())
        assert isinstance(createdSystemStockageExpiredError, SystemStockageExpiredError)
        assert createdSystemStockageExpiredError == self.systemStockageExpiredError

        with self.assertRaises(TypeError):
            SystemStockageExpiredError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageExpiredError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageExpiredError, attributeName, newValue)
            assert getattr(self.systemStockageExpiredError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageExpiredError, attributeName, badValue)
            assert getattr(self.systemStockageExpiredError, attributeName) == newValue

            self.systemStockageExpiredError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageExpiredError, attributeName, newValue)
            self.systemStockageExpiredError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageExpiredError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageExpiredError, attributeName)
            setattr(self.systemStockageExpiredError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageExpiredError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageExpiredError.check_attributes_conformity() == False
            assert self.systemStockageExpiredError.isConform == False
            assert str(self.systemStockageExpiredError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageExpiredError, f"_{attributeName}", value)
            assert getattr(self.systemStockageExpiredError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageExpiredError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageExpiredError.set_target_from_instance(source) == True
        assert self.systemStockageExpiredError.targetId == 55
        assert self.systemStockageExpiredError.targetClassUuid == source.uuid
        assert self.systemStockageExpiredError.targetClassName == source.className
        assert self.systemStockageExpiredError.targetClassId == 12
        assert self.systemStockageExpiredError.targetClassCode == 0x120
        assert self.systemStockageExpiredError.targetComponentName == source.componentName
        assert self.systemStockageExpiredError.targetComponentType == source.componentType
        assert self.systemStockageExpiredError.targetSystemId == source.systemId
        assert self.systemStockageExpiredError.targetFolderPath == source.folderPath
        assert self.systemStockageExpiredError.targetFolderName == source.folderName
        assert self.systemStockageExpiredError.targetFolderSize == source.folderSize
        assert self.systemStockageExpiredError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExpiredError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExpiredError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExpiredError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExpiredError.set_target_from_instance(badSource) == False
        assert self.systemStockageExpiredError.targetId == 55

        source._componentName = 123
        assert self.systemStockageExpiredError.set_target_from_instance(source) == False

        self.systemStockageExpiredError.lock()
        assert self.systemStockageExpiredError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageExpiredError.set_target_from_component(source) == True
        assert self.systemStockageExpiredError.targetId == 55
        assert self.systemStockageExpiredError.targetClassUuid == source.uuid
        assert self.systemStockageExpiredError.targetClassName == source.className
        assert self.systemStockageExpiredError.targetClassId == 12
        assert self.systemStockageExpiredError.targetClassCode == 0x120
        assert self.systemStockageExpiredError.targetComponentName == source.componentName
        assert self.systemStockageExpiredError.targetComponentType == source.componentType
        assert self.systemStockageExpiredError.targetSystemId == source.systemId
        assert self.systemStockageExpiredError.targetFolderPath == source.folderPath
        assert self.systemStockageExpiredError.targetFolderName == source.folderName
        assert self.systemStockageExpiredError.targetFolderSize == source.folderSize
        assert self.systemStockageExpiredError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExpiredError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExpiredError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExpiredError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExpiredError.set_target_from_component(badSource) == False
        assert self.systemStockageExpiredError.targetId == 55

        source._componentName = 123
        assert self.systemStockageExpiredError.set_target_from_component(source) == False

        self.systemStockageExpiredError.lock()
        assert self.systemStockageExpiredError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageExpiredError.set_target_from_folder(source) == True
        assert self.systemStockageExpiredError.targetId == 55
        assert self.systemStockageExpiredError.targetClassUuid == source.uuid
        assert self.systemStockageExpiredError.targetClassName == source.className
        assert self.systemStockageExpiredError.targetClassId == 12
        assert self.systemStockageExpiredError.targetClassCode == 0x120
        assert self.systemStockageExpiredError.targetComponentName == source.componentName
        assert self.systemStockageExpiredError.targetComponentType == source.componentType
        assert self.systemStockageExpiredError.targetSystemId == source.systemId
        assert self.systemStockageExpiredError.targetFolderPath == source.folderPath
        assert self.systemStockageExpiredError.targetFolderName == source.folderName
        assert self.systemStockageExpiredError.targetFolderSize == source.folderSize
        assert self.systemStockageExpiredError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExpiredError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExpiredError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExpiredError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExpiredError.set_target_from_folder(badSource) == False
        assert self.systemStockageExpiredError.targetId == 55

        source._componentName = 123
        assert self.systemStockageExpiredError.set_target_from_folder(source) == False

        self.systemStockageExpiredError.lock()
        assert self.systemStockageExpiredError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageExpiredError.update({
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
        assert self.systemStockageExpiredError.targetFolderPath == "data/new"
        assert self.systemStockageExpiredError.targetFolderName == "new"
        assert self.systemStockageExpiredError.targetFolderSize == 200
        assert self.systemStockageExpiredError.targetFolderFileCount == 13
        assert self.systemStockageExpiredError.targetStockageTotalMemory == 2000
        assert self.systemStockageExpiredError.targetStockageAvailableMemory == 100
        assert self.systemStockageExpiredError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageExpiredError.targetComponentName == "new component"
        assert self.systemStockageExpiredError.targetComponentType == "soundCard"
        assert self.systemStockageExpiredError.targetSystemId == 8
        assert self.systemStockageExpiredError.targetId == 43
        assert self.systemStockageExpiredError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageExpiredError.targetClassName == "NewTarget"
        assert self.systemStockageExpiredError.targetClassId == 11
        assert self.systemStockageExpiredError.targetClassCode == 257
        assert self.systemStockageExpiredError.description == "updated"

        assert self.systemStockageExpiredError.update({"unknownKey": 1}) == False
        assert self.systemStockageExpiredError.update("not_a_dict") == False
        assert self.systemStockageExpiredError.update({"readOnly": True}) == True
        assert self.systemStockageExpiredError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageExpiredError.to_dict()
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
        assert data["checksum"] == self.systemStockageExpiredError.checksum
        assert "checksum" not in self.systemStockageExpiredError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageExpiredError(readOnly=False)
        assert target.from_dict(self.systemStockageExpiredError.to_dict()) == True
        assert target == self.systemStockageExpiredError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageExpiredError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageExpiredError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageExpiredError)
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
        assert self.systemStockageExpiredError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageExpiredError.uuid == "restored-uuid"
        assert self.systemStockageExpiredError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageExpiredError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageExpiredError.checksum
        assert self.systemStockageExpiredError.restore_identity({}) == False
        assert self.systemStockageExpiredError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageExpiredError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageExpiredError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageExpiredError.clone()
            assert clone.uuid != self.systemStockageExpiredError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageExpiredError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageExpiredError = self.build_systemStockageExpiredError(readOnly=True)
        assert lockedSystemStockageExpiredError.unlock() == True
        assert lockedSystemStockageExpiredError.instanceVersion == 2
        assert lockedSystemStockageExpiredError.unlock() == False
        assert lockedSystemStockageExpiredError.instanceVersion == 2
