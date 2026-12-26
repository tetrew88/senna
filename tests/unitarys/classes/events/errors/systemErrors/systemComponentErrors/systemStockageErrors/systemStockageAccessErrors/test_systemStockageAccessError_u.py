"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessError import *

class Test_systemStockageAccessError_u(unittest.TestCase):
    """
        testing class of the SystemStockageAccessError

            attribute:
                systemStockageAccessError: class to test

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

    def build_systemStockageAccessError(self, readOnly: bool = False):
        return SystemStockageAccessError(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="systemStockageAccessError",
            event="system stockage access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAccessError",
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
            self.systemStockageAccessError = self.build_systemStockageAccessError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageAccessError, SystemStockageAccessError)
        assert isinstance(self.systemStockageAccessError, SystemStockageError)
        assert isinstance(self.systemStockageAccessError, SystemStockageEvent)
        assert isinstance(self.systemStockageAccessError, FolderAccessError)
        assert isinstance(self.systemStockageAccessError, FolderError)
        assert isinstance(self.systemStockageAccessError, FolderEvent)
        assert isinstance(self.systemStockageAccessError, SystemComponentAccessError)
        assert isinstance(self.systemStockageAccessError, SystemComponentError)
        assert isinstance(self.systemStockageAccessError, SystemComponentEvent)
        assert isinstance(self.systemStockageAccessError, ClassAccessError)
        assert isinstance(self.systemStockageAccessError, ClassAccessEvent)
        assert isinstance(self.systemStockageAccessError, ClassError)
        assert isinstance(self.systemStockageAccessError, ClassEvent)
        assert isinstance(self.systemStockageAccessError, Error)
        assert isinstance(self.systemStockageAccessError, Event)
        assert isinstance(self.systemStockageAccessError, MainClass)
        assert isinstance(self.systemStockageAccessError, Exception)

        assert self.systemStockageAccessError.id == 1
        assert self.systemStockageAccessError.accessorName == "test user"
        assert self.systemStockageAccessError.accessType == "read"
        assert self.systemStockageAccessError.targetFolderPath == "data/disk"
        assert self.systemStockageAccessError.targetFolderName == "disk"
        assert self.systemStockageAccessError.targetFolderSize == 100
        assert self.systemStockageAccessError.targetFolderFileCount == 12
        assert self.systemStockageAccessError.targetStockageTotalMemory == 1000
        assert self.systemStockageAccessError.targetStockageAvailableMemory == 750
        assert self.systemStockageAccessError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageAccessError.targetComponentName == "test component"
        assert self.systemStockageAccessError.targetComponentType == "graphicCard"
        assert self.systemStockageAccessError.targetSystemId == 7
        assert self.systemStockageAccessError.targetId == 42
        assert self.systemStockageAccessError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageAccessError.targetClassName == "TestTarget"
        assert self.systemStockageAccessError.targetClassId == 10
        assert self.systemStockageAccessError.targetClassCode == 256
        assert self.systemStockageAccessError.eventType == "systemStockageAccessError"
        assert self.systemStockageAccessError.event == "system stockage access error"
        assert self.systemStockageAccessError.classType == "SystemStockageAccessError"
        assert self.systemStockageAccessError.className == "SystemStockageAccessError"
        assert self.systemStockageAccessError.isConform == True

    def test_creation(self):
        defaultSystemStockageAccessError = SystemStockageAccessError()
        assert defaultSystemStockageAccessError.id == 0
        assert defaultSystemStockageAccessError.readOnly == True
        assert defaultSystemStockageAccessError.accessorName == ""
        assert defaultSystemStockageAccessError.accessType == "read"
        assert defaultSystemStockageAccessError.targetFolderPath == ""
        assert defaultSystemStockageAccessError.targetFolderName == ""
        assert defaultSystemStockageAccessError.targetFolderSize == -1
        assert defaultSystemStockageAccessError.targetFolderFileCount == -1
        assert defaultSystemStockageAccessError.targetStockageTotalMemory == -1
        assert defaultSystemStockageAccessError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageAccessError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageAccessError.targetComponentName == ""
        assert defaultSystemStockageAccessError.targetComponentType == ""
        assert defaultSystemStockageAccessError.targetSystemId == 0
        assert defaultSystemStockageAccessError.targetId == 0
        assert defaultSystemStockageAccessError.targetClassUuid == ""
        assert defaultSystemStockageAccessError.targetClassName == ""
        assert defaultSystemStockageAccessError.targetClassId == 0
        assert defaultSystemStockageAccessError.targetClassCode == 0
        assert defaultSystemStockageAccessError.eventType == "systemStockageAccessError"
        assert defaultSystemStockageAccessError.event == "system stockage access error"
        assert defaultSystemStockageAccessError.eventCode == 403
        assert defaultSystemStockageAccessError.eventLevel == 2
        assert defaultSystemStockageAccessError.classType == "SystemStockageAccessError"
        assert defaultSystemStockageAccessError.className == "SystemStockageAccessError"
        assert defaultSystemStockageAccessError.isConform == True

        with self.assertRaises(SystemStockageAccessError):
            raise defaultSystemStockageAccessError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageAccessError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageAccessError
        with self.assertRaises(FolderAccessError):
            raise defaultSystemStockageAccessError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageAccessError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageAccessError
        with self.assertRaises(SystemComponentAccessError):
            raise defaultSystemStockageAccessError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageAccessError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageAccessError
        with self.assertRaises(ClassAccessError):
            raise defaultSystemStockageAccessError
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemStockageAccessError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageAccessError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageAccessError
        with self.assertRaises(Error):
            raise defaultSystemStockageAccessError
        with self.assertRaises(Event):
            raise defaultSystemStockageAccessError

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                SystemStockageAccessError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageAccessError.to_dict()
        createdSystemStockageAccessError = SystemStockageAccessError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageAccessError, SystemStockageAccessError)
        assert createdSystemStockageAccessError == self.systemStockageAccessError
        assert createdSystemStockageAccessError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageAccessError = SystemStockageAccessError.__init_from_json__(self.systemStockageAccessError.to_json())
        assert isinstance(createdSystemStockageAccessError, SystemStockageAccessError)
        assert createdSystemStockageAccessError == self.systemStockageAccessError

        with self.assertRaises(TypeError):
            SystemStockageAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageAccessError = SystemStockageAccessError.__init_from_bytes__(self.systemStockageAccessError.to_bytes())
        assert isinstance(createdSystemStockageAccessError, SystemStockageAccessError)
        assert createdSystemStockageAccessError == self.systemStockageAccessError

        with self.assertRaises(TypeError):
            SystemStockageAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.systemStockageAccessError, attributeName, newValue)
            assert getattr(self.systemStockageAccessError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageAccessError, attributeName, badValue)
            assert getattr(self.systemStockageAccessError, attributeName) == newValue

            self.systemStockageAccessError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageAccessError, attributeName, newValue)
            self.systemStockageAccessError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageAccessError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.systemStockageAccessError, attributeName)
            setattr(self.systemStockageAccessError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageAccessError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageAccessError.check_attributes_conformity() == False
            assert self.systemStockageAccessError.isConform == False
            assert str(self.systemStockageAccessError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageAccessError, f"_{attributeName}", value)
            assert getattr(self.systemStockageAccessError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageAccessError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageAccessError.set_target_from_instance(source) == True
        assert self.systemStockageAccessError.targetId == 55
        assert self.systemStockageAccessError.targetClassUuid == source.uuid
        assert self.systemStockageAccessError.targetClassName == source.className
        assert self.systemStockageAccessError.targetClassId == 12
        assert self.systemStockageAccessError.targetClassCode == 0x120
        assert self.systemStockageAccessError.targetComponentName == source.componentName
        assert self.systemStockageAccessError.targetComponentType == source.componentType
        assert self.systemStockageAccessError.targetSystemId == source.systemId
        assert self.systemStockageAccessError.targetFolderPath == source.folderPath
        assert self.systemStockageAccessError.targetFolderName == source.folderName
        assert self.systemStockageAccessError.targetFolderSize == source.folderSize
        assert self.systemStockageAccessError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessError.set_target_from_instance(badSource) == False
        assert self.systemStockageAccessError.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessError.set_target_from_instance(source) == False

        self.systemStockageAccessError.lock()
        assert self.systemStockageAccessError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageAccessError.set_target_from_component(source) == True
        assert self.systemStockageAccessError.targetId == 55
        assert self.systemStockageAccessError.targetClassUuid == source.uuid
        assert self.systemStockageAccessError.targetClassName == source.className
        assert self.systemStockageAccessError.targetClassId == 12
        assert self.systemStockageAccessError.targetClassCode == 0x120
        assert self.systemStockageAccessError.targetComponentName == source.componentName
        assert self.systemStockageAccessError.targetComponentType == source.componentType
        assert self.systemStockageAccessError.targetSystemId == source.systemId
        assert self.systemStockageAccessError.targetFolderPath == source.folderPath
        assert self.systemStockageAccessError.targetFolderName == source.folderName
        assert self.systemStockageAccessError.targetFolderSize == source.folderSize
        assert self.systemStockageAccessError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessError.set_target_from_component(badSource) == False
        assert self.systemStockageAccessError.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessError.set_target_from_component(source) == False

        self.systemStockageAccessError.lock()
        assert self.systemStockageAccessError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageAccessError.set_target_from_folder(source) == True
        assert self.systemStockageAccessError.targetId == 55
        assert self.systemStockageAccessError.targetClassUuid == source.uuid
        assert self.systemStockageAccessError.targetClassName == source.className
        assert self.systemStockageAccessError.targetClassId == 12
        assert self.systemStockageAccessError.targetClassCode == 0x120
        assert self.systemStockageAccessError.targetComponentName == source.componentName
        assert self.systemStockageAccessError.targetComponentType == source.componentType
        assert self.systemStockageAccessError.targetSystemId == source.systemId
        assert self.systemStockageAccessError.targetFolderPath == source.folderPath
        assert self.systemStockageAccessError.targetFolderName == source.folderName
        assert self.systemStockageAccessError.targetFolderSize == source.folderSize
        assert self.systemStockageAccessError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessError.set_target_from_folder(badSource) == False
        assert self.systemStockageAccessError.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessError.set_target_from_folder(source) == False

        self.systemStockageAccessError.lock()
        assert self.systemStockageAccessError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageAccessError.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.systemStockageAccessError.accessorName == "new user"
        assert self.systemStockageAccessError.accessType == "write"
        assert self.systemStockageAccessError.targetFolderPath == "data/new"
        assert self.systemStockageAccessError.targetFolderName == "new"
        assert self.systemStockageAccessError.targetFolderSize == 200
        assert self.systemStockageAccessError.targetFolderFileCount == 13
        assert self.systemStockageAccessError.targetStockageTotalMemory == 2000
        assert self.systemStockageAccessError.targetStockageAvailableMemory == 100
        assert self.systemStockageAccessError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageAccessError.targetComponentName == "new component"
        assert self.systemStockageAccessError.targetComponentType == "soundCard"
        assert self.systemStockageAccessError.targetSystemId == 8
        assert self.systemStockageAccessError.targetId == 43
        assert self.systemStockageAccessError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageAccessError.targetClassName == "NewTarget"
        assert self.systemStockageAccessError.targetClassId == 11
        assert self.systemStockageAccessError.targetClassCode == 257
        assert self.systemStockageAccessError.description == "updated"

        assert self.systemStockageAccessError.update({"unknownKey": 1}) == False
        assert self.systemStockageAccessError.update("not_a_dict") == False
        assert self.systemStockageAccessError.update({"readOnly": True}) == True
        assert self.systemStockageAccessError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageAccessError.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.systemStockageAccessError.checksum
        assert "checksum" not in self.systemStockageAccessError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageAccessError(readOnly=False)
        assert target.from_dict(self.systemStockageAccessError.to_dict()) == True
        assert target == self.systemStockageAccessError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageAccessError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageAccessError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageAccessError)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.systemStockageAccessError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageAccessError.uuid == "restored-uuid"
        assert self.systemStockageAccessError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageAccessError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageAccessError.checksum
        assert self.systemStockageAccessError.restore_identity({}) == False
        assert self.systemStockageAccessError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageAccessError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageAccessError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageAccessError.clone()
            assert clone.uuid != self.systemStockageAccessError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageAccessError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageAccessError = self.build_systemStockageAccessError(readOnly=True)
        assert lockedSystemStockageAccessError.unlock() == True
        assert lockedSystemStockageAccessError.instanceVersion == 2
        assert lockedSystemStockageAccessError.unlock() == False
        assert lockedSystemStockageAccessError.instanceVersion == 2
