"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedGetSystemStockageInformations import *

class Test_failedGetSystemStockageInformations_u(unittest.TestCase):
    """
        testing class of the FailedGetSystemStockageInformations

            attribute:
                failedGetSystemStockageInformations: class to test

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

    def build_failedGetSystemStockageInformations(self, readOnly: bool = False):
        return FailedGetSystemStockageInformations(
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
            eventType="failedGetSystemStockageInformations",
            event="failed get system stockage informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetSystemStockageInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetSystemStockageInformations",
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
            self.failedGetSystemStockageInformations = self.build_failedGetSystemStockageInformations()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedGetSystemStockageInformations, FailedGetSystemStockageInformations)
        assert isinstance(self.failedGetSystemStockageInformations, SystemStockageAccessError)
        assert isinstance(self.failedGetSystemStockageInformations, SystemStockageError)
        assert isinstance(self.failedGetSystemStockageInformations, SystemStockageEvent)
        assert isinstance(self.failedGetSystemStockageInformations, FolderAccessError)
        assert isinstance(self.failedGetSystemStockageInformations, FolderError)
        assert isinstance(self.failedGetSystemStockageInformations, FolderEvent)
        assert isinstance(self.failedGetSystemStockageInformations, FailedGetSystemComponentInformations)
        assert isinstance(self.failedGetSystemStockageInformations, SystemComponentAccessError)
        assert isinstance(self.failedGetSystemStockageInformations, SystemComponentError)
        assert isinstance(self.failedGetSystemStockageInformations, SystemComponentEvent)
        assert isinstance(self.failedGetSystemStockageInformations, ClassAccessError)
        assert isinstance(self.failedGetSystemStockageInformations, ClassAccessEvent)
        assert isinstance(self.failedGetSystemStockageInformations, ClassError)
        assert isinstance(self.failedGetSystemStockageInformations, ClassEvent)
        assert isinstance(self.failedGetSystemStockageInformations, Error)
        assert isinstance(self.failedGetSystemStockageInformations, Event)
        assert isinstance(self.failedGetSystemStockageInformations, MainClass)
        assert isinstance(self.failedGetSystemStockageInformations, Exception)

        assert self.failedGetSystemStockageInformations.id == 1
        assert self.failedGetSystemStockageInformations.accessorName == "test user"
        assert self.failedGetSystemStockageInformations.accessType == "read"
        assert self.failedGetSystemStockageInformations.targetFolderPath == "data/disk"
        assert self.failedGetSystemStockageInformations.targetFolderName == "disk"
        assert self.failedGetSystemStockageInformations.targetFolderSize == 100
        assert self.failedGetSystemStockageInformations.targetFolderFileCount == 12
        assert self.failedGetSystemStockageInformations.targetStockageTotalMemory == 1000
        assert self.failedGetSystemStockageInformations.targetStockageAvailableMemory == 750
        assert self.failedGetSystemStockageInformations.targetStockageUsagePercentage == 25.0
        assert self.failedGetSystemStockageInformations.targetComponentName == "test component"
        assert self.failedGetSystemStockageInformations.targetComponentType == "graphicCard"
        assert self.failedGetSystemStockageInformations.targetSystemId == 7
        assert self.failedGetSystemStockageInformations.targetId == 42
        assert self.failedGetSystemStockageInformations.targetClassUuid == "test-target-uuid-1234"
        assert self.failedGetSystemStockageInformations.targetClassName == "TestTarget"
        assert self.failedGetSystemStockageInformations.targetClassId == 10
        assert self.failedGetSystemStockageInformations.targetClassCode == 256
        assert self.failedGetSystemStockageInformations.eventType == "failedGetSystemStockageInformations"
        assert self.failedGetSystemStockageInformations.event == "failed get system stockage informations"
        assert self.failedGetSystemStockageInformations.classType == "FailedGetSystemStockageInformations"
        assert self.failedGetSystemStockageInformations.className == "FailedGetSystemStockageInformations"
        assert self.failedGetSystemStockageInformations.isConform == True

    def test_creation(self):
        defaultFailedGetSystemStockageInformations = FailedGetSystemStockageInformations()
        assert defaultFailedGetSystemStockageInformations.id == 0
        assert defaultFailedGetSystemStockageInformations.readOnly == True
        assert defaultFailedGetSystemStockageInformations.accessorName == ""
        assert defaultFailedGetSystemStockageInformations.accessType == "inspect"
        assert defaultFailedGetSystemStockageInformations.targetFolderPath == ""
        assert defaultFailedGetSystemStockageInformations.targetFolderName == ""
        assert defaultFailedGetSystemStockageInformations.targetFolderSize == -1
        assert defaultFailedGetSystemStockageInformations.targetFolderFileCount == -1
        assert defaultFailedGetSystemStockageInformations.targetStockageTotalMemory == -1
        assert defaultFailedGetSystemStockageInformations.targetStockageAvailableMemory == -1
        assert defaultFailedGetSystemStockageInformations.targetStockageUsagePercentage == -1.0
        assert defaultFailedGetSystemStockageInformations.targetComponentName == ""
        assert defaultFailedGetSystemStockageInformations.targetComponentType == ""
        assert defaultFailedGetSystemStockageInformations.targetSystemId == 0
        assert defaultFailedGetSystemStockageInformations.targetId == 0
        assert defaultFailedGetSystemStockageInformations.targetClassUuid == ""
        assert defaultFailedGetSystemStockageInformations.targetClassName == ""
        assert defaultFailedGetSystemStockageInformations.targetClassId == 0
        assert defaultFailedGetSystemStockageInformations.targetClassCode == 0
        assert defaultFailedGetSystemStockageInformations.eventType == "systemStockageAccessError"
        assert defaultFailedGetSystemStockageInformations.event == "failed get system stockage informations"
        assert defaultFailedGetSystemStockageInformations.eventCode == 500
        assert defaultFailedGetSystemStockageInformations.eventLevel == 2
        assert defaultFailedGetSystemStockageInformations.classType == "FailedGetSystemStockageInformations"
        assert defaultFailedGetSystemStockageInformations.className == "FailedGetSystemStockageInformations"
        assert defaultFailedGetSystemStockageInformations.isConform == True

        with self.assertRaises(FailedGetSystemStockageInformations):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(SystemStockageAccessError):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(SystemStockageError):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(FolderAccessError):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(FolderError):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(FolderEvent):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(FailedGetSystemComponentInformations):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(SystemComponentError):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(ClassAccessError):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(ClassError):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(ClassEvent):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(Error):
            raise defaultFailedGetSystemStockageInformations
        with self.assertRaises(Event):
            raise defaultFailedGetSystemStockageInformations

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
                FailedGetSystemStockageInformations(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedGetSystemStockageInformations.to_dict()
        createdFailedGetSystemStockageInformations = FailedGetSystemStockageInformations.__init_from_dict__(validDict)
        assert isinstance(createdFailedGetSystemStockageInformations, FailedGetSystemStockageInformations)
        assert createdFailedGetSystemStockageInformations == self.failedGetSystemStockageInformations
        assert createdFailedGetSystemStockageInformations.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedGetSystemStockageInformations.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemStockageInformations.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedGetSystemStockageInformations = FailedGetSystemStockageInformations.__init_from_json__(self.failedGetSystemStockageInformations.to_json())
        assert isinstance(createdFailedGetSystemStockageInformations, FailedGetSystemStockageInformations)
        assert createdFailedGetSystemStockageInformations == self.failedGetSystemStockageInformations

        with self.assertRaises(TypeError):
            FailedGetSystemStockageInformations.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemStockageInformations.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedGetSystemStockageInformations = FailedGetSystemStockageInformations.__init_from_bytes__(self.failedGetSystemStockageInformations.to_bytes())
        assert isinstance(createdFailedGetSystemStockageInformations, FailedGetSystemStockageInformations)
        assert createdFailedGetSystemStockageInformations == self.failedGetSystemStockageInformations

        with self.assertRaises(TypeError):
            FailedGetSystemStockageInformations.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemStockageInformations.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedGetSystemStockageInformations, attributeName, newValue)
            assert getattr(self.failedGetSystemStockageInformations, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetSystemStockageInformations, attributeName, badValue)
            assert getattr(self.failedGetSystemStockageInformations, attributeName) == newValue

            self.failedGetSystemStockageInformations.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedGetSystemStockageInformations, attributeName, newValue)
            self.failedGetSystemStockageInformations.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedGetSystemStockageInformations.check_attributes_conformity() == True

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
            value = getattr(self.failedGetSystemStockageInformations, attributeName)
            setattr(self.failedGetSystemStockageInformations, f"_{attributeName}", badValue)
            assert getattr(self.failedGetSystemStockageInformations, f"check_{attributeName}_conformity")() == False
            assert self.failedGetSystemStockageInformations.check_attributes_conformity() == False
            assert self.failedGetSystemStockageInformations.isConform == False
            assert str(self.failedGetSystemStockageInformations) == NOT_CONFORM_TEXT

            setattr(self.failedGetSystemStockageInformations, f"_{attributeName}", value)
            assert getattr(self.failedGetSystemStockageInformations, f"check_{attributeName}_conformity")() == True
            assert self.failedGetSystemStockageInformations.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedGetSystemStockageInformations.set_target_from_instance(source) == True
        assert self.failedGetSystemStockageInformations.targetId == 55
        assert self.failedGetSystemStockageInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemStockageInformations.targetClassName == source.className
        assert self.failedGetSystemStockageInformations.targetClassId == 12
        assert self.failedGetSystemStockageInformations.targetClassCode == 0x120
        assert self.failedGetSystemStockageInformations.targetComponentName == source.componentName
        assert self.failedGetSystemStockageInformations.targetComponentType == source.componentType
        assert self.failedGetSystemStockageInformations.targetSystemId == source.systemId
        assert self.failedGetSystemStockageInformations.targetFolderPath == source.folderPath
        assert self.failedGetSystemStockageInformations.targetFolderName == source.folderName
        assert self.failedGetSystemStockageInformations.targetFolderSize == source.folderSize
        assert self.failedGetSystemStockageInformations.targetFolderFileCount == source.folderFileCount
        assert self.failedGetSystemStockageInformations.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedGetSystemStockageInformations.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedGetSystemStockageInformations.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedGetSystemStockageInformations.set_target_from_instance(badSource) == False
        assert self.failedGetSystemStockageInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetSystemStockageInformations.set_target_from_instance(source) == False

        self.failedGetSystemStockageInformations.lock()
        assert self.failedGetSystemStockageInformations.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedGetSystemStockageInformations.set_target_from_component(source) == True
        assert self.failedGetSystemStockageInformations.targetId == 55
        assert self.failedGetSystemStockageInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemStockageInformations.targetClassName == source.className
        assert self.failedGetSystemStockageInformations.targetClassId == 12
        assert self.failedGetSystemStockageInformations.targetClassCode == 0x120
        assert self.failedGetSystemStockageInformations.targetComponentName == source.componentName
        assert self.failedGetSystemStockageInformations.targetComponentType == source.componentType
        assert self.failedGetSystemStockageInformations.targetSystemId == source.systemId
        assert self.failedGetSystemStockageInformations.targetFolderPath == source.folderPath
        assert self.failedGetSystemStockageInformations.targetFolderName == source.folderName
        assert self.failedGetSystemStockageInformations.targetFolderSize == source.folderSize
        assert self.failedGetSystemStockageInformations.targetFolderFileCount == source.folderFileCount
        assert self.failedGetSystemStockageInformations.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedGetSystemStockageInformations.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedGetSystemStockageInformations.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedGetSystemStockageInformations.set_target_from_component(badSource) == False
        assert self.failedGetSystemStockageInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetSystemStockageInformations.set_target_from_component(source) == False

        self.failedGetSystemStockageInformations.lock()
        assert self.failedGetSystemStockageInformations.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedGetSystemStockageInformations.set_target_from_folder(source) == True
        assert self.failedGetSystemStockageInformations.targetId == 55
        assert self.failedGetSystemStockageInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemStockageInformations.targetClassName == source.className
        assert self.failedGetSystemStockageInformations.targetClassId == 12
        assert self.failedGetSystemStockageInformations.targetClassCode == 0x120
        assert self.failedGetSystemStockageInformations.targetComponentName == source.componentName
        assert self.failedGetSystemStockageInformations.targetComponentType == source.componentType
        assert self.failedGetSystemStockageInformations.targetSystemId == source.systemId
        assert self.failedGetSystemStockageInformations.targetFolderPath == source.folderPath
        assert self.failedGetSystemStockageInformations.targetFolderName == source.folderName
        assert self.failedGetSystemStockageInformations.targetFolderSize == source.folderSize
        assert self.failedGetSystemStockageInformations.targetFolderFileCount == source.folderFileCount
        assert self.failedGetSystemStockageInformations.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedGetSystemStockageInformations.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedGetSystemStockageInformations.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedGetSystemStockageInformations.set_target_from_folder(badSource) == False
        assert self.failedGetSystemStockageInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetSystemStockageInformations.set_target_from_folder(source) == False

        self.failedGetSystemStockageInformations.lock()
        assert self.failedGetSystemStockageInformations.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedGetSystemStockageInformations.update({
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
        assert self.failedGetSystemStockageInformations.accessorName == "new user"
        assert self.failedGetSystemStockageInformations.accessType == "write"
        assert self.failedGetSystemStockageInformations.targetFolderPath == "data/new"
        assert self.failedGetSystemStockageInformations.targetFolderName == "new"
        assert self.failedGetSystemStockageInformations.targetFolderSize == 200
        assert self.failedGetSystemStockageInformations.targetFolderFileCount == 13
        assert self.failedGetSystemStockageInformations.targetStockageTotalMemory == 2000
        assert self.failedGetSystemStockageInformations.targetStockageAvailableMemory == 100
        assert self.failedGetSystemStockageInformations.targetStockageUsagePercentage == 95.5
        assert self.failedGetSystemStockageInformations.targetComponentName == "new component"
        assert self.failedGetSystemStockageInformations.targetComponentType == "soundCard"
        assert self.failedGetSystemStockageInformations.targetSystemId == 8
        assert self.failedGetSystemStockageInformations.targetId == 43
        assert self.failedGetSystemStockageInformations.targetClassUuid == "new-target-uuid"
        assert self.failedGetSystemStockageInformations.targetClassName == "NewTarget"
        assert self.failedGetSystemStockageInformations.targetClassId == 11
        assert self.failedGetSystemStockageInformations.targetClassCode == 257
        assert self.failedGetSystemStockageInformations.description == "updated"

        assert self.failedGetSystemStockageInformations.update({"unknownKey": 1}) == False
        assert self.failedGetSystemStockageInformations.update("not_a_dict") == False
        assert self.failedGetSystemStockageInformations.update({"readOnly": True}) == True
        assert self.failedGetSystemStockageInformations.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedGetSystemStockageInformations.to_dict()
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
        assert data["checksum"] == self.failedGetSystemStockageInformations.checksum
        assert "checksum" not in self.failedGetSystemStockageInformations.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedGetSystemStockageInformations(readOnly=False)
        assert target.from_dict(self.failedGetSystemStockageInformations.to_dict()) == True
        assert target == self.failedGetSystemStockageInformations

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedGetSystemStockageInformations.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedGetSystemStockageInformations.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedGetSystemStockageInformations)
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
        assert self.failedGetSystemStockageInformations.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedGetSystemStockageInformations.uuid == "restored-uuid"
        assert self.failedGetSystemStockageInformations.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedGetSystemStockageInformations.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedGetSystemStockageInformations.checksum
        assert self.failedGetSystemStockageInformations.restore_identity({}) == False
        assert self.failedGetSystemStockageInformations.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedGetSystemStockageInformations.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedGetSystemStockageInformations.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedGetSystemStockageInformations.clone()
            assert clone.uuid != self.failedGetSystemStockageInformations.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedGetSystemStockageInformations.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedGetSystemStockageInformations = self.build_failedGetSystemStockageInformations(readOnly=True)
        assert lockedFailedGetSystemStockageInformations.unlock() == True
        assert lockedFailedGetSystemStockageInformations.instanceVersion == 2
        assert lockedFailedGetSystemStockageInformations.unlock() == False
        assert lockedFailedGetSystemStockageInformations.instanceVersion == 2
