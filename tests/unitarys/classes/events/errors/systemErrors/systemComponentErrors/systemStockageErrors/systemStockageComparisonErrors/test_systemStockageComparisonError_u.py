"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.systemStockageComparisonError import *

class Test_systemStockageComparisonError_u(unittest.TestCase):
    """
        testing class of the SystemStockageComparisonError

            attribute:
                systemStockageComparisonError: class to test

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

    def build_systemStockageComparisonError(self, readOnly: bool = False):
        return SystemStockageComparisonError(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="systemStockageComparisonError",
            event="system stockage comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageComparisonError",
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
            self.systemStockageComparisonError = self.build_systemStockageComparisonError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageComparisonError, SystemStockageComparisonError)
        assert isinstance(self.systemStockageComparisonError, SystemStockageError)
        assert isinstance(self.systemStockageComparisonError, SystemStockageEvent)
        assert isinstance(self.systemStockageComparisonError, FolderComparisonError)
        assert isinstance(self.systemStockageComparisonError, FolderError)
        assert isinstance(self.systemStockageComparisonError, FolderEvent)
        assert isinstance(self.systemStockageComparisonError, SystemComponentComparisonError)
        assert isinstance(self.systemStockageComparisonError, SystemComponentError)
        assert isinstance(self.systemStockageComparisonError, SystemComponentEvent)
        assert isinstance(self.systemStockageComparisonError, ClassComparisonError)
        assert isinstance(self.systemStockageComparisonError, ClassComparisonEvent)
        assert isinstance(self.systemStockageComparisonError, ClassError)
        assert isinstance(self.systemStockageComparisonError, ClassEvent)
        assert isinstance(self.systemStockageComparisonError, Error)
        assert isinstance(self.systemStockageComparisonError, Event)
        assert isinstance(self.systemStockageComparisonError, MainClass)
        assert isinstance(self.systemStockageComparisonError, Exception)

        assert self.systemStockageComparisonError.id == 1
        assert self.systemStockageComparisonError.comparedId == 50
        assert self.systemStockageComparisonError.comparedClassUuid == "test-compared-uuid"
        assert self.systemStockageComparisonError.comparedClassName == "TestCompared"
        assert self.systemStockageComparisonError.comparedClassId == 14
        assert self.systemStockageComparisonError.comparedClassCode == 320
        assert self.systemStockageComparisonError.targetFolderPath == "data/disk"
        assert self.systemStockageComparisonError.targetFolderName == "disk"
        assert self.systemStockageComparisonError.targetFolderSize == 100
        assert self.systemStockageComparisonError.targetFolderFileCount == 12
        assert self.systemStockageComparisonError.targetStockageTotalMemory == 1000
        assert self.systemStockageComparisonError.targetStockageAvailableMemory == 750
        assert self.systemStockageComparisonError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageComparisonError.targetComponentName == "test component"
        assert self.systemStockageComparisonError.targetComponentType == "graphicCard"
        assert self.systemStockageComparisonError.targetSystemId == 7
        assert self.systemStockageComparisonError.targetId == 42
        assert self.systemStockageComparisonError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageComparisonError.targetClassName == "TestTarget"
        assert self.systemStockageComparisonError.targetClassId == 10
        assert self.systemStockageComparisonError.targetClassCode == 256
        assert self.systemStockageComparisonError.eventType == "systemStockageComparisonError"
        assert self.systemStockageComparisonError.event == "system stockage comparison error"
        assert self.systemStockageComparisonError.classType == "SystemStockageComparisonError"
        assert self.systemStockageComparisonError.className == "SystemStockageComparisonError"
        assert self.systemStockageComparisonError.isConform == True

    def test_creation(self):
        defaultSystemStockageComparisonError = SystemStockageComparisonError()
        assert defaultSystemStockageComparisonError.id == 0
        assert defaultSystemStockageComparisonError.readOnly == True
        assert defaultSystemStockageComparisonError.comparedId == 0
        assert defaultSystemStockageComparisonError.comparedClassUuid == ""
        assert defaultSystemStockageComparisonError.comparedClassName == ""
        assert defaultSystemStockageComparisonError.comparedClassId == 0
        assert defaultSystemStockageComparisonError.comparedClassCode == 0
        assert defaultSystemStockageComparisonError.targetFolderPath == ""
        assert defaultSystemStockageComparisonError.targetFolderName == ""
        assert defaultSystemStockageComparisonError.targetFolderSize == -1
        assert defaultSystemStockageComparisonError.targetFolderFileCount == -1
        assert defaultSystemStockageComparisonError.targetStockageTotalMemory == -1
        assert defaultSystemStockageComparisonError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageComparisonError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageComparisonError.targetComponentName == ""
        assert defaultSystemStockageComparisonError.targetComponentType == ""
        assert defaultSystemStockageComparisonError.targetSystemId == 0
        assert defaultSystemStockageComparisonError.targetId == 0
        assert defaultSystemStockageComparisonError.targetClassUuid == ""
        assert defaultSystemStockageComparisonError.targetClassName == ""
        assert defaultSystemStockageComparisonError.targetClassId == 0
        assert defaultSystemStockageComparisonError.targetClassCode == 0
        assert defaultSystemStockageComparisonError.eventType == "systemStockageComparisonError"
        assert defaultSystemStockageComparisonError.event == "system stockage comparison error"
        assert defaultSystemStockageComparisonError.eventCode == 500
        assert defaultSystemStockageComparisonError.eventLevel == 2
        assert defaultSystemStockageComparisonError.classType == "SystemStockageComparisonError"
        assert defaultSystemStockageComparisonError.className == "SystemStockageComparisonError"
        assert defaultSystemStockageComparisonError.isConform == True

        with self.assertRaises(SystemStockageComparisonError):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(FolderComparisonError):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(ClassComparisonError):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(Error):
            raise defaultSystemStockageComparisonError
        with self.assertRaises(Event):
            raise defaultSystemStockageComparisonError

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                SystemStockageComparisonError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageComparisonError.to_dict()
        createdSystemStockageComparisonError = SystemStockageComparisonError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageComparisonError, SystemStockageComparisonError)
        assert createdSystemStockageComparisonError == self.systemStockageComparisonError
        assert createdSystemStockageComparisonError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageComparisonError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageComparisonError = SystemStockageComparisonError.__init_from_json__(self.systemStockageComparisonError.to_json())
        assert isinstance(createdSystemStockageComparisonError, SystemStockageComparisonError)
        assert createdSystemStockageComparisonError == self.systemStockageComparisonError

        with self.assertRaises(TypeError):
            SystemStockageComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageComparisonError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageComparisonError = SystemStockageComparisonError.__init_from_bytes__(self.systemStockageComparisonError.to_bytes())
        assert isinstance(createdSystemStockageComparisonError, SystemStockageComparisonError)
        assert createdSystemStockageComparisonError == self.systemStockageComparisonError

        with self.assertRaises(TypeError):
            SystemStockageComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageComparisonError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.systemStockageComparisonError, attributeName, newValue)
            assert getattr(self.systemStockageComparisonError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageComparisonError, attributeName, badValue)
            assert getattr(self.systemStockageComparisonError, attributeName) == newValue

            self.systemStockageComparisonError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageComparisonError, attributeName, newValue)
            self.systemStockageComparisonError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageComparisonError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.systemStockageComparisonError, attributeName)
            setattr(self.systemStockageComparisonError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageComparisonError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageComparisonError.check_attributes_conformity() == False
            assert self.systemStockageComparisonError.isConform == False
            assert str(self.systemStockageComparisonError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageComparisonError, f"_{attributeName}", value)
            assert getattr(self.systemStockageComparisonError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageComparisonError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageComparisonError.set_target_from_instance(source) == True
        assert self.systemStockageComparisonError.targetId == 55
        assert self.systemStockageComparisonError.targetClassUuid == source.uuid
        assert self.systemStockageComparisonError.targetClassName == source.className
        assert self.systemStockageComparisonError.targetClassId == 12
        assert self.systemStockageComparisonError.targetClassCode == 0x120
        assert self.systemStockageComparisonError.targetComponentName == source.componentName
        assert self.systemStockageComparisonError.targetComponentType == source.componentType
        assert self.systemStockageComparisonError.targetSystemId == source.systemId
        assert self.systemStockageComparisonError.targetFolderPath == source.folderPath
        assert self.systemStockageComparisonError.targetFolderName == source.folderName
        assert self.systemStockageComparisonError.targetFolderSize == source.folderSize
        assert self.systemStockageComparisonError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageComparisonError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageComparisonError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageComparisonError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageComparisonError.set_target_from_instance(badSource) == False
        assert self.systemStockageComparisonError.targetId == 55

        source._componentName = 123
        assert self.systemStockageComparisonError.set_target_from_instance(source) == False

        self.systemStockageComparisonError.lock()
        assert self.systemStockageComparisonError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageComparisonError.set_target_from_component(source) == True
        assert self.systemStockageComparisonError.targetId == 55
        assert self.systemStockageComparisonError.targetClassUuid == source.uuid
        assert self.systemStockageComparisonError.targetClassName == source.className
        assert self.systemStockageComparisonError.targetClassId == 12
        assert self.systemStockageComparisonError.targetClassCode == 0x120
        assert self.systemStockageComparisonError.targetComponentName == source.componentName
        assert self.systemStockageComparisonError.targetComponentType == source.componentType
        assert self.systemStockageComparisonError.targetSystemId == source.systemId
        assert self.systemStockageComparisonError.targetFolderPath == source.folderPath
        assert self.systemStockageComparisonError.targetFolderName == source.folderName
        assert self.systemStockageComparisonError.targetFolderSize == source.folderSize
        assert self.systemStockageComparisonError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageComparisonError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageComparisonError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageComparisonError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageComparisonError.set_target_from_component(badSource) == False
        assert self.systemStockageComparisonError.targetId == 55

        source._componentName = 123
        assert self.systemStockageComparisonError.set_target_from_component(source) == False

        self.systemStockageComparisonError.lock()
        assert self.systemStockageComparisonError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageComparisonError.set_target_from_folder(source) == True
        assert self.systemStockageComparisonError.targetId == 55
        assert self.systemStockageComparisonError.targetClassUuid == source.uuid
        assert self.systemStockageComparisonError.targetClassName == source.className
        assert self.systemStockageComparisonError.targetClassId == 12
        assert self.systemStockageComparisonError.targetClassCode == 0x120
        assert self.systemStockageComparisonError.targetComponentName == source.componentName
        assert self.systemStockageComparisonError.targetComponentType == source.componentType
        assert self.systemStockageComparisonError.targetSystemId == source.systemId
        assert self.systemStockageComparisonError.targetFolderPath == source.folderPath
        assert self.systemStockageComparisonError.targetFolderName == source.folderName
        assert self.systemStockageComparisonError.targetFolderSize == source.folderSize
        assert self.systemStockageComparisonError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageComparisonError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageComparisonError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageComparisonError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageComparisonError.set_target_from_folder(badSource) == False
        assert self.systemStockageComparisonError.targetId == 55

        source._componentName = 123
        assert self.systemStockageComparisonError.set_target_from_folder(source) == False

        self.systemStockageComparisonError.lock()
        assert self.systemStockageComparisonError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageComparisonError.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.systemStockageComparisonError.comparedId == 51
        assert self.systemStockageComparisonError.comparedClassUuid == "new-compared-uuid"
        assert self.systemStockageComparisonError.comparedClassName == "NewCompared"
        assert self.systemStockageComparisonError.comparedClassId == 15
        assert self.systemStockageComparisonError.comparedClassCode == 321
        assert self.systemStockageComparisonError.targetFolderPath == "data/new"
        assert self.systemStockageComparisonError.targetFolderName == "new"
        assert self.systemStockageComparisonError.targetFolderSize == 200
        assert self.systemStockageComparisonError.targetFolderFileCount == 13
        assert self.systemStockageComparisonError.targetStockageTotalMemory == 2000
        assert self.systemStockageComparisonError.targetStockageAvailableMemory == 100
        assert self.systemStockageComparisonError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageComparisonError.targetComponentName == "new component"
        assert self.systemStockageComparisonError.targetComponentType == "soundCard"
        assert self.systemStockageComparisonError.targetSystemId == 8
        assert self.systemStockageComparisonError.targetId == 43
        assert self.systemStockageComparisonError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageComparisonError.targetClassName == "NewTarget"
        assert self.systemStockageComparisonError.targetClassId == 11
        assert self.systemStockageComparisonError.targetClassCode == 257
        assert self.systemStockageComparisonError.description == "updated"

        assert self.systemStockageComparisonError.update({"unknownKey": 1}) == False
        assert self.systemStockageComparisonError.update("not_a_dict") == False
        assert self.systemStockageComparisonError.update({"readOnly": True}) == True
        assert self.systemStockageComparisonError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageComparisonError.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.systemStockageComparisonError.checksum
        assert "checksum" not in self.systemStockageComparisonError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageComparisonError(readOnly=False)
        assert target.from_dict(self.systemStockageComparisonError.to_dict()) == True
        assert target == self.systemStockageComparisonError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageComparisonError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageComparisonError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageComparisonError)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.systemStockageComparisonError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageComparisonError.uuid == "restored-uuid"
        assert self.systemStockageComparisonError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageComparisonError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageComparisonError.checksum
        assert self.systemStockageComparisonError.restore_identity({}) == False
        assert self.systemStockageComparisonError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageComparisonError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageComparisonError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageComparisonError.clone()
            assert clone.uuid != self.systemStockageComparisonError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageComparisonError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageComparisonError = self.build_systemStockageComparisonError(readOnly=True)
        assert lockedSystemStockageComparisonError.unlock() == True
        assert lockedSystemStockageComparisonError.instanceVersion == 2
        assert lockedSystemStockageComparisonError.unlock() == False
        assert lockedSystemStockageComparisonError.instanceVersion == 2
