"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageActiveError import *

class Test_systemStockageActiveError_u(unittest.TestCase):
    """
        testing class of the SystemStockageActiveError

            attribute:
                systemStockageActiveError: class to test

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

    def build_systemStockageActiveError(self, readOnly: bool = False):
        return SystemStockageActiveError(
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
            eventType="systemStockageActiveError",
            event="system stockage active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageActiveError",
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
            self.systemStockageActiveError = self.build_systemStockageActiveError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageActiveError, SystemStockageActiveError)
        assert isinstance(self.systemStockageActiveError, SystemStockageStateError)
        assert isinstance(self.systemStockageActiveError, SystemStockageError)
        assert isinstance(self.systemStockageActiveError, SystemStockageEvent)
        assert isinstance(self.systemStockageActiveError, FolderActiveError)
        assert isinstance(self.systemStockageActiveError, FolderStateError)
        assert isinstance(self.systemStockageActiveError, FolderError)
        assert isinstance(self.systemStockageActiveError, FolderEvent)
        assert isinstance(self.systemStockageActiveError, SystemComponentActiveError)
        assert isinstance(self.systemStockageActiveError, SystemComponentStateError)
        assert isinstance(self.systemStockageActiveError, SystemComponentError)
        assert isinstance(self.systemStockageActiveError, SystemComponentEvent)
        assert isinstance(self.systemStockageActiveError, ClassStateError)
        assert isinstance(self.systemStockageActiveError, ClassStateEvent)
        assert isinstance(self.systemStockageActiveError, ClassError)
        assert isinstance(self.systemStockageActiveError, ClassEvent)
        assert isinstance(self.systemStockageActiveError, Error)
        assert isinstance(self.systemStockageActiveError, Event)
        assert isinstance(self.systemStockageActiveError, MainClass)
        assert isinstance(self.systemStockageActiveError, Exception)

        assert self.systemStockageActiveError.id == 1
        assert self.systemStockageActiveError.stateName == "readOnly"
        assert self.systemStockageActiveError.oldState == "False"
        assert self.systemStockageActiveError.newState == "True"
        assert self.systemStockageActiveError.targetFolderPath == "data/disk"
        assert self.systemStockageActiveError.targetFolderName == "disk"
        assert self.systemStockageActiveError.targetFolderSize == 100
        assert self.systemStockageActiveError.targetFolderFileCount == 12
        assert self.systemStockageActiveError.targetStockageTotalMemory == 1000
        assert self.systemStockageActiveError.targetStockageAvailableMemory == 750
        assert self.systemStockageActiveError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageActiveError.targetComponentName == "test component"
        assert self.systemStockageActiveError.targetComponentType == "graphicCard"
        assert self.systemStockageActiveError.targetSystemId == 7
        assert self.systemStockageActiveError.targetId == 42
        assert self.systemStockageActiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageActiveError.targetClassName == "TestTarget"
        assert self.systemStockageActiveError.targetClassId == 10
        assert self.systemStockageActiveError.targetClassCode == 256
        assert self.systemStockageActiveError.eventType == "systemStockageActiveError"
        assert self.systemStockageActiveError.event == "system stockage active error"
        assert self.systemStockageActiveError.classType == "SystemStockageActiveError"
        assert self.systemStockageActiveError.className == "SystemStockageActiveError"
        assert self.systemStockageActiveError.isConform == True

    def test_creation(self):
        defaultSystemStockageActiveError = SystemStockageActiveError()
        assert defaultSystemStockageActiveError.id == 0
        assert defaultSystemStockageActiveError.readOnly == True
        assert defaultSystemStockageActiveError.stateName == "isActive"
        assert defaultSystemStockageActiveError.oldState == "True"
        assert defaultSystemStockageActiveError.newState == "False"
        assert defaultSystemStockageActiveError.targetFolderPath == ""
        assert defaultSystemStockageActiveError.targetFolderName == ""
        assert defaultSystemStockageActiveError.targetFolderSize == -1
        assert defaultSystemStockageActiveError.targetFolderFileCount == -1
        assert defaultSystemStockageActiveError.targetStockageTotalMemory == -1
        assert defaultSystemStockageActiveError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageActiveError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageActiveError.targetComponentName == ""
        assert defaultSystemStockageActiveError.targetComponentType == ""
        assert defaultSystemStockageActiveError.targetSystemId == 0
        assert defaultSystemStockageActiveError.targetId == 0
        assert defaultSystemStockageActiveError.targetClassUuid == ""
        assert defaultSystemStockageActiveError.targetClassName == ""
        assert defaultSystemStockageActiveError.targetClassId == 0
        assert defaultSystemStockageActiveError.targetClassCode == 0
        assert defaultSystemStockageActiveError.eventType == "systemStockageStateError"
        assert defaultSystemStockageActiveError.event == "system stockage active error"
        assert defaultSystemStockageActiveError.eventCode == 409
        assert defaultSystemStockageActiveError.eventLevel == 2
        assert defaultSystemStockageActiveError.classType == "SystemStockageActiveError"
        assert defaultSystemStockageActiveError.className == "SystemStockageActiveError"
        assert defaultSystemStockageActiveError.isConform == True

        with self.assertRaises(SystemStockageActiveError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(SystemStockageStateError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageActiveError
        with self.assertRaises(FolderActiveError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(FolderStateError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageActiveError
        with self.assertRaises(SystemComponentActiveError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageActiveError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageActiveError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageActiveError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageActiveError
        with self.assertRaises(Error):
            raise defaultSystemStockageActiveError
        with self.assertRaises(Event):
            raise defaultSystemStockageActiveError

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
                SystemStockageActiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageActiveError.to_dict()
        createdSystemStockageActiveError = SystemStockageActiveError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageActiveError, SystemStockageActiveError)
        assert createdSystemStockageActiveError == self.systemStockageActiveError
        assert createdSystemStockageActiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageActiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageActiveError = SystemStockageActiveError.__init_from_json__(self.systemStockageActiveError.to_json())
        assert isinstance(createdSystemStockageActiveError, SystemStockageActiveError)
        assert createdSystemStockageActiveError == self.systemStockageActiveError

        with self.assertRaises(TypeError):
            SystemStockageActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageActiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageActiveError = SystemStockageActiveError.__init_from_bytes__(self.systemStockageActiveError.to_bytes())
        assert isinstance(createdSystemStockageActiveError, SystemStockageActiveError)
        assert createdSystemStockageActiveError == self.systemStockageActiveError

        with self.assertRaises(TypeError):
            SystemStockageActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageActiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageActiveError, attributeName, newValue)
            assert getattr(self.systemStockageActiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageActiveError, attributeName, badValue)
            assert getattr(self.systemStockageActiveError, attributeName) == newValue

            self.systemStockageActiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageActiveError, attributeName, newValue)
            self.systemStockageActiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageActiveError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageActiveError, attributeName)
            setattr(self.systemStockageActiveError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageActiveError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageActiveError.check_attributes_conformity() == False
            assert self.systemStockageActiveError.isConform == False
            assert str(self.systemStockageActiveError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageActiveError, f"_{attributeName}", value)
            assert getattr(self.systemStockageActiveError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageActiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageActiveError.set_target_from_instance(source) == True
        assert self.systemStockageActiveError.targetId == 55
        assert self.systemStockageActiveError.targetClassUuid == source.uuid
        assert self.systemStockageActiveError.targetClassName == source.className
        assert self.systemStockageActiveError.targetClassId == 12
        assert self.systemStockageActiveError.targetClassCode == 0x120
        assert self.systemStockageActiveError.targetComponentName == source.componentName
        assert self.systemStockageActiveError.targetComponentType == source.componentType
        assert self.systemStockageActiveError.targetSystemId == source.systemId
        assert self.systemStockageActiveError.targetFolderPath == source.folderPath
        assert self.systemStockageActiveError.targetFolderName == source.folderName
        assert self.systemStockageActiveError.targetFolderSize == source.folderSize
        assert self.systemStockageActiveError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageActiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageActiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageActiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageActiveError.set_target_from_instance(badSource) == False
        assert self.systemStockageActiveError.targetId == 55

        source._componentName = 123
        assert self.systemStockageActiveError.set_target_from_instance(source) == False

        self.systemStockageActiveError.lock()
        assert self.systemStockageActiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageActiveError.set_target_from_component(source) == True
        assert self.systemStockageActiveError.targetId == 55
        assert self.systemStockageActiveError.targetClassUuid == source.uuid
        assert self.systemStockageActiveError.targetClassName == source.className
        assert self.systemStockageActiveError.targetClassId == 12
        assert self.systemStockageActiveError.targetClassCode == 0x120
        assert self.systemStockageActiveError.targetComponentName == source.componentName
        assert self.systemStockageActiveError.targetComponentType == source.componentType
        assert self.systemStockageActiveError.targetSystemId == source.systemId
        assert self.systemStockageActiveError.targetFolderPath == source.folderPath
        assert self.systemStockageActiveError.targetFolderName == source.folderName
        assert self.systemStockageActiveError.targetFolderSize == source.folderSize
        assert self.systemStockageActiveError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageActiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageActiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageActiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageActiveError.set_target_from_component(badSource) == False
        assert self.systemStockageActiveError.targetId == 55

        source._componentName = 123
        assert self.systemStockageActiveError.set_target_from_component(source) == False

        self.systemStockageActiveError.lock()
        assert self.systemStockageActiveError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageActiveError.set_target_from_folder(source) == True
        assert self.systemStockageActiveError.targetId == 55
        assert self.systemStockageActiveError.targetClassUuid == source.uuid
        assert self.systemStockageActiveError.targetClassName == source.className
        assert self.systemStockageActiveError.targetClassId == 12
        assert self.systemStockageActiveError.targetClassCode == 0x120
        assert self.systemStockageActiveError.targetComponentName == source.componentName
        assert self.systemStockageActiveError.targetComponentType == source.componentType
        assert self.systemStockageActiveError.targetSystemId == source.systemId
        assert self.systemStockageActiveError.targetFolderPath == source.folderPath
        assert self.systemStockageActiveError.targetFolderName == source.folderName
        assert self.systemStockageActiveError.targetFolderSize == source.folderSize
        assert self.systemStockageActiveError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageActiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageActiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageActiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageActiveError.set_target_from_folder(badSource) == False
        assert self.systemStockageActiveError.targetId == 55

        source._componentName = 123
        assert self.systemStockageActiveError.set_target_from_folder(source) == False

        self.systemStockageActiveError.lock()
        assert self.systemStockageActiveError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageActiveError.update({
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
        assert self.systemStockageActiveError.stateName == "isActive"
        assert self.systemStockageActiveError.oldState == "old"
        assert self.systemStockageActiveError.newState == "new"
        assert self.systemStockageActiveError.targetFolderPath == "data/new"
        assert self.systemStockageActiveError.targetFolderName == "new"
        assert self.systemStockageActiveError.targetFolderSize == 200
        assert self.systemStockageActiveError.targetFolderFileCount == 13
        assert self.systemStockageActiveError.targetStockageTotalMemory == 2000
        assert self.systemStockageActiveError.targetStockageAvailableMemory == 100
        assert self.systemStockageActiveError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageActiveError.targetComponentName == "new component"
        assert self.systemStockageActiveError.targetComponentType == "soundCard"
        assert self.systemStockageActiveError.targetSystemId == 8
        assert self.systemStockageActiveError.targetId == 43
        assert self.systemStockageActiveError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageActiveError.targetClassName == "NewTarget"
        assert self.systemStockageActiveError.targetClassId == 11
        assert self.systemStockageActiveError.targetClassCode == 257
        assert self.systemStockageActiveError.description == "updated"

        assert self.systemStockageActiveError.update({"unknownKey": 1}) == False
        assert self.systemStockageActiveError.update("not_a_dict") == False
        assert self.systemStockageActiveError.update({"readOnly": True}) == True
        assert self.systemStockageActiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageActiveError.to_dict()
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
        assert data["checksum"] == self.systemStockageActiveError.checksum
        assert "checksum" not in self.systemStockageActiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageActiveError(readOnly=False)
        assert target.from_dict(self.systemStockageActiveError.to_dict()) == True
        assert target == self.systemStockageActiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageActiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageActiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageActiveError)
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
        assert self.systemStockageActiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageActiveError.uuid == "restored-uuid"
        assert self.systemStockageActiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageActiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageActiveError.checksum
        assert self.systemStockageActiveError.restore_identity({}) == False
        assert self.systemStockageActiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageActiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageActiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageActiveError.clone()
            assert clone.uuid != self.systemStockageActiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageActiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageActiveError = self.build_systemStockageActiveError(readOnly=True)
        assert lockedSystemStockageActiveError.unlock() == True
        assert lockedSystemStockageActiveError.instanceVersion == 2
        assert lockedSystemStockageActiveError.unlock() == False
        assert lockedSystemStockageActiveError.instanceVersion == 2
