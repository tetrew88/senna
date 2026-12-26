"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageChecksumVerified import *

class Test_systemStockageChecksumVerified_u(unittest.TestCase):
    """
        testing class of the SystemStockageChecksumVerified

            attribute:
                systemStockageChecksumVerified: class to test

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
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemStockageChecksumVerified(self, readOnly: bool = False):
        return SystemStockageChecksumVerified(
            id=1,
            isValid=False,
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
            eventType="systemStockageChecksumVerified",
            event="system stockage checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageChecksumVerified",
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
            self.systemStockageChecksumVerified = self.build_systemStockageChecksumVerified()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageChecksumVerified, SystemStockageChecksumVerified)
        assert isinstance(self.systemStockageChecksumVerified, SystemStockageAccessEvent)
        assert isinstance(self.systemStockageChecksumVerified, SystemStockageEvent)
        assert isinstance(self.systemStockageChecksumVerified, FolderChecksumVerified)
        assert isinstance(self.systemStockageChecksumVerified, FolderAccessEvent)
        assert isinstance(self.systemStockageChecksumVerified, FolderEvent)
        assert isinstance(self.systemStockageChecksumVerified, SystemComponentChecksumVerified)
        assert isinstance(self.systemStockageChecksumVerified, SystemComponentAccessEvent)
        assert isinstance(self.systemStockageChecksumVerified, SystemComponentEvent)
        assert isinstance(self.systemStockageChecksumVerified, ClassAccessEvent)
        assert isinstance(self.systemStockageChecksumVerified, ClassEvent)
        assert isinstance(self.systemStockageChecksumVerified, Event)
        assert isinstance(self.systemStockageChecksumVerified, MainClass)
        assert isinstance(self.systemStockageChecksumVerified, Exception)

        assert self.systemStockageChecksumVerified.id == 1
        assert self.systemStockageChecksumVerified.isValid == False
        assert self.systemStockageChecksumVerified.accessorName == "test user"
        assert self.systemStockageChecksumVerified.accessType == "read"
        assert self.systemStockageChecksumVerified.targetFolderPath == "data/disk"
        assert self.systemStockageChecksumVerified.targetFolderName == "disk"
        assert self.systemStockageChecksumVerified.targetFolderSize == 100
        assert self.systemStockageChecksumVerified.targetFolderFileCount == 12
        assert self.systemStockageChecksumVerified.targetStockageTotalMemory == 1000
        assert self.systemStockageChecksumVerified.targetStockageAvailableMemory == 750
        assert self.systemStockageChecksumVerified.targetStockageUsagePercentage == 25.0
        assert self.systemStockageChecksumVerified.targetComponentName == "test component"
        assert self.systemStockageChecksumVerified.targetComponentType == "graphicCard"
        assert self.systemStockageChecksumVerified.targetSystemId == 7
        assert self.systemStockageChecksumVerified.targetId == 42
        assert self.systemStockageChecksumVerified.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageChecksumVerified.targetClassName == "TestTarget"
        assert self.systemStockageChecksumVerified.targetClassId == 10
        assert self.systemStockageChecksumVerified.targetClassCode == 256
        assert self.systemStockageChecksumVerified.eventType == "systemStockageChecksumVerified"
        assert self.systemStockageChecksumVerified.event == "system stockage checksum verified"
        assert self.systemStockageChecksumVerified.classType == "SystemStockageChecksumVerified"
        assert self.systemStockageChecksumVerified.className == "SystemStockageChecksumVerified"
        assert self.systemStockageChecksumVerified.isConform == True

    def test_creation(self):
        defaultSystemStockageChecksumVerified = SystemStockageChecksumVerified()
        assert defaultSystemStockageChecksumVerified.id == 0
        assert defaultSystemStockageChecksumVerified.readOnly == True
        assert defaultSystemStockageChecksumVerified.isValid == True
        assert defaultSystemStockageChecksumVerified.accessorName == ""
        assert defaultSystemStockageChecksumVerified.accessType == "verify"
        assert defaultSystemStockageChecksumVerified.targetFolderPath == ""
        assert defaultSystemStockageChecksumVerified.targetFolderName == ""
        assert defaultSystemStockageChecksumVerified.targetFolderSize == -1
        assert defaultSystemStockageChecksumVerified.targetFolderFileCount == -1
        assert defaultSystemStockageChecksumVerified.targetStockageTotalMemory == -1
        assert defaultSystemStockageChecksumVerified.targetStockageAvailableMemory == -1
        assert defaultSystemStockageChecksumVerified.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageChecksumVerified.targetComponentName == ""
        assert defaultSystemStockageChecksumVerified.targetComponentType == ""
        assert defaultSystemStockageChecksumVerified.targetSystemId == 0
        assert defaultSystemStockageChecksumVerified.targetId == 0
        assert defaultSystemStockageChecksumVerified.targetClassUuid == ""
        assert defaultSystemStockageChecksumVerified.targetClassName == ""
        assert defaultSystemStockageChecksumVerified.targetClassId == 0
        assert defaultSystemStockageChecksumVerified.targetClassCode == 0
        assert defaultSystemStockageChecksumVerified.eventType == "systemStockageAccessEvent"
        assert defaultSystemStockageChecksumVerified.event == "system stockage checksum verified"
        assert defaultSystemStockageChecksumVerified.eventCode == 0
        assert defaultSystemStockageChecksumVerified.eventLevel == 0
        assert defaultSystemStockageChecksumVerified.classType == "SystemStockageChecksumVerified"
        assert defaultSystemStockageChecksumVerified.className == "SystemStockageChecksumVerified"
        assert defaultSystemStockageChecksumVerified.isConform == True

        with self.assertRaises(SystemStockageChecksumVerified):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(SystemStockageAccessEvent):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(FolderChecksumVerified):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(FolderAccessEvent):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(SystemComponentChecksumVerified):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageChecksumVerified
        with self.assertRaises(Event):
            raise defaultSystemStockageChecksumVerified

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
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
                SystemStockageChecksumVerified(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageChecksumVerified.to_dict()
        createdSystemStockageChecksumVerified = SystemStockageChecksumVerified.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageChecksumVerified, SystemStockageChecksumVerified)
        assert createdSystemStockageChecksumVerified == self.systemStockageChecksumVerified
        assert createdSystemStockageChecksumVerified.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageChecksumVerified.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageChecksumVerified = SystemStockageChecksumVerified.__init_from_json__(self.systemStockageChecksumVerified.to_json())
        assert isinstance(createdSystemStockageChecksumVerified, SystemStockageChecksumVerified)
        assert createdSystemStockageChecksumVerified == self.systemStockageChecksumVerified

        with self.assertRaises(TypeError):
            SystemStockageChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageChecksumVerified.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageChecksumVerified = SystemStockageChecksumVerified.__init_from_bytes__(self.systemStockageChecksumVerified.to_bytes())
        assert isinstance(createdSystemStockageChecksumVerified, SystemStockageChecksumVerified)
        assert createdSystemStockageChecksumVerified == self.systemStockageChecksumVerified

        with self.assertRaises(TypeError):
            SystemStockageChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageChecksumVerified.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isValid", True, "bad_bool"),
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
            setattr(self.systemStockageChecksumVerified, attributeName, newValue)
            assert getattr(self.systemStockageChecksumVerified, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageChecksumVerified, attributeName, badValue)
            assert getattr(self.systemStockageChecksumVerified, attributeName) == newValue

            self.systemStockageChecksumVerified.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageChecksumVerified, attributeName, newValue)
            self.systemStockageChecksumVerified.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageChecksumVerified.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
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
            value = getattr(self.systemStockageChecksumVerified, attributeName)
            setattr(self.systemStockageChecksumVerified, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageChecksumVerified, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageChecksumVerified.check_attributes_conformity() == False
            assert self.systemStockageChecksumVerified.isConform == False
            assert str(self.systemStockageChecksumVerified) == NOT_CONFORM_TEXT

            setattr(self.systemStockageChecksumVerified, f"_{attributeName}", value)
            assert getattr(self.systemStockageChecksumVerified, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageChecksumVerified.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageChecksumVerified.set_target_from_instance(source) == True
        assert self.systemStockageChecksumVerified.targetId == 55
        assert self.systemStockageChecksumVerified.targetClassUuid == source.uuid
        assert self.systemStockageChecksumVerified.targetClassName == source.className
        assert self.systemStockageChecksumVerified.targetClassId == 12
        assert self.systemStockageChecksumVerified.targetClassCode == 0x120
        assert self.systemStockageChecksumVerified.targetComponentName == source.componentName
        assert self.systemStockageChecksumVerified.targetComponentType == source.componentType
        assert self.systemStockageChecksumVerified.targetSystemId == source.systemId
        assert self.systemStockageChecksumVerified.targetFolderPath == source.folderPath
        assert self.systemStockageChecksumVerified.targetFolderName == source.folderName
        assert self.systemStockageChecksumVerified.targetFolderSize == source.folderSize
        assert self.systemStockageChecksumVerified.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageChecksumVerified.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageChecksumVerified.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageChecksumVerified.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageChecksumVerified.set_target_from_instance(badSource) == False
        assert self.systemStockageChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.systemStockageChecksumVerified.set_target_from_instance(source) == False

        self.systemStockageChecksumVerified.lock()
        assert self.systemStockageChecksumVerified.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageChecksumVerified.set_target_from_component(source) == True
        assert self.systemStockageChecksumVerified.targetId == 55
        assert self.systemStockageChecksumVerified.targetClassUuid == source.uuid
        assert self.systemStockageChecksumVerified.targetClassName == source.className
        assert self.systemStockageChecksumVerified.targetClassId == 12
        assert self.systemStockageChecksumVerified.targetClassCode == 0x120
        assert self.systemStockageChecksumVerified.targetComponentName == source.componentName
        assert self.systemStockageChecksumVerified.targetComponentType == source.componentType
        assert self.systemStockageChecksumVerified.targetSystemId == source.systemId
        assert self.systemStockageChecksumVerified.targetFolderPath == source.folderPath
        assert self.systemStockageChecksumVerified.targetFolderName == source.folderName
        assert self.systemStockageChecksumVerified.targetFolderSize == source.folderSize
        assert self.systemStockageChecksumVerified.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageChecksumVerified.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageChecksumVerified.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageChecksumVerified.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageChecksumVerified.set_target_from_component(badSource) == False
        assert self.systemStockageChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.systemStockageChecksumVerified.set_target_from_component(source) == False

        self.systemStockageChecksumVerified.lock()
        assert self.systemStockageChecksumVerified.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageChecksumVerified.set_target_from_folder(source) == True
        assert self.systemStockageChecksumVerified.targetId == 55
        assert self.systemStockageChecksumVerified.targetClassUuid == source.uuid
        assert self.systemStockageChecksumVerified.targetClassName == source.className
        assert self.systemStockageChecksumVerified.targetClassId == 12
        assert self.systemStockageChecksumVerified.targetClassCode == 0x120
        assert self.systemStockageChecksumVerified.targetComponentName == source.componentName
        assert self.systemStockageChecksumVerified.targetComponentType == source.componentType
        assert self.systemStockageChecksumVerified.targetSystemId == source.systemId
        assert self.systemStockageChecksumVerified.targetFolderPath == source.folderPath
        assert self.systemStockageChecksumVerified.targetFolderName == source.folderName
        assert self.systemStockageChecksumVerified.targetFolderSize == source.folderSize
        assert self.systemStockageChecksumVerified.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageChecksumVerified.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageChecksumVerified.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageChecksumVerified.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageChecksumVerified.set_target_from_folder(badSource) == False
        assert self.systemStockageChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.systemStockageChecksumVerified.set_target_from_folder(source) == False

        self.systemStockageChecksumVerified.lock()
        assert self.systemStockageChecksumVerified.set_target_from_folder(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.systemStockageChecksumVerified.verify_instance_checksum(source, source.checksum) == True
        assert self.systemStockageChecksumVerified.isValid == True
        assert self.systemStockageChecksumVerified.targetId == 55
        assert self.systemStockageChecksumVerified.verify_instance_checksum(source, "bad checksum") == True
        assert self.systemStockageChecksumVerified.isValid == False
        assert self.systemStockageChecksumVerified.verify_instance_checksum(source, 123) == False
        assert self.systemStockageChecksumVerified.verify_instance_checksum(Folder(), "bad checksum") == False

        source._componentName = 123
        assert self.systemStockageChecksumVerified.verify_instance_checksum(source, "bad checksum") == False

        self.systemStockageChecksumVerified.lock()
        assert self.systemStockageChecksumVerified.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageChecksumVerified.update({
            "isValid": True,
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
        assert self.systemStockageChecksumVerified.isValid == True
        assert self.systemStockageChecksumVerified.accessorName == "new user"
        assert self.systemStockageChecksumVerified.accessType == "write"
        assert self.systemStockageChecksumVerified.targetFolderPath == "data/new"
        assert self.systemStockageChecksumVerified.targetFolderName == "new"
        assert self.systemStockageChecksumVerified.targetFolderSize == 200
        assert self.systemStockageChecksumVerified.targetFolderFileCount == 13
        assert self.systemStockageChecksumVerified.targetStockageTotalMemory == 2000
        assert self.systemStockageChecksumVerified.targetStockageAvailableMemory == 100
        assert self.systemStockageChecksumVerified.targetStockageUsagePercentage == 95.5
        assert self.systemStockageChecksumVerified.targetComponentName == "new component"
        assert self.systemStockageChecksumVerified.targetComponentType == "soundCard"
        assert self.systemStockageChecksumVerified.targetSystemId == 8
        assert self.systemStockageChecksumVerified.targetId == 43
        assert self.systemStockageChecksumVerified.targetClassUuid == "new-target-uuid"
        assert self.systemStockageChecksumVerified.targetClassName == "NewTarget"
        assert self.systemStockageChecksumVerified.targetClassId == 11
        assert self.systemStockageChecksumVerified.targetClassCode == 257
        assert self.systemStockageChecksumVerified.description == "updated"

        assert self.systemStockageChecksumVerified.update({"unknownKey": 1}) == False
        assert self.systemStockageChecksumVerified.update("not_a_dict") == False
        assert self.systemStockageChecksumVerified.update({"readOnly": True}) == True
        assert self.systemStockageChecksumVerified.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageChecksumVerified.to_dict()
        assert data["isValid"] == False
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
        assert data["checksum"] == self.systemStockageChecksumVerified.checksum
        assert "checksum" not in self.systemStockageChecksumVerified.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageChecksumVerified(readOnly=False)
        assert target.from_dict(self.systemStockageChecksumVerified.to_dict()) == True
        assert target == self.systemStockageChecksumVerified

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageChecksumVerified.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageChecksumVerified.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageChecksumVerified)
        assert "isValid: False" in text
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
        assert self.systemStockageChecksumVerified.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageChecksumVerified.uuid == "restored-uuid"
        assert self.systemStockageChecksumVerified.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageChecksumVerified.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageChecksumVerified.checksum
        assert self.systemStockageChecksumVerified.restore_identity({}) == False
        assert self.systemStockageChecksumVerified.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageChecksumVerified.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageChecksumVerified.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageChecksumVerified.clone()
            assert clone.uuid != self.systemStockageChecksumVerified.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageChecksumVerified.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageChecksumVerified = self.build_systemStockageChecksumVerified(readOnly=True)
        assert lockedSystemStockageChecksumVerified.unlock() == True
        assert lockedSystemStockageChecksumVerified.instanceVersion == 2
        assert lockedSystemStockageChecksumVerified.unlock() == False
        assert lockedSystemStockageChecksumVerified.instanceVersion == 2
