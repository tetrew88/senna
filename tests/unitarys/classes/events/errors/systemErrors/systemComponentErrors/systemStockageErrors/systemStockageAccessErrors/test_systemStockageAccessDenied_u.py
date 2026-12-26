"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessDenied import *

class Test_systemStockageAccessDenied_u(unittest.TestCase):
    """
        testing class of the SystemStockageAccessDenied

            attribute:
                systemStockageAccessDenied: class to test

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

    def build_systemStockageAccessDenied(self, readOnly: bool = False):
        return SystemStockageAccessDenied(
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
            eventType="systemStockageAccessDenied",
            event="system stockage access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAccessDenied",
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
            self.systemStockageAccessDenied = self.build_systemStockageAccessDenied()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageAccessDenied, SystemStockageAccessDenied)
        assert isinstance(self.systemStockageAccessDenied, SystemStockageAccessError)
        assert isinstance(self.systemStockageAccessDenied, SystemStockageError)
        assert isinstance(self.systemStockageAccessDenied, SystemStockageEvent)
        assert isinstance(self.systemStockageAccessDenied, FolderAccessDenied)
        assert isinstance(self.systemStockageAccessDenied, FolderAccessError)
        assert isinstance(self.systemStockageAccessDenied, FolderError)
        assert isinstance(self.systemStockageAccessDenied, FolderEvent)
        assert isinstance(self.systemStockageAccessDenied, SystemComponentAccessDenied)
        assert isinstance(self.systemStockageAccessDenied, SystemComponentAccessError)
        assert isinstance(self.systemStockageAccessDenied, SystemComponentError)
        assert isinstance(self.systemStockageAccessDenied, SystemComponentEvent)
        assert isinstance(self.systemStockageAccessDenied, ClassAccessError)
        assert isinstance(self.systemStockageAccessDenied, ClassAccessEvent)
        assert isinstance(self.systemStockageAccessDenied, ClassError)
        assert isinstance(self.systemStockageAccessDenied, ClassEvent)
        assert isinstance(self.systemStockageAccessDenied, Error)
        assert isinstance(self.systemStockageAccessDenied, Event)
        assert isinstance(self.systemStockageAccessDenied, MainClass)
        assert isinstance(self.systemStockageAccessDenied, Exception)

        assert self.systemStockageAccessDenied.id == 1
        assert self.systemStockageAccessDenied.accessorName == "test user"
        assert self.systemStockageAccessDenied.accessType == "read"
        assert self.systemStockageAccessDenied.targetFolderPath == "data/disk"
        assert self.systemStockageAccessDenied.targetFolderName == "disk"
        assert self.systemStockageAccessDenied.targetFolderSize == 100
        assert self.systemStockageAccessDenied.targetFolderFileCount == 12
        assert self.systemStockageAccessDenied.targetStockageTotalMemory == 1000
        assert self.systemStockageAccessDenied.targetStockageAvailableMemory == 750
        assert self.systemStockageAccessDenied.targetStockageUsagePercentage == 25.0
        assert self.systemStockageAccessDenied.targetComponentName == "test component"
        assert self.systemStockageAccessDenied.targetComponentType == "graphicCard"
        assert self.systemStockageAccessDenied.targetSystemId == 7
        assert self.systemStockageAccessDenied.targetId == 42
        assert self.systemStockageAccessDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageAccessDenied.targetClassName == "TestTarget"
        assert self.systemStockageAccessDenied.targetClassId == 10
        assert self.systemStockageAccessDenied.targetClassCode == 256
        assert self.systemStockageAccessDenied.eventType == "systemStockageAccessDenied"
        assert self.systemStockageAccessDenied.event == "system stockage access denied"
        assert self.systemStockageAccessDenied.classType == "SystemStockageAccessDenied"
        assert self.systemStockageAccessDenied.className == "SystemStockageAccessDenied"
        assert self.systemStockageAccessDenied.isConform == True

    def test_creation(self):
        defaultSystemStockageAccessDenied = SystemStockageAccessDenied()
        assert defaultSystemStockageAccessDenied.id == 0
        assert defaultSystemStockageAccessDenied.readOnly == True
        assert defaultSystemStockageAccessDenied.accessorName == ""
        assert defaultSystemStockageAccessDenied.accessType == "read"
        assert defaultSystemStockageAccessDenied.targetFolderPath == ""
        assert defaultSystemStockageAccessDenied.targetFolderName == ""
        assert defaultSystemStockageAccessDenied.targetFolderSize == -1
        assert defaultSystemStockageAccessDenied.targetFolderFileCount == -1
        assert defaultSystemStockageAccessDenied.targetStockageTotalMemory == -1
        assert defaultSystemStockageAccessDenied.targetStockageAvailableMemory == -1
        assert defaultSystemStockageAccessDenied.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageAccessDenied.targetComponentName == ""
        assert defaultSystemStockageAccessDenied.targetComponentType == ""
        assert defaultSystemStockageAccessDenied.targetSystemId == 0
        assert defaultSystemStockageAccessDenied.targetId == 0
        assert defaultSystemStockageAccessDenied.targetClassUuid == ""
        assert defaultSystemStockageAccessDenied.targetClassName == ""
        assert defaultSystemStockageAccessDenied.targetClassId == 0
        assert defaultSystemStockageAccessDenied.targetClassCode == 0
        assert defaultSystemStockageAccessDenied.eventType == "systemStockageAccessError"
        assert defaultSystemStockageAccessDenied.event == "system stockage access denied"
        assert defaultSystemStockageAccessDenied.eventCode == 403
        assert defaultSystemStockageAccessDenied.eventLevel == 3
        assert defaultSystemStockageAccessDenied.classType == "SystemStockageAccessDenied"
        assert defaultSystemStockageAccessDenied.className == "SystemStockageAccessDenied"
        assert defaultSystemStockageAccessDenied.isConform == True

        with self.assertRaises(SystemStockageAccessDenied):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(SystemStockageAccessError):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(FolderAccessDenied):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(FolderAccessError):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(FolderError):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(SystemComponentAccessDenied):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(SystemComponentAccessError):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(ClassAccessError):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(ClassError):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(Error):
            raise defaultSystemStockageAccessDenied
        with self.assertRaises(Event):
            raise defaultSystemStockageAccessDenied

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
                SystemStockageAccessDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageAccessDenied.to_dict()
        createdSystemStockageAccessDenied = SystemStockageAccessDenied.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageAccessDenied, SystemStockageAccessDenied)
        assert createdSystemStockageAccessDenied == self.systemStockageAccessDenied
        assert createdSystemStockageAccessDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageAccessDenied = SystemStockageAccessDenied.__init_from_json__(self.systemStockageAccessDenied.to_json())
        assert isinstance(createdSystemStockageAccessDenied, SystemStockageAccessDenied)
        assert createdSystemStockageAccessDenied == self.systemStockageAccessDenied

        with self.assertRaises(TypeError):
            SystemStockageAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageAccessDenied = SystemStockageAccessDenied.__init_from_bytes__(self.systemStockageAccessDenied.to_bytes())
        assert isinstance(createdSystemStockageAccessDenied, SystemStockageAccessDenied)
        assert createdSystemStockageAccessDenied == self.systemStockageAccessDenied

        with self.assertRaises(TypeError):
            SystemStockageAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageAccessDenied, attributeName, newValue)
            assert getattr(self.systemStockageAccessDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageAccessDenied, attributeName, badValue)
            assert getattr(self.systemStockageAccessDenied, attributeName) == newValue

            self.systemStockageAccessDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageAccessDenied, attributeName, newValue)
            self.systemStockageAccessDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageAccessDenied.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageAccessDenied, attributeName)
            setattr(self.systemStockageAccessDenied, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageAccessDenied, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageAccessDenied.check_attributes_conformity() == False
            assert self.systemStockageAccessDenied.isConform == False
            assert str(self.systemStockageAccessDenied) == NOT_CONFORM_TEXT

            setattr(self.systemStockageAccessDenied, f"_{attributeName}", value)
            assert getattr(self.systemStockageAccessDenied, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageAccessDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageAccessDenied.set_target_from_instance(source) == True
        assert self.systemStockageAccessDenied.targetId == 55
        assert self.systemStockageAccessDenied.targetClassUuid == source.uuid
        assert self.systemStockageAccessDenied.targetClassName == source.className
        assert self.systemStockageAccessDenied.targetClassId == 12
        assert self.systemStockageAccessDenied.targetClassCode == 0x120
        assert self.systemStockageAccessDenied.targetComponentName == source.componentName
        assert self.systemStockageAccessDenied.targetComponentType == source.componentType
        assert self.systemStockageAccessDenied.targetSystemId == source.systemId
        assert self.systemStockageAccessDenied.targetFolderPath == source.folderPath
        assert self.systemStockageAccessDenied.targetFolderName == source.folderName
        assert self.systemStockageAccessDenied.targetFolderSize == source.folderSize
        assert self.systemStockageAccessDenied.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessDenied.set_target_from_instance(badSource) == False
        assert self.systemStockageAccessDenied.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessDenied.set_target_from_instance(source) == False

        self.systemStockageAccessDenied.lock()
        assert self.systemStockageAccessDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageAccessDenied.set_target_from_component(source) == True
        assert self.systemStockageAccessDenied.targetId == 55
        assert self.systemStockageAccessDenied.targetClassUuid == source.uuid
        assert self.systemStockageAccessDenied.targetClassName == source.className
        assert self.systemStockageAccessDenied.targetClassId == 12
        assert self.systemStockageAccessDenied.targetClassCode == 0x120
        assert self.systemStockageAccessDenied.targetComponentName == source.componentName
        assert self.systemStockageAccessDenied.targetComponentType == source.componentType
        assert self.systemStockageAccessDenied.targetSystemId == source.systemId
        assert self.systemStockageAccessDenied.targetFolderPath == source.folderPath
        assert self.systemStockageAccessDenied.targetFolderName == source.folderName
        assert self.systemStockageAccessDenied.targetFolderSize == source.folderSize
        assert self.systemStockageAccessDenied.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessDenied.set_target_from_component(badSource) == False
        assert self.systemStockageAccessDenied.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessDenied.set_target_from_component(source) == False

        self.systemStockageAccessDenied.lock()
        assert self.systemStockageAccessDenied.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageAccessDenied.set_target_from_folder(source) == True
        assert self.systemStockageAccessDenied.targetId == 55
        assert self.systemStockageAccessDenied.targetClassUuid == source.uuid
        assert self.systemStockageAccessDenied.targetClassName == source.className
        assert self.systemStockageAccessDenied.targetClassId == 12
        assert self.systemStockageAccessDenied.targetClassCode == 0x120
        assert self.systemStockageAccessDenied.targetComponentName == source.componentName
        assert self.systemStockageAccessDenied.targetComponentType == source.componentType
        assert self.systemStockageAccessDenied.targetSystemId == source.systemId
        assert self.systemStockageAccessDenied.targetFolderPath == source.folderPath
        assert self.systemStockageAccessDenied.targetFolderName == source.folderName
        assert self.systemStockageAccessDenied.targetFolderSize == source.folderSize
        assert self.systemStockageAccessDenied.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessDenied.set_target_from_folder(badSource) == False
        assert self.systemStockageAccessDenied.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessDenied.set_target_from_folder(source) == False

        self.systemStockageAccessDenied.lock()
        assert self.systemStockageAccessDenied.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageAccessDenied.update({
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
        assert self.systemStockageAccessDenied.accessorName == "new user"
        assert self.systemStockageAccessDenied.accessType == "write"
        assert self.systemStockageAccessDenied.targetFolderPath == "data/new"
        assert self.systemStockageAccessDenied.targetFolderName == "new"
        assert self.systemStockageAccessDenied.targetFolderSize == 200
        assert self.systemStockageAccessDenied.targetFolderFileCount == 13
        assert self.systemStockageAccessDenied.targetStockageTotalMemory == 2000
        assert self.systemStockageAccessDenied.targetStockageAvailableMemory == 100
        assert self.systemStockageAccessDenied.targetStockageUsagePercentage == 95.5
        assert self.systemStockageAccessDenied.targetComponentName == "new component"
        assert self.systemStockageAccessDenied.targetComponentType == "soundCard"
        assert self.systemStockageAccessDenied.targetSystemId == 8
        assert self.systemStockageAccessDenied.targetId == 43
        assert self.systemStockageAccessDenied.targetClassUuid == "new-target-uuid"
        assert self.systemStockageAccessDenied.targetClassName == "NewTarget"
        assert self.systemStockageAccessDenied.targetClassId == 11
        assert self.systemStockageAccessDenied.targetClassCode == 257
        assert self.systemStockageAccessDenied.description == "updated"

        assert self.systemStockageAccessDenied.update({"unknownKey": 1}) == False
        assert self.systemStockageAccessDenied.update("not_a_dict") == False
        assert self.systemStockageAccessDenied.update({"readOnly": True}) == True
        assert self.systemStockageAccessDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageAccessDenied.to_dict()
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
        assert data["checksum"] == self.systemStockageAccessDenied.checksum
        assert "checksum" not in self.systemStockageAccessDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageAccessDenied(readOnly=False)
        assert target.from_dict(self.systemStockageAccessDenied.to_dict()) == True
        assert target == self.systemStockageAccessDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageAccessDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageAccessDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageAccessDenied)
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
        assert self.systemStockageAccessDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageAccessDenied.uuid == "restored-uuid"
        assert self.systemStockageAccessDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageAccessDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageAccessDenied.checksum
        assert self.systemStockageAccessDenied.restore_identity({}) == False
        assert self.systemStockageAccessDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageAccessDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageAccessDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageAccessDenied.clone()
            assert clone.uuid != self.systemStockageAccessDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageAccessDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageAccessDenied = self.build_systemStockageAccessDenied(readOnly=True)
        assert lockedSystemStockageAccessDenied.unlock() == True
        assert lockedSystemStockageAccessDenied.instanceVersion == 2
        assert lockedSystemStockageAccessDenied.unlock() == False
        assert lockedSystemStockageAccessDenied.instanceVersion == 2
