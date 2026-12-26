"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageFullError import *

class Test_systemStockageFullError_u(unittest.TestCase):
    """
        testing class of the SystemStockageFullError

            attribute:
                systemStockageFullError: class to test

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

    def build_systemStockageFullError(self, readOnly: bool = False):
        return SystemStockageFullError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="systemStockageFullError",
            event="system stockage full error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageFullError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageFullError",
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
            self.systemStockageFullError = self.build_systemStockageFullError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageFullError, SystemStockageFullError)
        assert isinstance(self.systemStockageFullError, SystemStockageStateError)
        assert isinstance(self.systemStockageFullError, SystemStockageError)
        assert isinstance(self.systemStockageFullError, SystemStockageEvent)
        assert isinstance(self.systemStockageFullError, FolderStateError)
        assert isinstance(self.systemStockageFullError, FolderError)
        assert isinstance(self.systemStockageFullError, FolderEvent)
        assert isinstance(self.systemStockageFullError, SystemComponentStateError)
        assert isinstance(self.systemStockageFullError, SystemComponentError)
        assert isinstance(self.systemStockageFullError, SystemComponentEvent)
        assert isinstance(self.systemStockageFullError, ClassStateError)
        assert isinstance(self.systemStockageFullError, ClassStateEvent)
        assert isinstance(self.systemStockageFullError, ClassError)
        assert isinstance(self.systemStockageFullError, ClassEvent)
        assert isinstance(self.systemStockageFullError, Error)
        assert isinstance(self.systemStockageFullError, Event)
        assert isinstance(self.systemStockageFullError, MainClass)
        assert isinstance(self.systemStockageFullError, Exception)

        assert self.systemStockageFullError.id == 1
        assert self.systemStockageFullError.stateName == "readOnly"
        assert self.systemStockageFullError.oldState == "False"
        assert self.systemStockageFullError.newState == "True"
        assert self.systemStockageFullError.targetFolderPath == "data/disk"
        assert self.systemStockageFullError.targetFolderName == "disk"
        assert self.systemStockageFullError.targetFolderSize == 100
        assert self.systemStockageFullError.targetFolderFileCount == 12
        assert self.systemStockageFullError.targetStockageTotalMemory == 1000
        assert self.systemStockageFullError.targetStockageAvailableMemory == 750
        assert self.systemStockageFullError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageFullError.targetComponentName == "test component"
        assert self.systemStockageFullError.targetComponentType == "graphicCard"
        assert self.systemStockageFullError.targetSystemId == 7
        assert self.systemStockageFullError.targetId == 42
        assert self.systemStockageFullError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageFullError.targetClassName == "TestTarget"
        assert self.systemStockageFullError.targetClassId == 10
        assert self.systemStockageFullError.targetClassCode == 256
        assert self.systemStockageFullError.eventType == "systemStockageFullError"
        assert self.systemStockageFullError.event == "system stockage full error"
        assert self.systemStockageFullError.classType == "SystemStockageFullError"
        assert self.systemStockageFullError.className == "SystemStockageFullError"
        assert self.systemStockageFullError.isConform == True

    def test_creation(self):
        defaultSystemStockageFullError = SystemStockageFullError()
        assert defaultSystemStockageFullError.id == 0
        assert defaultSystemStockageFullError.readOnly == True
        assert defaultSystemStockageFullError.stateName == "stockageAvailableMemory"
        assert defaultSystemStockageFullError.oldState == ""
        assert defaultSystemStockageFullError.newState == ""
        assert defaultSystemStockageFullError.targetFolderPath == ""
        assert defaultSystemStockageFullError.targetFolderName == ""
        assert defaultSystemStockageFullError.targetFolderSize == -1
        assert defaultSystemStockageFullError.targetFolderFileCount == -1
        assert defaultSystemStockageFullError.targetStockageTotalMemory == -1
        assert defaultSystemStockageFullError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageFullError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageFullError.targetComponentName == ""
        assert defaultSystemStockageFullError.targetComponentType == ""
        assert defaultSystemStockageFullError.targetSystemId == 0
        assert defaultSystemStockageFullError.targetId == 0
        assert defaultSystemStockageFullError.targetClassUuid == ""
        assert defaultSystemStockageFullError.targetClassName == ""
        assert defaultSystemStockageFullError.targetClassId == 0
        assert defaultSystemStockageFullError.targetClassCode == 0
        assert defaultSystemStockageFullError.eventType == "systemStockageStateError"
        assert defaultSystemStockageFullError.event == "system stockage full error"
        assert defaultSystemStockageFullError.eventCode == 507
        assert defaultSystemStockageFullError.eventLevel == 2
        assert defaultSystemStockageFullError.classType == "SystemStockageFullError"
        assert defaultSystemStockageFullError.className == "SystemStockageFullError"
        assert defaultSystemStockageFullError.isConform == True

        with self.assertRaises(SystemStockageFullError):
            raise defaultSystemStockageFullError
        with self.assertRaises(SystemStockageStateError):
            raise defaultSystemStockageFullError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageFullError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageFullError
        with self.assertRaises(FolderStateError):
            raise defaultSystemStockageFullError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageFullError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageFullError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemStockageFullError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageFullError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageFullError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStockageFullError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageFullError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageFullError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageFullError
        with self.assertRaises(Error):
            raise defaultSystemStockageFullError
        with self.assertRaises(Event):
            raise defaultSystemStockageFullError

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                SystemStockageFullError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageFullError.to_dict()
        createdSystemStockageFullError = SystemStockageFullError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageFullError, SystemStockageFullError)
        assert createdSystemStockageFullError == self.systemStockageFullError
        assert createdSystemStockageFullError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageFullError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageFullError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageFullError = SystemStockageFullError.__init_from_json__(self.systemStockageFullError.to_json())
        assert isinstance(createdSystemStockageFullError, SystemStockageFullError)
        assert createdSystemStockageFullError == self.systemStockageFullError

        with self.assertRaises(TypeError):
            SystemStockageFullError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageFullError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageFullError = SystemStockageFullError.__init_from_bytes__(self.systemStockageFullError.to_bytes())
        assert isinstance(createdSystemStockageFullError, SystemStockageFullError)
        assert createdSystemStockageFullError == self.systemStockageFullError

        with self.assertRaises(TypeError):
            SystemStockageFullError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageFullError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.systemStockageFullError, attributeName, newValue)
            assert getattr(self.systemStockageFullError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageFullError, attributeName, badValue)
            assert getattr(self.systemStockageFullError, attributeName) == newValue

            self.systemStockageFullError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageFullError, attributeName, newValue)
            self.systemStockageFullError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageFullError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.systemStockageFullError, attributeName)
            setattr(self.systemStockageFullError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageFullError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageFullError.check_attributes_conformity() == False
            assert self.systemStockageFullError.isConform == False
            assert str(self.systemStockageFullError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageFullError, f"_{attributeName}", value)
            assert getattr(self.systemStockageFullError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageFullError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageFullError.set_target_from_instance(source) == True
        assert self.systemStockageFullError.targetId == 55
        assert self.systemStockageFullError.targetClassUuid == source.uuid
        assert self.systemStockageFullError.targetClassName == source.className
        assert self.systemStockageFullError.targetClassId == 12
        assert self.systemStockageFullError.targetClassCode == 0x120
        assert self.systemStockageFullError.targetComponentName == source.componentName
        assert self.systemStockageFullError.targetComponentType == source.componentType
        assert self.systemStockageFullError.targetSystemId == source.systemId
        assert self.systemStockageFullError.targetFolderPath == source.folderPath
        assert self.systemStockageFullError.targetFolderName == source.folderName
        assert self.systemStockageFullError.targetFolderSize == source.folderSize
        assert self.systemStockageFullError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageFullError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageFullError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageFullError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageFullError.set_target_from_instance(badSource) == False
        assert self.systemStockageFullError.targetId == 55

        source._componentName = 123
        assert self.systemStockageFullError.set_target_from_instance(source) == False

        self.systemStockageFullError.lock()
        assert self.systemStockageFullError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageFullError.set_target_from_component(source) == True
        assert self.systemStockageFullError.targetId == 55
        assert self.systemStockageFullError.targetClassUuid == source.uuid
        assert self.systemStockageFullError.targetClassName == source.className
        assert self.systemStockageFullError.targetClassId == 12
        assert self.systemStockageFullError.targetClassCode == 0x120
        assert self.systemStockageFullError.targetComponentName == source.componentName
        assert self.systemStockageFullError.targetComponentType == source.componentType
        assert self.systemStockageFullError.targetSystemId == source.systemId
        assert self.systemStockageFullError.targetFolderPath == source.folderPath
        assert self.systemStockageFullError.targetFolderName == source.folderName
        assert self.systemStockageFullError.targetFolderSize == source.folderSize
        assert self.systemStockageFullError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageFullError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageFullError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageFullError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageFullError.set_target_from_component(badSource) == False
        assert self.systemStockageFullError.targetId == 55

        source._componentName = 123
        assert self.systemStockageFullError.set_target_from_component(source) == False

        self.systemStockageFullError.lock()
        assert self.systemStockageFullError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageFullError.set_target_from_folder(source) == True
        assert self.systemStockageFullError.targetId == 55
        assert self.systemStockageFullError.targetClassUuid == source.uuid
        assert self.systemStockageFullError.targetClassName == source.className
        assert self.systemStockageFullError.targetClassId == 12
        assert self.systemStockageFullError.targetClassCode == 0x120
        assert self.systemStockageFullError.targetComponentName == source.componentName
        assert self.systemStockageFullError.targetComponentType == source.componentType
        assert self.systemStockageFullError.targetSystemId == source.systemId
        assert self.systemStockageFullError.targetFolderPath == source.folderPath
        assert self.systemStockageFullError.targetFolderName == source.folderName
        assert self.systemStockageFullError.targetFolderSize == source.folderSize
        assert self.systemStockageFullError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageFullError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageFullError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageFullError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageFullError.set_target_from_folder(badSource) == False
        assert self.systemStockageFullError.targetId == 55

        source._componentName = 123
        assert self.systemStockageFullError.set_target_from_folder(source) == False

        self.systemStockageFullError.lock()
        assert self.systemStockageFullError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageFullError.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.systemStockageFullError.stateName == "isActive"
        assert self.systemStockageFullError.oldState == "old"
        assert self.systemStockageFullError.newState == "new"
        assert self.systemStockageFullError.targetFolderPath == "data/new"
        assert self.systemStockageFullError.targetFolderName == "new"
        assert self.systemStockageFullError.targetFolderSize == 200
        assert self.systemStockageFullError.targetFolderFileCount == 13
        assert self.systemStockageFullError.targetStockageTotalMemory == 2000
        assert self.systemStockageFullError.targetStockageAvailableMemory == 100
        assert self.systemStockageFullError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageFullError.targetComponentName == "new component"
        assert self.systemStockageFullError.targetComponentType == "soundCard"
        assert self.systemStockageFullError.targetSystemId == 8
        assert self.systemStockageFullError.targetId == 43
        assert self.systemStockageFullError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageFullError.targetClassName == "NewTarget"
        assert self.systemStockageFullError.targetClassId == 11
        assert self.systemStockageFullError.targetClassCode == 257
        assert self.systemStockageFullError.description == "updated"

        assert self.systemStockageFullError.update({"unknownKey": 1}) == False
        assert self.systemStockageFullError.update("not_a_dict") == False
        assert self.systemStockageFullError.update({"readOnly": True}) == True
        assert self.systemStockageFullError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageFullError.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.systemStockageFullError.checksum
        assert "checksum" not in self.systemStockageFullError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageFullError(readOnly=False)
        assert target.from_dict(self.systemStockageFullError.to_dict()) == True
        assert target == self.systemStockageFullError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageFullError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageFullError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageFullError)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.systemStockageFullError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageFullError.uuid == "restored-uuid"
        assert self.systemStockageFullError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageFullError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageFullError.checksum
        assert self.systemStockageFullError.restore_identity({}) == False
        assert self.systemStockageFullError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageFullError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageFullError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageFullError.clone()
            assert clone.uuid != self.systemStockageFullError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageFullError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageFullError = self.build_systemStockageFullError(readOnly=True)
        assert lockedSystemStockageFullError.unlock() == True
        assert lockedSystemStockageFullError.instanceVersion == 2
        assert lockedSystemStockageFullError.unlock() == False
        assert lockedSystemStockageFullError.instanceVersion == 2
