"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.systemStockageSerializationError import *

class Test_systemStockageSerializationError_u(unittest.TestCase):
    """
        testing class of the SystemStockageSerializationError

            attribute:
                systemStockageSerializationError: class to test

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

    def build_systemStockageSerializationError(self, readOnly: bool = False):
        return SystemStockageSerializationError(
            id=1,
            serializationFormat="json",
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
            eventType="systemStockageSerializationError",
            event="system stockage serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageSerializationError",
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
            self.systemStockageSerializationError = self.build_systemStockageSerializationError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageSerializationError, SystemStockageSerializationError)
        assert isinstance(self.systemStockageSerializationError, SystemStockageError)
        assert isinstance(self.systemStockageSerializationError, SystemStockageEvent)
        assert isinstance(self.systemStockageSerializationError, FolderSerializationError)
        assert isinstance(self.systemStockageSerializationError, FolderError)
        assert isinstance(self.systemStockageSerializationError, FolderEvent)
        assert isinstance(self.systemStockageSerializationError, SystemComponentSerializationError)
        assert isinstance(self.systemStockageSerializationError, SystemComponentError)
        assert isinstance(self.systemStockageSerializationError, SystemComponentEvent)
        assert isinstance(self.systemStockageSerializationError, ClassSerializationError)
        assert isinstance(self.systemStockageSerializationError, ClassSerializationEvent)
        assert isinstance(self.systemStockageSerializationError, ClassError)
        assert isinstance(self.systemStockageSerializationError, ClassEvent)
        assert isinstance(self.systemStockageSerializationError, Error)
        assert isinstance(self.systemStockageSerializationError, Event)
        assert isinstance(self.systemStockageSerializationError, MainClass)
        assert isinstance(self.systemStockageSerializationError, Exception)

        assert self.systemStockageSerializationError.id == 1
        assert self.systemStockageSerializationError.serializationFormat == "json"
        assert self.systemStockageSerializationError.targetFolderPath == "data/disk"
        assert self.systemStockageSerializationError.targetFolderName == "disk"
        assert self.systemStockageSerializationError.targetFolderSize == 100
        assert self.systemStockageSerializationError.targetFolderFileCount == 12
        assert self.systemStockageSerializationError.targetStockageTotalMemory == 1000
        assert self.systemStockageSerializationError.targetStockageAvailableMemory == 750
        assert self.systemStockageSerializationError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageSerializationError.targetComponentName == "test component"
        assert self.systemStockageSerializationError.targetComponentType == "graphicCard"
        assert self.systemStockageSerializationError.targetSystemId == 7
        assert self.systemStockageSerializationError.targetId == 42
        assert self.systemStockageSerializationError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageSerializationError.targetClassName == "TestTarget"
        assert self.systemStockageSerializationError.targetClassId == 10
        assert self.systemStockageSerializationError.targetClassCode == 256
        assert self.systemStockageSerializationError.eventType == "systemStockageSerializationError"
        assert self.systemStockageSerializationError.event == "system stockage serialization error"
        assert self.systemStockageSerializationError.classType == "SystemStockageSerializationError"
        assert self.systemStockageSerializationError.className == "SystemStockageSerializationError"
        assert self.systemStockageSerializationError.isConform == True

    def test_creation(self):
        defaultSystemStockageSerializationError = SystemStockageSerializationError()
        assert defaultSystemStockageSerializationError.id == 0
        assert defaultSystemStockageSerializationError.readOnly == True
        assert defaultSystemStockageSerializationError.serializationFormat == "json"
        assert defaultSystemStockageSerializationError.targetFolderPath == ""
        assert defaultSystemStockageSerializationError.targetFolderName == ""
        assert defaultSystemStockageSerializationError.targetFolderSize == -1
        assert defaultSystemStockageSerializationError.targetFolderFileCount == -1
        assert defaultSystemStockageSerializationError.targetStockageTotalMemory == -1
        assert defaultSystemStockageSerializationError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageSerializationError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageSerializationError.targetComponentName == ""
        assert defaultSystemStockageSerializationError.targetComponentType == ""
        assert defaultSystemStockageSerializationError.targetSystemId == 0
        assert defaultSystemStockageSerializationError.targetId == 0
        assert defaultSystemStockageSerializationError.targetClassUuid == ""
        assert defaultSystemStockageSerializationError.targetClassName == ""
        assert defaultSystemStockageSerializationError.targetClassId == 0
        assert defaultSystemStockageSerializationError.targetClassCode == 0
        assert defaultSystemStockageSerializationError.eventType == "systemStockageSerializationError"
        assert defaultSystemStockageSerializationError.event == "system stockage serialization error"
        assert defaultSystemStockageSerializationError.eventCode == 500
        assert defaultSystemStockageSerializationError.eventLevel == 2
        assert defaultSystemStockageSerializationError.classType == "SystemStockageSerializationError"
        assert defaultSystemStockageSerializationError.className == "SystemStockageSerializationError"
        assert defaultSystemStockageSerializationError.isConform == True

        with self.assertRaises(SystemStockageSerializationError):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(FolderSerializationError):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(ClassSerializationError):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(Error):
            raise defaultSystemStockageSerializationError
        with self.assertRaises(Event):
            raise defaultSystemStockageSerializationError

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                SystemStockageSerializationError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageSerializationError.to_dict()
        createdSystemStockageSerializationError = SystemStockageSerializationError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageSerializationError, SystemStockageSerializationError)
        assert createdSystemStockageSerializationError == self.systemStockageSerializationError
        assert createdSystemStockageSerializationError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerializationError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageSerializationError = SystemStockageSerializationError.__init_from_json__(self.systemStockageSerializationError.to_json())
        assert isinstance(createdSystemStockageSerializationError, SystemStockageSerializationError)
        assert createdSystemStockageSerializationError == self.systemStockageSerializationError

        with self.assertRaises(TypeError):
            SystemStockageSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerializationError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageSerializationError = SystemStockageSerializationError.__init_from_bytes__(self.systemStockageSerializationError.to_bytes())
        assert isinstance(createdSystemStockageSerializationError, SystemStockageSerializationError)
        assert createdSystemStockageSerializationError == self.systemStockageSerializationError

        with self.assertRaises(TypeError):
            SystemStockageSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerializationError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.systemStockageSerializationError, attributeName, newValue)
            assert getattr(self.systemStockageSerializationError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageSerializationError, attributeName, badValue)
            assert getattr(self.systemStockageSerializationError, attributeName) == newValue

            self.systemStockageSerializationError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageSerializationError, attributeName, newValue)
            self.systemStockageSerializationError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageSerializationError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.systemStockageSerializationError, attributeName)
            setattr(self.systemStockageSerializationError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageSerializationError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageSerializationError.check_attributes_conformity() == False
            assert self.systemStockageSerializationError.isConform == False
            assert str(self.systemStockageSerializationError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageSerializationError, f"_{attributeName}", value)
            assert getattr(self.systemStockageSerializationError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageSerializationError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageSerializationError.set_target_from_instance(source) == True
        assert self.systemStockageSerializationError.targetId == 55
        assert self.systemStockageSerializationError.targetClassUuid == source.uuid
        assert self.systemStockageSerializationError.targetClassName == source.className
        assert self.systemStockageSerializationError.targetClassId == 12
        assert self.systemStockageSerializationError.targetClassCode == 0x120
        assert self.systemStockageSerializationError.targetComponentName == source.componentName
        assert self.systemStockageSerializationError.targetComponentType == source.componentType
        assert self.systemStockageSerializationError.targetSystemId == source.systemId
        assert self.systemStockageSerializationError.targetFolderPath == source.folderPath
        assert self.systemStockageSerializationError.targetFolderName == source.folderName
        assert self.systemStockageSerializationError.targetFolderSize == source.folderSize
        assert self.systemStockageSerializationError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerializationError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerializationError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerializationError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerializationError.set_target_from_instance(badSource) == False
        assert self.systemStockageSerializationError.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerializationError.set_target_from_instance(source) == False

        self.systemStockageSerializationError.lock()
        assert self.systemStockageSerializationError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageSerializationError.set_target_from_component(source) == True
        assert self.systemStockageSerializationError.targetId == 55
        assert self.systemStockageSerializationError.targetClassUuid == source.uuid
        assert self.systemStockageSerializationError.targetClassName == source.className
        assert self.systemStockageSerializationError.targetClassId == 12
        assert self.systemStockageSerializationError.targetClassCode == 0x120
        assert self.systemStockageSerializationError.targetComponentName == source.componentName
        assert self.systemStockageSerializationError.targetComponentType == source.componentType
        assert self.systemStockageSerializationError.targetSystemId == source.systemId
        assert self.systemStockageSerializationError.targetFolderPath == source.folderPath
        assert self.systemStockageSerializationError.targetFolderName == source.folderName
        assert self.systemStockageSerializationError.targetFolderSize == source.folderSize
        assert self.systemStockageSerializationError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerializationError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerializationError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerializationError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerializationError.set_target_from_component(badSource) == False
        assert self.systemStockageSerializationError.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerializationError.set_target_from_component(source) == False

        self.systemStockageSerializationError.lock()
        assert self.systemStockageSerializationError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageSerializationError.set_target_from_folder(source) == True
        assert self.systemStockageSerializationError.targetId == 55
        assert self.systemStockageSerializationError.targetClassUuid == source.uuid
        assert self.systemStockageSerializationError.targetClassName == source.className
        assert self.systemStockageSerializationError.targetClassId == 12
        assert self.systemStockageSerializationError.targetClassCode == 0x120
        assert self.systemStockageSerializationError.targetComponentName == source.componentName
        assert self.systemStockageSerializationError.targetComponentType == source.componentType
        assert self.systemStockageSerializationError.targetSystemId == source.systemId
        assert self.systemStockageSerializationError.targetFolderPath == source.folderPath
        assert self.systemStockageSerializationError.targetFolderName == source.folderName
        assert self.systemStockageSerializationError.targetFolderSize == source.folderSize
        assert self.systemStockageSerializationError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerializationError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerializationError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerializationError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerializationError.set_target_from_folder(badSource) == False
        assert self.systemStockageSerializationError.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerializationError.set_target_from_folder(source) == False

        self.systemStockageSerializationError.lock()
        assert self.systemStockageSerializationError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageSerializationError.update({
            "serializationFormat": "bytes",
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
        assert self.systemStockageSerializationError.serializationFormat == "bytes"
        assert self.systemStockageSerializationError.targetFolderPath == "data/new"
        assert self.systemStockageSerializationError.targetFolderName == "new"
        assert self.systemStockageSerializationError.targetFolderSize == 200
        assert self.systemStockageSerializationError.targetFolderFileCount == 13
        assert self.systemStockageSerializationError.targetStockageTotalMemory == 2000
        assert self.systemStockageSerializationError.targetStockageAvailableMemory == 100
        assert self.systemStockageSerializationError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageSerializationError.targetComponentName == "new component"
        assert self.systemStockageSerializationError.targetComponentType == "soundCard"
        assert self.systemStockageSerializationError.targetSystemId == 8
        assert self.systemStockageSerializationError.targetId == 43
        assert self.systemStockageSerializationError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageSerializationError.targetClassName == "NewTarget"
        assert self.systemStockageSerializationError.targetClassId == 11
        assert self.systemStockageSerializationError.targetClassCode == 257
        assert self.systemStockageSerializationError.description == "updated"

        assert self.systemStockageSerializationError.update({"unknownKey": 1}) == False
        assert self.systemStockageSerializationError.update("not_a_dict") == False
        assert self.systemStockageSerializationError.update({"readOnly": True}) == True
        assert self.systemStockageSerializationError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageSerializationError.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.systemStockageSerializationError.checksum
        assert "checksum" not in self.systemStockageSerializationError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageSerializationError(readOnly=False)
        assert target.from_dict(self.systemStockageSerializationError.to_dict()) == True
        assert target == self.systemStockageSerializationError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageSerializationError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageSerializationError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageSerializationError)
        assert "serializationFormat: json" in text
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
        assert self.systemStockageSerializationError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageSerializationError.uuid == "restored-uuid"
        assert self.systemStockageSerializationError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageSerializationError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageSerializationError.checksum
        assert self.systemStockageSerializationError.restore_identity({}) == False
        assert self.systemStockageSerializationError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageSerializationError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageSerializationError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageSerializationError.clone()
            assert clone.uuid != self.systemStockageSerializationError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageSerializationError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageSerializationError = self.build_systemStockageSerializationError(readOnly=True)
        assert lockedSystemStockageSerializationError.unlock() == True
        assert lockedSystemStockageSerializationError.instanceVersion == 2
        assert lockedSystemStockageSerializationError.unlock() == False
        assert lockedSystemStockageSerializationError.instanceVersion == 2
