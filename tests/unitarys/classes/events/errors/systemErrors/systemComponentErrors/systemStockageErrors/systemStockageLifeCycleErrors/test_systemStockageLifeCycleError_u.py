"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageLifeCycleError import *

class Test_systemStockageLifeCycleError_u(unittest.TestCase):
    """
        testing class of the SystemStockageLifeCycleError

            attribute:
                systemStockageLifeCycleError: class to test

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

    def build_systemStockageLifeCycleError(self, readOnly: bool = False):
        return SystemStockageLifeCycleError(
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
            eventType="systemStockageLifeCycleError",
            event="system stockage life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLifeCycleError",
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
            self.systemStockageLifeCycleError = self.build_systemStockageLifeCycleError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageLifeCycleError, SystemStockageLifeCycleError)
        assert isinstance(self.systemStockageLifeCycleError, SystemStockageError)
        assert isinstance(self.systemStockageLifeCycleError, SystemStockageEvent)
        assert isinstance(self.systemStockageLifeCycleError, FolderLifeCycleError)
        assert isinstance(self.systemStockageLifeCycleError, FolderError)
        assert isinstance(self.systemStockageLifeCycleError, FolderEvent)
        assert isinstance(self.systemStockageLifeCycleError, SystemComponentLifeCycleError)
        assert isinstance(self.systemStockageLifeCycleError, SystemComponentError)
        assert isinstance(self.systemStockageLifeCycleError, SystemComponentEvent)
        assert isinstance(self.systemStockageLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.systemStockageLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageLifeCycleError, ClassError)
        assert isinstance(self.systemStockageLifeCycleError, ClassEvent)
        assert isinstance(self.systemStockageLifeCycleError, Error)
        assert isinstance(self.systemStockageLifeCycleError, Event)
        assert isinstance(self.systemStockageLifeCycleError, MainClass)
        assert isinstance(self.systemStockageLifeCycleError, Exception)

        assert self.systemStockageLifeCycleError.id == 1
        assert self.systemStockageLifeCycleError.targetFolderPath == "data/disk"
        assert self.systemStockageLifeCycleError.targetFolderName == "disk"
        assert self.systemStockageLifeCycleError.targetFolderSize == 100
        assert self.systemStockageLifeCycleError.targetFolderFileCount == 12
        assert self.systemStockageLifeCycleError.targetStockageTotalMemory == 1000
        assert self.systemStockageLifeCycleError.targetStockageAvailableMemory == 750
        assert self.systemStockageLifeCycleError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageLifeCycleError.targetComponentName == "test component"
        assert self.systemStockageLifeCycleError.targetComponentType == "graphicCard"
        assert self.systemStockageLifeCycleError.targetSystemId == 7
        assert self.systemStockageLifeCycleError.targetId == 42
        assert self.systemStockageLifeCycleError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageLifeCycleError.targetClassName == "TestTarget"
        assert self.systemStockageLifeCycleError.targetClassId == 10
        assert self.systemStockageLifeCycleError.targetClassCode == 256
        assert self.systemStockageLifeCycleError.eventType == "systemStockageLifeCycleError"
        assert self.systemStockageLifeCycleError.event == "system stockage life cycle error"
        assert self.systemStockageLifeCycleError.classType == "SystemStockageLifeCycleError"
        assert self.systemStockageLifeCycleError.className == "SystemStockageLifeCycleError"
        assert self.systemStockageLifeCycleError.isConform == True

    def test_creation(self):
        defaultSystemStockageLifeCycleError = SystemStockageLifeCycleError()
        assert defaultSystemStockageLifeCycleError.id == 0
        assert defaultSystemStockageLifeCycleError.readOnly == True
        assert defaultSystemStockageLifeCycleError.targetFolderPath == ""
        assert defaultSystemStockageLifeCycleError.targetFolderName == ""
        assert defaultSystemStockageLifeCycleError.targetFolderSize == -1
        assert defaultSystemStockageLifeCycleError.targetFolderFileCount == -1
        assert defaultSystemStockageLifeCycleError.targetStockageTotalMemory == -1
        assert defaultSystemStockageLifeCycleError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageLifeCycleError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageLifeCycleError.targetComponentName == ""
        assert defaultSystemStockageLifeCycleError.targetComponentType == ""
        assert defaultSystemStockageLifeCycleError.targetSystemId == 0
        assert defaultSystemStockageLifeCycleError.targetId == 0
        assert defaultSystemStockageLifeCycleError.targetClassUuid == ""
        assert defaultSystemStockageLifeCycleError.targetClassName == ""
        assert defaultSystemStockageLifeCycleError.targetClassId == 0
        assert defaultSystemStockageLifeCycleError.targetClassCode == 0
        assert defaultSystemStockageLifeCycleError.eventType == "systemStockageLifeCycleError"
        assert defaultSystemStockageLifeCycleError.event == "system stockage life cycle error"
        assert defaultSystemStockageLifeCycleError.eventCode == 500
        assert defaultSystemStockageLifeCycleError.eventLevel == 2
        assert defaultSystemStockageLifeCycleError.classType == "SystemStockageLifeCycleError"
        assert defaultSystemStockageLifeCycleError.className == "SystemStockageLifeCycleError"
        assert defaultSystemStockageLifeCycleError.isConform == True

        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(FolderLifeCycleError):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(Error):
            raise defaultSystemStockageLifeCycleError
        with self.assertRaises(Event):
            raise defaultSystemStockageLifeCycleError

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
                SystemStockageLifeCycleError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageLifeCycleError.to_dict()
        createdSystemStockageLifeCycleError = SystemStockageLifeCycleError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageLifeCycleError, SystemStockageLifeCycleError)
        assert createdSystemStockageLifeCycleError == self.systemStockageLifeCycleError
        assert createdSystemStockageLifeCycleError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageLifeCycleError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageLifeCycleError = SystemStockageLifeCycleError.__init_from_json__(self.systemStockageLifeCycleError.to_json())
        assert isinstance(createdSystemStockageLifeCycleError, SystemStockageLifeCycleError)
        assert createdSystemStockageLifeCycleError == self.systemStockageLifeCycleError

        with self.assertRaises(TypeError):
            SystemStockageLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageLifeCycleError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageLifeCycleError = SystemStockageLifeCycleError.__init_from_bytes__(self.systemStockageLifeCycleError.to_bytes())
        assert isinstance(createdSystemStockageLifeCycleError, SystemStockageLifeCycleError)
        assert createdSystemStockageLifeCycleError == self.systemStockageLifeCycleError

        with self.assertRaises(TypeError):
            SystemStockageLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageLifeCycleError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageLifeCycleError, attributeName, newValue)
            assert getattr(self.systemStockageLifeCycleError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageLifeCycleError, attributeName, badValue)
            assert getattr(self.systemStockageLifeCycleError, attributeName) == newValue

            self.systemStockageLifeCycleError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageLifeCycleError, attributeName, newValue)
            self.systemStockageLifeCycleError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageLifeCycleError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageLifeCycleError, attributeName)
            setattr(self.systemStockageLifeCycleError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageLifeCycleError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageLifeCycleError.check_attributes_conformity() == False
            assert self.systemStockageLifeCycleError.isConform == False
            assert str(self.systemStockageLifeCycleError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageLifeCycleError, f"_{attributeName}", value)
            assert getattr(self.systemStockageLifeCycleError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageLifeCycleError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageLifeCycleError.set_target_from_instance(source) == True
        assert self.systemStockageLifeCycleError.targetId == 55
        assert self.systemStockageLifeCycleError.targetClassUuid == source.uuid
        assert self.systemStockageLifeCycleError.targetClassName == source.className
        assert self.systemStockageLifeCycleError.targetClassId == 12
        assert self.systemStockageLifeCycleError.targetClassCode == 0x120
        assert self.systemStockageLifeCycleError.targetComponentName == source.componentName
        assert self.systemStockageLifeCycleError.targetComponentType == source.componentType
        assert self.systemStockageLifeCycleError.targetSystemId == source.systemId
        assert self.systemStockageLifeCycleError.targetFolderPath == source.folderPath
        assert self.systemStockageLifeCycleError.targetFolderName == source.folderName
        assert self.systemStockageLifeCycleError.targetFolderSize == source.folderSize
        assert self.systemStockageLifeCycleError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLifeCycleError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLifeCycleError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLifeCycleError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLifeCycleError.set_target_from_instance(badSource) == False
        assert self.systemStockageLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.systemStockageLifeCycleError.set_target_from_instance(source) == False

        self.systemStockageLifeCycleError.lock()
        assert self.systemStockageLifeCycleError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageLifeCycleError.set_target_from_component(source) == True
        assert self.systemStockageLifeCycleError.targetId == 55
        assert self.systemStockageLifeCycleError.targetClassUuid == source.uuid
        assert self.systemStockageLifeCycleError.targetClassName == source.className
        assert self.systemStockageLifeCycleError.targetClassId == 12
        assert self.systemStockageLifeCycleError.targetClassCode == 0x120
        assert self.systemStockageLifeCycleError.targetComponentName == source.componentName
        assert self.systemStockageLifeCycleError.targetComponentType == source.componentType
        assert self.systemStockageLifeCycleError.targetSystemId == source.systemId
        assert self.systemStockageLifeCycleError.targetFolderPath == source.folderPath
        assert self.systemStockageLifeCycleError.targetFolderName == source.folderName
        assert self.systemStockageLifeCycleError.targetFolderSize == source.folderSize
        assert self.systemStockageLifeCycleError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLifeCycleError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLifeCycleError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLifeCycleError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLifeCycleError.set_target_from_component(badSource) == False
        assert self.systemStockageLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.systemStockageLifeCycleError.set_target_from_component(source) == False

        self.systemStockageLifeCycleError.lock()
        assert self.systemStockageLifeCycleError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageLifeCycleError.set_target_from_folder(source) == True
        assert self.systemStockageLifeCycleError.targetId == 55
        assert self.systemStockageLifeCycleError.targetClassUuid == source.uuid
        assert self.systemStockageLifeCycleError.targetClassName == source.className
        assert self.systemStockageLifeCycleError.targetClassId == 12
        assert self.systemStockageLifeCycleError.targetClassCode == 0x120
        assert self.systemStockageLifeCycleError.targetComponentName == source.componentName
        assert self.systemStockageLifeCycleError.targetComponentType == source.componentType
        assert self.systemStockageLifeCycleError.targetSystemId == source.systemId
        assert self.systemStockageLifeCycleError.targetFolderPath == source.folderPath
        assert self.systemStockageLifeCycleError.targetFolderName == source.folderName
        assert self.systemStockageLifeCycleError.targetFolderSize == source.folderSize
        assert self.systemStockageLifeCycleError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLifeCycleError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLifeCycleError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLifeCycleError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLifeCycleError.set_target_from_folder(badSource) == False
        assert self.systemStockageLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.systemStockageLifeCycleError.set_target_from_folder(source) == False

        self.systemStockageLifeCycleError.lock()
        assert self.systemStockageLifeCycleError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageLifeCycleError.update({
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
        assert self.systemStockageLifeCycleError.targetFolderPath == "data/new"
        assert self.systemStockageLifeCycleError.targetFolderName == "new"
        assert self.systemStockageLifeCycleError.targetFolderSize == 200
        assert self.systemStockageLifeCycleError.targetFolderFileCount == 13
        assert self.systemStockageLifeCycleError.targetStockageTotalMemory == 2000
        assert self.systemStockageLifeCycleError.targetStockageAvailableMemory == 100
        assert self.systemStockageLifeCycleError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageLifeCycleError.targetComponentName == "new component"
        assert self.systemStockageLifeCycleError.targetComponentType == "soundCard"
        assert self.systemStockageLifeCycleError.targetSystemId == 8
        assert self.systemStockageLifeCycleError.targetId == 43
        assert self.systemStockageLifeCycleError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageLifeCycleError.targetClassName == "NewTarget"
        assert self.systemStockageLifeCycleError.targetClassId == 11
        assert self.systemStockageLifeCycleError.targetClassCode == 257
        assert self.systemStockageLifeCycleError.description == "updated"

        assert self.systemStockageLifeCycleError.update({"unknownKey": 1}) == False
        assert self.systemStockageLifeCycleError.update("not_a_dict") == False
        assert self.systemStockageLifeCycleError.update({"readOnly": True}) == True
        assert self.systemStockageLifeCycleError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageLifeCycleError.to_dict()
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
        assert data["checksum"] == self.systemStockageLifeCycleError.checksum
        assert "checksum" not in self.systemStockageLifeCycleError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageLifeCycleError(readOnly=False)
        assert target.from_dict(self.systemStockageLifeCycleError.to_dict()) == True
        assert target == self.systemStockageLifeCycleError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageLifeCycleError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageLifeCycleError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageLifeCycleError)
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
        assert self.systemStockageLifeCycleError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageLifeCycleError.uuid == "restored-uuid"
        assert self.systemStockageLifeCycleError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageLifeCycleError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageLifeCycleError.checksum
        assert self.systemStockageLifeCycleError.restore_identity({}) == False
        assert self.systemStockageLifeCycleError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageLifeCycleError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageLifeCycleError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageLifeCycleError.clone()
            assert clone.uuid != self.systemStockageLifeCycleError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageLifeCycleError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageLifeCycleError = self.build_systemStockageLifeCycleError(readOnly=True)
        assert lockedSystemStockageLifeCycleError.unlock() == True
        assert lockedSystemStockageLifeCycleError.instanceVersion == 2
        assert lockedSystemStockageLifeCycleError.unlock() == False
        assert lockedSystemStockageLifeCycleError.instanceVersion == 2
