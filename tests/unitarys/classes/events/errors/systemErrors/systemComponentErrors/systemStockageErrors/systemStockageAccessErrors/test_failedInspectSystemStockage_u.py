"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedInspectSystemStockage import *

class Test_failedInspectSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedInspectSystemStockage

            attribute:
                failedInspectSystemStockage: class to test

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

    def build_failedInspectSystemStockage(self, readOnly: bool = False):
        return FailedInspectSystemStockage(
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
            eventType="failedInspectSystemStockage",
            event="failed inspect system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectSystemStockage",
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
            self.failedInspectSystemStockage = self.build_failedInspectSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInspectSystemStockage, FailedInspectSystemStockage)
        assert isinstance(self.failedInspectSystemStockage, SystemStockageAccessError)
        assert isinstance(self.failedInspectSystemStockage, SystemStockageError)
        assert isinstance(self.failedInspectSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedInspectSystemStockage, FailedInspectFolder)
        assert isinstance(self.failedInspectSystemStockage, FolderAccessError)
        assert isinstance(self.failedInspectSystemStockage, FolderError)
        assert isinstance(self.failedInspectSystemStockage, FolderEvent)
        assert isinstance(self.failedInspectSystemStockage, FailedInspectSystemComponent)
        assert isinstance(self.failedInspectSystemStockage, SystemComponentAccessError)
        assert isinstance(self.failedInspectSystemStockage, SystemComponentError)
        assert isinstance(self.failedInspectSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedInspectSystemStockage, ClassAccessError)
        assert isinstance(self.failedInspectSystemStockage, ClassAccessEvent)
        assert isinstance(self.failedInspectSystemStockage, ClassError)
        assert isinstance(self.failedInspectSystemStockage, ClassEvent)
        assert isinstance(self.failedInspectSystemStockage, Error)
        assert isinstance(self.failedInspectSystemStockage, Event)
        assert isinstance(self.failedInspectSystemStockage, MainClass)
        assert isinstance(self.failedInspectSystemStockage, Exception)

        assert self.failedInspectSystemStockage.id == 1
        assert self.failedInspectSystemStockage.accessorName == "test user"
        assert self.failedInspectSystemStockage.accessType == "read"
        assert self.failedInspectSystemStockage.targetFolderPath == "data/disk"
        assert self.failedInspectSystemStockage.targetFolderName == "disk"
        assert self.failedInspectSystemStockage.targetFolderSize == 100
        assert self.failedInspectSystemStockage.targetFolderFileCount == 12
        assert self.failedInspectSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedInspectSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedInspectSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedInspectSystemStockage.targetComponentName == "test component"
        assert self.failedInspectSystemStockage.targetComponentType == "graphicCard"
        assert self.failedInspectSystemStockage.targetSystemId == 7
        assert self.failedInspectSystemStockage.targetId == 42
        assert self.failedInspectSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInspectSystemStockage.targetClassName == "TestTarget"
        assert self.failedInspectSystemStockage.targetClassId == 10
        assert self.failedInspectSystemStockage.targetClassCode == 256
        assert self.failedInspectSystemStockage.eventType == "failedInspectSystemStockage"
        assert self.failedInspectSystemStockage.event == "failed inspect system stockage"
        assert self.failedInspectSystemStockage.classType == "FailedInspectSystemStockage"
        assert self.failedInspectSystemStockage.className == "FailedInspectSystemStockage"
        assert self.failedInspectSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedInspectSystemStockage = FailedInspectSystemStockage()
        assert defaultFailedInspectSystemStockage.id == 0
        assert defaultFailedInspectSystemStockage.readOnly == True
        assert defaultFailedInspectSystemStockage.accessorName == ""
        assert defaultFailedInspectSystemStockage.accessType == "inspect"
        assert defaultFailedInspectSystemStockage.targetFolderPath == ""
        assert defaultFailedInspectSystemStockage.targetFolderName == ""
        assert defaultFailedInspectSystemStockage.targetFolderSize == -1
        assert defaultFailedInspectSystemStockage.targetFolderFileCount == -1
        assert defaultFailedInspectSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedInspectSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedInspectSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedInspectSystemStockage.targetComponentName == ""
        assert defaultFailedInspectSystemStockage.targetComponentType == ""
        assert defaultFailedInspectSystemStockage.targetSystemId == 0
        assert defaultFailedInspectSystemStockage.targetId == 0
        assert defaultFailedInspectSystemStockage.targetClassUuid == ""
        assert defaultFailedInspectSystemStockage.targetClassName == ""
        assert defaultFailedInspectSystemStockage.targetClassId == 0
        assert defaultFailedInspectSystemStockage.targetClassCode == 0
        assert defaultFailedInspectSystemStockage.eventType == "systemStockageAccessError"
        assert defaultFailedInspectSystemStockage.event == "failed inspect system stockage"
        assert defaultFailedInspectSystemStockage.eventCode == 500
        assert defaultFailedInspectSystemStockage.eventLevel == 2
        assert defaultFailedInspectSystemStockage.classType == "FailedInspectSystemStockage"
        assert defaultFailedInspectSystemStockage.className == "FailedInspectSystemStockage"
        assert defaultFailedInspectSystemStockage.isConform == True

        with self.assertRaises(FailedInspectSystemStockage):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(SystemStockageAccessError):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(FailedInspectFolder):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(FolderAccessError):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(FailedInspectSystemComponent):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(ClassAccessError):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedInspectSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedInspectSystemStockage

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
                FailedInspectSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInspectSystemStockage.to_dict()
        createdFailedInspectSystemStockage = FailedInspectSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedInspectSystemStockage, FailedInspectSystemStockage)
        assert createdFailedInspectSystemStockage == self.failedInspectSystemStockage
        assert createdFailedInspectSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInspectSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInspectSystemStockage = FailedInspectSystemStockage.__init_from_json__(self.failedInspectSystemStockage.to_json())
        assert isinstance(createdFailedInspectSystemStockage, FailedInspectSystemStockage)
        assert createdFailedInspectSystemStockage == self.failedInspectSystemStockage

        with self.assertRaises(TypeError):
            FailedInspectSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInspectSystemStockage = FailedInspectSystemStockage.__init_from_bytes__(self.failedInspectSystemStockage.to_bytes())
        assert isinstance(createdFailedInspectSystemStockage, FailedInspectSystemStockage)
        assert createdFailedInspectSystemStockage == self.failedInspectSystemStockage

        with self.assertRaises(TypeError):
            FailedInspectSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInspectSystemStockage, attributeName, newValue)
            assert getattr(self.failedInspectSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInspectSystemStockage, attributeName, badValue)
            assert getattr(self.failedInspectSystemStockage, attributeName) == newValue

            self.failedInspectSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInspectSystemStockage, attributeName, newValue)
            self.failedInspectSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInspectSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedInspectSystemStockage, attributeName)
            setattr(self.failedInspectSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedInspectSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedInspectSystemStockage.check_attributes_conformity() == False
            assert self.failedInspectSystemStockage.isConform == False
            assert str(self.failedInspectSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedInspectSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedInspectSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedInspectSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInspectSystemStockage.set_target_from_instance(source) == True
        assert self.failedInspectSystemStockage.targetId == 55
        assert self.failedInspectSystemStockage.targetClassUuid == source.uuid
        assert self.failedInspectSystemStockage.targetClassName == source.className
        assert self.failedInspectSystemStockage.targetClassId == 12
        assert self.failedInspectSystemStockage.targetClassCode == 0x120
        assert self.failedInspectSystemStockage.targetComponentName == source.componentName
        assert self.failedInspectSystemStockage.targetComponentType == source.componentType
        assert self.failedInspectSystemStockage.targetSystemId == source.systemId
        assert self.failedInspectSystemStockage.targetFolderPath == source.folderPath
        assert self.failedInspectSystemStockage.targetFolderName == source.folderName
        assert self.failedInspectSystemStockage.targetFolderSize == source.folderSize
        assert self.failedInspectSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedInspectSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInspectSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInspectSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedInspectSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedInspectSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedInspectSystemStockage.set_target_from_instance(source) == False

        self.failedInspectSystemStockage.lock()
        assert self.failedInspectSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInspectSystemStockage.set_target_from_component(source) == True
        assert self.failedInspectSystemStockage.targetId == 55
        assert self.failedInspectSystemStockage.targetClassUuid == source.uuid
        assert self.failedInspectSystemStockage.targetClassName == source.className
        assert self.failedInspectSystemStockage.targetClassId == 12
        assert self.failedInspectSystemStockage.targetClassCode == 0x120
        assert self.failedInspectSystemStockage.targetComponentName == source.componentName
        assert self.failedInspectSystemStockage.targetComponentType == source.componentType
        assert self.failedInspectSystemStockage.targetSystemId == source.systemId
        assert self.failedInspectSystemStockage.targetFolderPath == source.folderPath
        assert self.failedInspectSystemStockage.targetFolderName == source.folderName
        assert self.failedInspectSystemStockage.targetFolderSize == source.folderSize
        assert self.failedInspectSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedInspectSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInspectSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInspectSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedInspectSystemStockage.set_target_from_component(badSource) == False
        assert self.failedInspectSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedInspectSystemStockage.set_target_from_component(source) == False

        self.failedInspectSystemStockage.lock()
        assert self.failedInspectSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedInspectSystemStockage.set_target_from_folder(source) == True
        assert self.failedInspectSystemStockage.targetId == 55
        assert self.failedInspectSystemStockage.targetClassUuid == source.uuid
        assert self.failedInspectSystemStockage.targetClassName == source.className
        assert self.failedInspectSystemStockage.targetClassId == 12
        assert self.failedInspectSystemStockage.targetClassCode == 0x120
        assert self.failedInspectSystemStockage.targetComponentName == source.componentName
        assert self.failedInspectSystemStockage.targetComponentType == source.componentType
        assert self.failedInspectSystemStockage.targetSystemId == source.systemId
        assert self.failedInspectSystemStockage.targetFolderPath == source.folderPath
        assert self.failedInspectSystemStockage.targetFolderName == source.folderName
        assert self.failedInspectSystemStockage.targetFolderSize == source.folderSize
        assert self.failedInspectSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedInspectSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInspectSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInspectSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedInspectSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedInspectSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedInspectSystemStockage.set_target_from_folder(source) == False

        self.failedInspectSystemStockage.lock()
        assert self.failedInspectSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInspectSystemStockage.update({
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
        assert self.failedInspectSystemStockage.accessorName == "new user"
        assert self.failedInspectSystemStockage.accessType == "write"
        assert self.failedInspectSystemStockage.targetFolderPath == "data/new"
        assert self.failedInspectSystemStockage.targetFolderName == "new"
        assert self.failedInspectSystemStockage.targetFolderSize == 200
        assert self.failedInspectSystemStockage.targetFolderFileCount == 13
        assert self.failedInspectSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedInspectSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedInspectSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedInspectSystemStockage.targetComponentName == "new component"
        assert self.failedInspectSystemStockage.targetComponentType == "soundCard"
        assert self.failedInspectSystemStockage.targetSystemId == 8
        assert self.failedInspectSystemStockage.targetId == 43
        assert self.failedInspectSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedInspectSystemStockage.targetClassName == "NewTarget"
        assert self.failedInspectSystemStockage.targetClassId == 11
        assert self.failedInspectSystemStockage.targetClassCode == 257
        assert self.failedInspectSystemStockage.description == "updated"

        assert self.failedInspectSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedInspectSystemStockage.update("not_a_dict") == False
        assert self.failedInspectSystemStockage.update({"readOnly": True}) == True
        assert self.failedInspectSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInspectSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedInspectSystemStockage.checksum
        assert "checksum" not in self.failedInspectSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInspectSystemStockage(readOnly=False)
        assert target.from_dict(self.failedInspectSystemStockage.to_dict()) == True
        assert target == self.failedInspectSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInspectSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInspectSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInspectSystemStockage)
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
        assert self.failedInspectSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInspectSystemStockage.uuid == "restored-uuid"
        assert self.failedInspectSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInspectSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInspectSystemStockage.checksum
        assert self.failedInspectSystemStockage.restore_identity({}) == False
        assert self.failedInspectSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInspectSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInspectSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInspectSystemStockage.clone()
            assert clone.uuid != self.failedInspectSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInspectSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInspectSystemStockage = self.build_failedInspectSystemStockage(readOnly=True)
        assert lockedFailedInspectSystemStockage.unlock() == True
        assert lockedFailedInspectSystemStockage.instanceVersion == 2
        assert lockedFailedInspectSystemStockage.unlock() == False
        assert lockedFailedInspectSystemStockage.instanceVersion == 2
