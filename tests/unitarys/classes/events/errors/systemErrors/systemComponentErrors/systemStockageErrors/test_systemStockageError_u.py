"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageError import *

class Test_systemStockageError_u(unittest.TestCase):
    """
        testing class of the SystemStockageError

            attribute:
                systemStockageError: class to test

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

    def build_systemStockageError(self, readOnly: bool = False):
        return SystemStockageError(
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
            eventType="systemStockageError",
            event="system stockage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageError",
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
            self.systemStockageError = self.build_systemStockageError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageError, SystemStockageError)
        assert isinstance(self.systemStockageError, FolderError)
        assert isinstance(self.systemStockageError, SystemComponentError)
        assert isinstance(self.systemStockageError, ClassError)
        assert isinstance(self.systemStockageError, Error)
        assert isinstance(self.systemStockageError, SystemStockageEvent)
        assert isinstance(self.systemStockageError, FolderEvent)
        assert isinstance(self.systemStockageError, SystemComponentEvent)
        assert isinstance(self.systemStockageError, ClassEvent)
        assert isinstance(self.systemStockageError, Event)
        assert isinstance(self.systemStockageError, MainClass)
        assert isinstance(self.systemStockageError, Exception)

        assert self.systemStockageError.id == 1
        assert self.systemStockageError.targetFolderPath == "data/disk"
        assert self.systemStockageError.targetFolderName == "disk"
        assert self.systemStockageError.targetFolderSize == 100
        assert self.systemStockageError.targetFolderFileCount == 12
        assert self.systemStockageError.targetStockageTotalMemory == 1000
        assert self.systemStockageError.targetStockageAvailableMemory == 750
        assert self.systemStockageError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageError.targetComponentName == "test component"
        assert self.systemStockageError.targetComponentType == "graphicCard"
        assert self.systemStockageError.targetSystemId == 7
        assert self.systemStockageError.targetId == 42
        assert self.systemStockageError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageError.targetClassName == "TestTarget"
        assert self.systemStockageError.targetClassId == 10
        assert self.systemStockageError.targetClassCode == 256
        assert self.systemStockageError.eventType == "systemStockageError"
        assert self.systemStockageError.event == "system stockage error"
        assert self.systemStockageError.classType == "SystemStockageError"
        assert self.systemStockageError.className == "SystemStockageError"
        assert self.systemStockageError.isConform == True

    def test_creation(self):
        defaultSystemStockageError = SystemStockageError()
        assert defaultSystemStockageError.id == 0
        assert defaultSystemStockageError.readOnly == True
        assert defaultSystemStockageError.targetFolderPath == ""
        assert defaultSystemStockageError.targetFolderName == ""
        assert defaultSystemStockageError.targetFolderSize == -1
        assert defaultSystemStockageError.targetFolderFileCount == -1
        assert defaultSystemStockageError.targetStockageTotalMemory == -1
        assert defaultSystemStockageError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageError.targetComponentName == ""
        assert defaultSystemStockageError.targetComponentType == ""
        assert defaultSystemStockageError.targetSystemId == 0
        assert defaultSystemStockageError.targetId == 0
        assert defaultSystemStockageError.targetClassUuid == ""
        assert defaultSystemStockageError.targetClassName == ""
        assert defaultSystemStockageError.targetClassId == 0
        assert defaultSystemStockageError.targetClassCode == 0
        assert defaultSystemStockageError.eventType == "systemStockageError"
        assert defaultSystemStockageError.event == "system stockage error"
        assert defaultSystemStockageError.eventCode == 0
        assert defaultSystemStockageError.eventLevel == 0
        assert defaultSystemStockageError.classType == "SystemStockageError"
        assert defaultSystemStockageError.className == "SystemStockageError"
        assert defaultSystemStockageError.isConform == True

        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageError
        with self.assertRaises(Error):
            raise defaultSystemStockageError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageError
        with self.assertRaises(Event):
            raise defaultSystemStockageError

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
                SystemStockageError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageError.to_dict()
        createdSystemStockageError = SystemStockageError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageError, SystemStockageError)
        assert createdSystemStockageError == self.systemStockageError
        assert createdSystemStockageError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageError = SystemStockageError.__init_from_json__(self.systemStockageError.to_json())
        assert isinstance(createdSystemStockageError, SystemStockageError)
        assert createdSystemStockageError == self.systemStockageError

        with self.assertRaises(TypeError):
            SystemStockageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageError = SystemStockageError.__init_from_bytes__(self.systemStockageError.to_bytes())
        assert isinstance(createdSystemStockageError, SystemStockageError)
        assert createdSystemStockageError == self.systemStockageError

        with self.assertRaises(TypeError):
            SystemStockageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageError, attributeName, newValue)
            assert getattr(self.systemStockageError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageError, attributeName, badValue)
            assert getattr(self.systemStockageError, attributeName) == newValue

            self.systemStockageError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageError, attributeName, newValue)
            self.systemStockageError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageError, attributeName)
            setattr(self.systemStockageError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageError.check_attributes_conformity() == False
            assert self.systemStockageError.isConform == False
            assert str(self.systemStockageError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageError, f"_{attributeName}", value)
            assert getattr(self.systemStockageError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageError.set_target_from_instance(source) == True
        assert self.systemStockageError.targetId == 55
        assert self.systemStockageError.targetClassUuid == source.uuid
        assert self.systemStockageError.targetClassName == source.className
        assert self.systemStockageError.targetClassId == 12
        assert self.systemStockageError.targetClassCode == 0x120
        assert self.systemStockageError.targetComponentName == source.componentName
        assert self.systemStockageError.targetComponentType == source.componentType
        assert self.systemStockageError.targetSystemId == source.systemId
        assert self.systemStockageError.targetFolderPath == source.folderPath
        assert self.systemStockageError.targetFolderName == source.folderName
        assert self.systemStockageError.targetFolderSize == source.folderSize
        assert self.systemStockageError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageError.set_target_from_instance(badSource) == False
        assert self.systemStockageError.targetId == 55

        source._componentName = 123
        assert self.systemStockageError.set_target_from_instance(source) == False

        self.systemStockageError.lock()
        assert self.systemStockageError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageError.set_target_from_component(source) == True
        assert self.systemStockageError.targetId == 55
        assert self.systemStockageError.targetClassUuid == source.uuid
        assert self.systemStockageError.targetClassName == source.className
        assert self.systemStockageError.targetClassId == 12
        assert self.systemStockageError.targetClassCode == 0x120
        assert self.systemStockageError.targetComponentName == source.componentName
        assert self.systemStockageError.targetComponentType == source.componentType
        assert self.systemStockageError.targetSystemId == source.systemId
        assert self.systemStockageError.targetFolderPath == source.folderPath
        assert self.systemStockageError.targetFolderName == source.folderName
        assert self.systemStockageError.targetFolderSize == source.folderSize
        assert self.systemStockageError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageError.set_target_from_component(badSource) == False
        assert self.systemStockageError.targetId == 55

        source._componentName = 123
        assert self.systemStockageError.set_target_from_component(source) == False

        self.systemStockageError.lock()
        assert self.systemStockageError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageError.set_target_from_folder(source) == True
        assert self.systemStockageError.targetId == 55
        assert self.systemStockageError.targetClassUuid == source.uuid
        assert self.systemStockageError.targetClassName == source.className
        assert self.systemStockageError.targetClassId == 12
        assert self.systemStockageError.targetClassCode == 0x120
        assert self.systemStockageError.targetComponentName == source.componentName
        assert self.systemStockageError.targetComponentType == source.componentType
        assert self.systemStockageError.targetSystemId == source.systemId
        assert self.systemStockageError.targetFolderPath == source.folderPath
        assert self.systemStockageError.targetFolderName == source.folderName
        assert self.systemStockageError.targetFolderSize == source.folderSize
        assert self.systemStockageError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageError.set_target_from_folder(badSource) == False
        assert self.systemStockageError.targetId == 55

        source._componentName = 123
        assert self.systemStockageError.set_target_from_folder(source) == False

        self.systemStockageError.lock()
        assert self.systemStockageError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageError.update({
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
        assert self.systemStockageError.targetFolderPath == "data/new"
        assert self.systemStockageError.targetFolderName == "new"
        assert self.systemStockageError.targetFolderSize == 200
        assert self.systemStockageError.targetFolderFileCount == 13
        assert self.systemStockageError.targetStockageTotalMemory == 2000
        assert self.systemStockageError.targetStockageAvailableMemory == 100
        assert self.systemStockageError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageError.targetComponentName == "new component"
        assert self.systemStockageError.targetComponentType == "soundCard"
        assert self.systemStockageError.targetSystemId == 8
        assert self.systemStockageError.targetId == 43
        assert self.systemStockageError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageError.targetClassName == "NewTarget"
        assert self.systemStockageError.targetClassId == 11
        assert self.systemStockageError.targetClassCode == 257
        assert self.systemStockageError.description == "updated"

        assert self.systemStockageError.update({"unknownKey": 1}) == False
        assert self.systemStockageError.update("not_a_dict") == False
        assert self.systemStockageError.update({"readOnly": True}) == True
        assert self.systemStockageError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageError.to_dict()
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
        assert data["checksum"] == self.systemStockageError.checksum
        assert "checksum" not in self.systemStockageError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageError(readOnly=False)
        assert target.from_dict(self.systemStockageError.to_dict()) == True
        assert target == self.systemStockageError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageError)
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
        assert self.systemStockageError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageError.uuid == "restored-uuid"
        assert self.systemStockageError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageError.checksum
        assert self.systemStockageError.restore_identity({}) == False
        assert self.systemStockageError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageError.clone()
            assert clone.uuid != self.systemStockageError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageError = self.build_systemStockageError(readOnly=True)
        assert lockedSystemStockageError.unlock() == True
        assert lockedSystemStockageError.instanceVersion == 2
        assert lockedSystemStockageError.unlock() == False
        assert lockedSystemStockageError.instanceVersion == 2
