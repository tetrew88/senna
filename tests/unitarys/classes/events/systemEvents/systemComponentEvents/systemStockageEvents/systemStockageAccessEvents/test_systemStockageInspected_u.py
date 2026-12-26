"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageInspected import *

class Test_systemStockageInspected_u(unittest.TestCase):
    """
        testing class of the SystemStockageInspected

            attribute:
                systemStockageInspected: class to test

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

    def build_systemStockageInspected(self, readOnly: bool = False):
        return SystemStockageInspected(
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
            eventType="systemStockageInspected",
            event="system stockage inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageInspected",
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
            self.systemStockageInspected = self.build_systemStockageInspected()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageInspected, SystemStockageInspected)
        assert isinstance(self.systemStockageInspected, SystemStockageAccessEvent)
        assert isinstance(self.systemStockageInspected, SystemStockageEvent)
        assert isinstance(self.systemStockageInspected, FolderInspected)
        assert isinstance(self.systemStockageInspected, FolderAccessEvent)
        assert isinstance(self.systemStockageInspected, FolderEvent)
        assert isinstance(self.systemStockageInspected, SystemComponentInspected)
        assert isinstance(self.systemStockageInspected, SystemComponentAccessEvent)
        assert isinstance(self.systemStockageInspected, SystemComponentEvent)
        assert isinstance(self.systemStockageInspected, ClassAccessEvent)
        assert isinstance(self.systemStockageInspected, ClassEvent)
        assert isinstance(self.systemStockageInspected, Event)
        assert isinstance(self.systemStockageInspected, MainClass)
        assert isinstance(self.systemStockageInspected, Exception)

        assert self.systemStockageInspected.id == 1
        assert self.systemStockageInspected.accessorName == "test user"
        assert self.systemStockageInspected.accessType == "read"
        assert self.systemStockageInspected.targetFolderPath == "data/disk"
        assert self.systemStockageInspected.targetFolderName == "disk"
        assert self.systemStockageInspected.targetFolderSize == 100
        assert self.systemStockageInspected.targetFolderFileCount == 12
        assert self.systemStockageInspected.targetStockageTotalMemory == 1000
        assert self.systemStockageInspected.targetStockageAvailableMemory == 750
        assert self.systemStockageInspected.targetStockageUsagePercentage == 25.0
        assert self.systemStockageInspected.targetComponentName == "test component"
        assert self.systemStockageInspected.targetComponentType == "graphicCard"
        assert self.systemStockageInspected.targetSystemId == 7
        assert self.systemStockageInspected.targetId == 42
        assert self.systemStockageInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageInspected.targetClassName == "TestTarget"
        assert self.systemStockageInspected.targetClassId == 10
        assert self.systemStockageInspected.targetClassCode == 256
        assert self.systemStockageInspected.eventType == "systemStockageInspected"
        assert self.systemStockageInspected.event == "system stockage inspected"
        assert self.systemStockageInspected.classType == "SystemStockageInspected"
        assert self.systemStockageInspected.className == "SystemStockageInspected"
        assert self.systemStockageInspected.isConform == True

    def test_creation(self):
        defaultSystemStockageInspected = SystemStockageInspected()
        assert defaultSystemStockageInspected.id == 0
        assert defaultSystemStockageInspected.readOnly == True
        assert defaultSystemStockageInspected.accessorName == ""
        assert defaultSystemStockageInspected.accessType == "inspect"
        assert defaultSystemStockageInspected.targetFolderPath == ""
        assert defaultSystemStockageInspected.targetFolderName == ""
        assert defaultSystemStockageInspected.targetFolderSize == -1
        assert defaultSystemStockageInspected.targetFolderFileCount == -1
        assert defaultSystemStockageInspected.targetStockageTotalMemory == -1
        assert defaultSystemStockageInspected.targetStockageAvailableMemory == -1
        assert defaultSystemStockageInspected.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageInspected.targetComponentName == ""
        assert defaultSystemStockageInspected.targetComponentType == ""
        assert defaultSystemStockageInspected.targetSystemId == 0
        assert defaultSystemStockageInspected.targetId == 0
        assert defaultSystemStockageInspected.targetClassUuid == ""
        assert defaultSystemStockageInspected.targetClassName == ""
        assert defaultSystemStockageInspected.targetClassId == 0
        assert defaultSystemStockageInspected.targetClassCode == 0
        assert defaultSystemStockageInspected.eventType == "systemStockageAccessEvent"
        assert defaultSystemStockageInspected.event == "system stockage inspected"
        assert defaultSystemStockageInspected.eventCode == 0
        assert defaultSystemStockageInspected.eventLevel == 0
        assert defaultSystemStockageInspected.classType == "SystemStockageInspected"
        assert defaultSystemStockageInspected.className == "SystemStockageInspected"
        assert defaultSystemStockageInspected.isConform == True

        with self.assertRaises(SystemStockageInspected):
            raise defaultSystemStockageInspected
        with self.assertRaises(SystemStockageAccessEvent):
            raise defaultSystemStockageInspected
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageInspected
        with self.assertRaises(FolderInspected):
            raise defaultSystemStockageInspected
        with self.assertRaises(FolderAccessEvent):
            raise defaultSystemStockageInspected
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageInspected
        with self.assertRaises(SystemComponentInspected):
            raise defaultSystemStockageInspected
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultSystemStockageInspected
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageInspected
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemStockageInspected
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageInspected
        with self.assertRaises(Event):
            raise defaultSystemStockageInspected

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
                SystemStockageInspected(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageInspected.to_dict()
        createdSystemStockageInspected = SystemStockageInspected.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageInspected, SystemStockageInspected)
        assert createdSystemStockageInspected == self.systemStockageInspected
        assert createdSystemStockageInspected.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageInspected.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageInspected = SystemStockageInspected.__init_from_json__(self.systemStockageInspected.to_json())
        assert isinstance(createdSystemStockageInspected, SystemStockageInspected)
        assert createdSystemStockageInspected == self.systemStockageInspected

        with self.assertRaises(TypeError):
            SystemStockageInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageInspected.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageInspected = SystemStockageInspected.__init_from_bytes__(self.systemStockageInspected.to_bytes())
        assert isinstance(createdSystemStockageInspected, SystemStockageInspected)
        assert createdSystemStockageInspected == self.systemStockageInspected

        with self.assertRaises(TypeError):
            SystemStockageInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageInspected.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageInspected, attributeName, newValue)
            assert getattr(self.systemStockageInspected, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageInspected, attributeName, badValue)
            assert getattr(self.systemStockageInspected, attributeName) == newValue

            self.systemStockageInspected.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageInspected, attributeName, newValue)
            self.systemStockageInspected.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageInspected.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageInspected, attributeName)
            setattr(self.systemStockageInspected, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageInspected, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageInspected.check_attributes_conformity() == False
            assert self.systemStockageInspected.isConform == False
            assert str(self.systemStockageInspected) == NOT_CONFORM_TEXT

            setattr(self.systemStockageInspected, f"_{attributeName}", value)
            assert getattr(self.systemStockageInspected, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageInspected.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageInspected.set_target_from_instance(source) == True
        assert self.systemStockageInspected.targetId == 55
        assert self.systemStockageInspected.targetClassUuid == source.uuid
        assert self.systemStockageInspected.targetClassName == source.className
        assert self.systemStockageInspected.targetClassId == 12
        assert self.systemStockageInspected.targetClassCode == 0x120
        assert self.systemStockageInspected.targetComponentName == source.componentName
        assert self.systemStockageInspected.targetComponentType == source.componentType
        assert self.systemStockageInspected.targetSystemId == source.systemId
        assert self.systemStockageInspected.targetFolderPath == source.folderPath
        assert self.systemStockageInspected.targetFolderName == source.folderName
        assert self.systemStockageInspected.targetFolderSize == source.folderSize
        assert self.systemStockageInspected.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInspected.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInspected.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInspected.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInspected.set_target_from_instance(badSource) == False
        assert self.systemStockageInspected.targetId == 55

        source._componentName = 123
        assert self.systemStockageInspected.set_target_from_instance(source) == False

        self.systemStockageInspected.lock()
        assert self.systemStockageInspected.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageInspected.set_target_from_component(source) == True
        assert self.systemStockageInspected.targetId == 55
        assert self.systemStockageInspected.targetClassUuid == source.uuid
        assert self.systemStockageInspected.targetClassName == source.className
        assert self.systemStockageInspected.targetClassId == 12
        assert self.systemStockageInspected.targetClassCode == 0x120
        assert self.systemStockageInspected.targetComponentName == source.componentName
        assert self.systemStockageInspected.targetComponentType == source.componentType
        assert self.systemStockageInspected.targetSystemId == source.systemId
        assert self.systemStockageInspected.targetFolderPath == source.folderPath
        assert self.systemStockageInspected.targetFolderName == source.folderName
        assert self.systemStockageInspected.targetFolderSize == source.folderSize
        assert self.systemStockageInspected.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInspected.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInspected.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInspected.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInspected.set_target_from_component(badSource) == False
        assert self.systemStockageInspected.targetId == 55

        source._componentName = 123
        assert self.systemStockageInspected.set_target_from_component(source) == False

        self.systemStockageInspected.lock()
        assert self.systemStockageInspected.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageInspected.set_target_from_folder(source) == True
        assert self.systemStockageInspected.targetId == 55
        assert self.systemStockageInspected.targetClassUuid == source.uuid
        assert self.systemStockageInspected.targetClassName == source.className
        assert self.systemStockageInspected.targetClassId == 12
        assert self.systemStockageInspected.targetClassCode == 0x120
        assert self.systemStockageInspected.targetComponentName == source.componentName
        assert self.systemStockageInspected.targetComponentType == source.componentType
        assert self.systemStockageInspected.targetSystemId == source.systemId
        assert self.systemStockageInspected.targetFolderPath == source.folderPath
        assert self.systemStockageInspected.targetFolderName == source.folderName
        assert self.systemStockageInspected.targetFolderSize == source.folderSize
        assert self.systemStockageInspected.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInspected.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInspected.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInspected.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInspected.set_target_from_folder(badSource) == False
        assert self.systemStockageInspected.targetId == 55

        source._componentName = 123
        assert self.systemStockageInspected.set_target_from_folder(source) == False

        self.systemStockageInspected.lock()
        assert self.systemStockageInspected.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageInspected.update({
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
        assert self.systemStockageInspected.accessorName == "new user"
        assert self.systemStockageInspected.accessType == "write"
        assert self.systemStockageInspected.targetFolderPath == "data/new"
        assert self.systemStockageInspected.targetFolderName == "new"
        assert self.systemStockageInspected.targetFolderSize == 200
        assert self.systemStockageInspected.targetFolderFileCount == 13
        assert self.systemStockageInspected.targetStockageTotalMemory == 2000
        assert self.systemStockageInspected.targetStockageAvailableMemory == 100
        assert self.systemStockageInspected.targetStockageUsagePercentage == 95.5
        assert self.systemStockageInspected.targetComponentName == "new component"
        assert self.systemStockageInspected.targetComponentType == "soundCard"
        assert self.systemStockageInspected.targetSystemId == 8
        assert self.systemStockageInspected.targetId == 43
        assert self.systemStockageInspected.targetClassUuid == "new-target-uuid"
        assert self.systemStockageInspected.targetClassName == "NewTarget"
        assert self.systemStockageInspected.targetClassId == 11
        assert self.systemStockageInspected.targetClassCode == 257
        assert self.systemStockageInspected.description == "updated"

        assert self.systemStockageInspected.update({"unknownKey": 1}) == False
        assert self.systemStockageInspected.update("not_a_dict") == False
        assert self.systemStockageInspected.update({"readOnly": True}) == True
        assert self.systemStockageInspected.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageInspected.to_dict()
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
        assert data["checksum"] == self.systemStockageInspected.checksum
        assert "checksum" not in self.systemStockageInspected.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageInspected(readOnly=False)
        assert target.from_dict(self.systemStockageInspected.to_dict()) == True
        assert target == self.systemStockageInspected

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageInspected.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageInspected.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageInspected)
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
        assert self.systemStockageInspected.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageInspected.uuid == "restored-uuid"
        assert self.systemStockageInspected.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageInspected.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageInspected.checksum
        assert self.systemStockageInspected.restore_identity({}) == False
        assert self.systemStockageInspected.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageInspected.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageInspected.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageInspected.clone()
            assert clone.uuid != self.systemStockageInspected.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageInspected.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageInspected = self.build_systemStockageInspected(readOnly=True)
        assert lockedSystemStockageInspected.unlock() == True
        assert lockedSystemStockageInspected.instanceVersion == 2
        assert lockedSystemStockageInspected.unlock() == False
        assert lockedSystemStockageInspected.instanceVersion == 2
