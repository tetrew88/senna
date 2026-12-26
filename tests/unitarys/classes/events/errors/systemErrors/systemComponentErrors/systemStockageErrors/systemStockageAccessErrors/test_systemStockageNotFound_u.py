"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageNotFound import *

class Test_systemStockageNotFound_u(unittest.TestCase):
    """
        testing class of the SystemStockageNotFound

            attribute:
                systemStockageNotFound: class to test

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

    def build_systemStockageNotFound(self, readOnly: bool = False):
        return SystemStockageNotFound(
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
            eventType="systemStockageNotFound",
            event="system stockage not found",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageNotFound",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageNotFound",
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
            self.systemStockageNotFound = self.build_systemStockageNotFound()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageNotFound, SystemStockageNotFound)
        assert isinstance(self.systemStockageNotFound, SystemStockageAccessError)
        assert isinstance(self.systemStockageNotFound, SystemStockageError)
        assert isinstance(self.systemStockageNotFound, SystemStockageEvent)
        assert isinstance(self.systemStockageNotFound, FolderAccessError)
        assert isinstance(self.systemStockageNotFound, FolderError)
        assert isinstance(self.systemStockageNotFound, FolderEvent)
        assert isinstance(self.systemStockageNotFound, SystemComponentAccessError)
        assert isinstance(self.systemStockageNotFound, SystemComponentError)
        assert isinstance(self.systemStockageNotFound, SystemComponentEvent)
        assert isinstance(self.systemStockageNotFound, ClassAccessError)
        assert isinstance(self.systemStockageNotFound, ClassAccessEvent)
        assert isinstance(self.systemStockageNotFound, ClassError)
        assert isinstance(self.systemStockageNotFound, ClassEvent)
        assert isinstance(self.systemStockageNotFound, Error)
        assert isinstance(self.systemStockageNotFound, Event)
        assert isinstance(self.systemStockageNotFound, MainClass)
        assert isinstance(self.systemStockageNotFound, Exception)

        assert self.systemStockageNotFound.id == 1
        assert self.systemStockageNotFound.accessorName == "test user"
        assert self.systemStockageNotFound.accessType == "read"
        assert self.systemStockageNotFound.targetFolderPath == "data/disk"
        assert self.systemStockageNotFound.targetFolderName == "disk"
        assert self.systemStockageNotFound.targetFolderSize == 100
        assert self.systemStockageNotFound.targetFolderFileCount == 12
        assert self.systemStockageNotFound.targetStockageTotalMemory == 1000
        assert self.systemStockageNotFound.targetStockageAvailableMemory == 750
        assert self.systemStockageNotFound.targetStockageUsagePercentage == 25.0
        assert self.systemStockageNotFound.targetComponentName == "test component"
        assert self.systemStockageNotFound.targetComponentType == "graphicCard"
        assert self.systemStockageNotFound.targetSystemId == 7
        assert self.systemStockageNotFound.targetId == 42
        assert self.systemStockageNotFound.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageNotFound.targetClassName == "TestTarget"
        assert self.systemStockageNotFound.targetClassId == 10
        assert self.systemStockageNotFound.targetClassCode == 256
        assert self.systemStockageNotFound.eventType == "systemStockageNotFound"
        assert self.systemStockageNotFound.event == "system stockage not found"
        assert self.systemStockageNotFound.classType == "SystemStockageNotFound"
        assert self.systemStockageNotFound.className == "SystemStockageNotFound"
        assert self.systemStockageNotFound.isConform == True

    def test_creation(self):
        defaultSystemStockageNotFound = SystemStockageNotFound()
        assert defaultSystemStockageNotFound.id == 0
        assert defaultSystemStockageNotFound.readOnly == True
        assert defaultSystemStockageNotFound.accessorName == ""
        assert defaultSystemStockageNotFound.accessType == "read"
        assert defaultSystemStockageNotFound.targetFolderPath == ""
        assert defaultSystemStockageNotFound.targetFolderName == ""
        assert defaultSystemStockageNotFound.targetFolderSize == -1
        assert defaultSystemStockageNotFound.targetFolderFileCount == -1
        assert defaultSystemStockageNotFound.targetStockageTotalMemory == -1
        assert defaultSystemStockageNotFound.targetStockageAvailableMemory == -1
        assert defaultSystemStockageNotFound.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageNotFound.targetComponentName == ""
        assert defaultSystemStockageNotFound.targetComponentType == ""
        assert defaultSystemStockageNotFound.targetSystemId == 0
        assert defaultSystemStockageNotFound.targetId == 0
        assert defaultSystemStockageNotFound.targetClassUuid == ""
        assert defaultSystemStockageNotFound.targetClassName == ""
        assert defaultSystemStockageNotFound.targetClassId == 0
        assert defaultSystemStockageNotFound.targetClassCode == 0
        assert defaultSystemStockageNotFound.eventType == "systemStockageAccessError"
        assert defaultSystemStockageNotFound.event == "system stockage not found"
        assert defaultSystemStockageNotFound.eventCode == 404
        assert defaultSystemStockageNotFound.eventLevel == 3
        assert defaultSystemStockageNotFound.classType == "SystemStockageNotFound"
        assert defaultSystemStockageNotFound.className == "SystemStockageNotFound"
        assert defaultSystemStockageNotFound.isConform == True

        with self.assertRaises(SystemStockageNotFound):
            raise defaultSystemStockageNotFound
        with self.assertRaises(SystemStockageAccessError):
            raise defaultSystemStockageNotFound
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageNotFound
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageNotFound
        with self.assertRaises(FolderAccessError):
            raise defaultSystemStockageNotFound
        with self.assertRaises(FolderError):
            raise defaultSystemStockageNotFound
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageNotFound
        with self.assertRaises(SystemComponentAccessError):
            raise defaultSystemStockageNotFound
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageNotFound
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageNotFound
        with self.assertRaises(ClassAccessError):
            raise defaultSystemStockageNotFound
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemStockageNotFound
        with self.assertRaises(ClassError):
            raise defaultSystemStockageNotFound
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageNotFound
        with self.assertRaises(Error):
            raise defaultSystemStockageNotFound
        with self.assertRaises(Event):
            raise defaultSystemStockageNotFound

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
                SystemStockageNotFound(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageNotFound.to_dict()
        createdSystemStockageNotFound = SystemStockageNotFound.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageNotFound, SystemStockageNotFound)
        assert createdSystemStockageNotFound == self.systemStockageNotFound
        assert createdSystemStockageNotFound.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageNotFound.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageNotFound.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageNotFound = SystemStockageNotFound.__init_from_json__(self.systemStockageNotFound.to_json())
        assert isinstance(createdSystemStockageNotFound, SystemStockageNotFound)
        assert createdSystemStockageNotFound == self.systemStockageNotFound

        with self.assertRaises(TypeError):
            SystemStockageNotFound.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageNotFound.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageNotFound = SystemStockageNotFound.__init_from_bytes__(self.systemStockageNotFound.to_bytes())
        assert isinstance(createdSystemStockageNotFound, SystemStockageNotFound)
        assert createdSystemStockageNotFound == self.systemStockageNotFound

        with self.assertRaises(TypeError):
            SystemStockageNotFound.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageNotFound.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageNotFound, attributeName, newValue)
            assert getattr(self.systemStockageNotFound, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageNotFound, attributeName, badValue)
            assert getattr(self.systemStockageNotFound, attributeName) == newValue

            self.systemStockageNotFound.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageNotFound, attributeName, newValue)
            self.systemStockageNotFound.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageNotFound.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageNotFound, attributeName)
            setattr(self.systemStockageNotFound, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageNotFound, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageNotFound.check_attributes_conformity() == False
            assert self.systemStockageNotFound.isConform == False
            assert str(self.systemStockageNotFound) == NOT_CONFORM_TEXT

            setattr(self.systemStockageNotFound, f"_{attributeName}", value)
            assert getattr(self.systemStockageNotFound, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageNotFound.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageNotFound.set_target_from_instance(source) == True
        assert self.systemStockageNotFound.targetId == 55
        assert self.systemStockageNotFound.targetClassUuid == source.uuid
        assert self.systemStockageNotFound.targetClassName == source.className
        assert self.systemStockageNotFound.targetClassId == 12
        assert self.systemStockageNotFound.targetClassCode == 0x120
        assert self.systemStockageNotFound.targetComponentName == source.componentName
        assert self.systemStockageNotFound.targetComponentType == source.componentType
        assert self.systemStockageNotFound.targetSystemId == source.systemId
        assert self.systemStockageNotFound.targetFolderPath == source.folderPath
        assert self.systemStockageNotFound.targetFolderName == source.folderName
        assert self.systemStockageNotFound.targetFolderSize == source.folderSize
        assert self.systemStockageNotFound.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageNotFound.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageNotFound.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageNotFound.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageNotFound.set_target_from_instance(badSource) == False
        assert self.systemStockageNotFound.targetId == 55

        source._componentName = 123
        assert self.systemStockageNotFound.set_target_from_instance(source) == False

        self.systemStockageNotFound.lock()
        assert self.systemStockageNotFound.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageNotFound.set_target_from_component(source) == True
        assert self.systemStockageNotFound.targetId == 55
        assert self.systemStockageNotFound.targetClassUuid == source.uuid
        assert self.systemStockageNotFound.targetClassName == source.className
        assert self.systemStockageNotFound.targetClassId == 12
        assert self.systemStockageNotFound.targetClassCode == 0x120
        assert self.systemStockageNotFound.targetComponentName == source.componentName
        assert self.systemStockageNotFound.targetComponentType == source.componentType
        assert self.systemStockageNotFound.targetSystemId == source.systemId
        assert self.systemStockageNotFound.targetFolderPath == source.folderPath
        assert self.systemStockageNotFound.targetFolderName == source.folderName
        assert self.systemStockageNotFound.targetFolderSize == source.folderSize
        assert self.systemStockageNotFound.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageNotFound.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageNotFound.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageNotFound.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageNotFound.set_target_from_component(badSource) == False
        assert self.systemStockageNotFound.targetId == 55

        source._componentName = 123
        assert self.systemStockageNotFound.set_target_from_component(source) == False

        self.systemStockageNotFound.lock()
        assert self.systemStockageNotFound.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageNotFound.set_target_from_folder(source) == True
        assert self.systemStockageNotFound.targetId == 55
        assert self.systemStockageNotFound.targetClassUuid == source.uuid
        assert self.systemStockageNotFound.targetClassName == source.className
        assert self.systemStockageNotFound.targetClassId == 12
        assert self.systemStockageNotFound.targetClassCode == 0x120
        assert self.systemStockageNotFound.targetComponentName == source.componentName
        assert self.systemStockageNotFound.targetComponentType == source.componentType
        assert self.systemStockageNotFound.targetSystemId == source.systemId
        assert self.systemStockageNotFound.targetFolderPath == source.folderPath
        assert self.systemStockageNotFound.targetFolderName == source.folderName
        assert self.systemStockageNotFound.targetFolderSize == source.folderSize
        assert self.systemStockageNotFound.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageNotFound.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageNotFound.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageNotFound.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageNotFound.set_target_from_folder(badSource) == False
        assert self.systemStockageNotFound.targetId == 55

        source._componentName = 123
        assert self.systemStockageNotFound.set_target_from_folder(source) == False

        self.systemStockageNotFound.lock()
        assert self.systemStockageNotFound.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageNotFound.update({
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
        assert self.systemStockageNotFound.accessorName == "new user"
        assert self.systemStockageNotFound.accessType == "write"
        assert self.systemStockageNotFound.targetFolderPath == "data/new"
        assert self.systemStockageNotFound.targetFolderName == "new"
        assert self.systemStockageNotFound.targetFolderSize == 200
        assert self.systemStockageNotFound.targetFolderFileCount == 13
        assert self.systemStockageNotFound.targetStockageTotalMemory == 2000
        assert self.systemStockageNotFound.targetStockageAvailableMemory == 100
        assert self.systemStockageNotFound.targetStockageUsagePercentage == 95.5
        assert self.systemStockageNotFound.targetComponentName == "new component"
        assert self.systemStockageNotFound.targetComponentType == "soundCard"
        assert self.systemStockageNotFound.targetSystemId == 8
        assert self.systemStockageNotFound.targetId == 43
        assert self.systemStockageNotFound.targetClassUuid == "new-target-uuid"
        assert self.systemStockageNotFound.targetClassName == "NewTarget"
        assert self.systemStockageNotFound.targetClassId == 11
        assert self.systemStockageNotFound.targetClassCode == 257
        assert self.systemStockageNotFound.description == "updated"

        assert self.systemStockageNotFound.update({"unknownKey": 1}) == False
        assert self.systemStockageNotFound.update("not_a_dict") == False
        assert self.systemStockageNotFound.update({"readOnly": True}) == True
        assert self.systemStockageNotFound.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageNotFound.to_dict()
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
        assert data["checksum"] == self.systemStockageNotFound.checksum
        assert "checksum" not in self.systemStockageNotFound.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageNotFound(readOnly=False)
        assert target.from_dict(self.systemStockageNotFound.to_dict()) == True
        assert target == self.systemStockageNotFound

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageNotFound.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageNotFound.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageNotFound)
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
        assert self.systemStockageNotFound.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageNotFound.uuid == "restored-uuid"
        assert self.systemStockageNotFound.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageNotFound.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageNotFound.checksum
        assert self.systemStockageNotFound.restore_identity({}) == False
        assert self.systemStockageNotFound.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageNotFound.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageNotFound.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageNotFound.clone()
            assert clone.uuid != self.systemStockageNotFound.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageNotFound.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageNotFound = self.build_systemStockageNotFound(readOnly=True)
        assert lockedSystemStockageNotFound.unlock() == True
        assert lockedSystemStockageNotFound.instanceVersion == 2
        assert lockedSystemStockageNotFound.unlock() == False
        assert lockedSystemStockageNotFound.instanceVersion == 2
