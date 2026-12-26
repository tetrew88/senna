"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageStateError import *

class Test_systemStockageStateError_u(unittest.TestCase):
    """
        testing class of the SystemStockageStateError

            attribute:
                systemStockageStateError: class to test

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

    def build_systemStockageStateError(self, readOnly: bool = False):
        return SystemStockageStateError(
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
            eventType="systemStockageStateError",
            event="system stockage state error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageStateError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageStateError",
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
            self.systemStockageStateError = self.build_systemStockageStateError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageStateError, SystemStockageStateError)
        assert isinstance(self.systemStockageStateError, SystemStockageError)
        assert isinstance(self.systemStockageStateError, SystemStockageEvent)
        assert isinstance(self.systemStockageStateError, FolderStateError)
        assert isinstance(self.systemStockageStateError, FolderError)
        assert isinstance(self.systemStockageStateError, FolderEvent)
        assert isinstance(self.systemStockageStateError, SystemComponentStateError)
        assert isinstance(self.systemStockageStateError, SystemComponentError)
        assert isinstance(self.systemStockageStateError, SystemComponentEvent)
        assert isinstance(self.systemStockageStateError, ClassStateError)
        assert isinstance(self.systemStockageStateError, ClassStateEvent)
        assert isinstance(self.systemStockageStateError, ClassError)
        assert isinstance(self.systemStockageStateError, ClassEvent)
        assert isinstance(self.systemStockageStateError, Error)
        assert isinstance(self.systemStockageStateError, Event)
        assert isinstance(self.systemStockageStateError, MainClass)
        assert isinstance(self.systemStockageStateError, Exception)

        assert self.systemStockageStateError.id == 1
        assert self.systemStockageStateError.stateName == "readOnly"
        assert self.systemStockageStateError.oldState == "False"
        assert self.systemStockageStateError.newState == "True"
        assert self.systemStockageStateError.targetFolderPath == "data/disk"
        assert self.systemStockageStateError.targetFolderName == "disk"
        assert self.systemStockageStateError.targetFolderSize == 100
        assert self.systemStockageStateError.targetFolderFileCount == 12
        assert self.systemStockageStateError.targetStockageTotalMemory == 1000
        assert self.systemStockageStateError.targetStockageAvailableMemory == 750
        assert self.systemStockageStateError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageStateError.targetComponentName == "test component"
        assert self.systemStockageStateError.targetComponentType == "graphicCard"
        assert self.systemStockageStateError.targetSystemId == 7
        assert self.systemStockageStateError.targetId == 42
        assert self.systemStockageStateError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageStateError.targetClassName == "TestTarget"
        assert self.systemStockageStateError.targetClassId == 10
        assert self.systemStockageStateError.targetClassCode == 256
        assert self.systemStockageStateError.eventType == "systemStockageStateError"
        assert self.systemStockageStateError.event == "system stockage state error"
        assert self.systemStockageStateError.classType == "SystemStockageStateError"
        assert self.systemStockageStateError.className == "SystemStockageStateError"
        assert self.systemStockageStateError.isConform == True

    def test_creation(self):
        defaultSystemStockageStateError = SystemStockageStateError()
        assert defaultSystemStockageStateError.id == 0
        assert defaultSystemStockageStateError.readOnly == True
        assert defaultSystemStockageStateError.stateName == ""
        assert defaultSystemStockageStateError.oldState == ""
        assert defaultSystemStockageStateError.newState == ""
        assert defaultSystemStockageStateError.targetFolderPath == ""
        assert defaultSystemStockageStateError.targetFolderName == ""
        assert defaultSystemStockageStateError.targetFolderSize == -1
        assert defaultSystemStockageStateError.targetFolderFileCount == -1
        assert defaultSystemStockageStateError.targetStockageTotalMemory == -1
        assert defaultSystemStockageStateError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageStateError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageStateError.targetComponentName == ""
        assert defaultSystemStockageStateError.targetComponentType == ""
        assert defaultSystemStockageStateError.targetSystemId == 0
        assert defaultSystemStockageStateError.targetId == 0
        assert defaultSystemStockageStateError.targetClassUuid == ""
        assert defaultSystemStockageStateError.targetClassName == ""
        assert defaultSystemStockageStateError.targetClassId == 0
        assert defaultSystemStockageStateError.targetClassCode == 0
        assert defaultSystemStockageStateError.eventType == "systemStockageStateError"
        assert defaultSystemStockageStateError.event == "system stockage state error"
        assert defaultSystemStockageStateError.eventCode == 0
        assert defaultSystemStockageStateError.eventLevel == 0
        assert defaultSystemStockageStateError.classType == "SystemStockageStateError"
        assert defaultSystemStockageStateError.className == "SystemStockageStateError"
        assert defaultSystemStockageStateError.isConform == True

        with self.assertRaises(SystemStockageStateError):
            raise defaultSystemStockageStateError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageStateError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageStateError
        with self.assertRaises(FolderStateError):
            raise defaultSystemStockageStateError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageStateError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageStateError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemStockageStateError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageStateError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageStateError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStockageStateError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageStateError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageStateError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageStateError
        with self.assertRaises(Error):
            raise defaultSystemStockageStateError
        with self.assertRaises(Event):
            raise defaultSystemStockageStateError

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
                SystemStockageStateError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageStateError.to_dict()
        createdSystemStockageStateError = SystemStockageStateError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageStateError, SystemStockageStateError)
        assert createdSystemStockageStateError == self.systemStockageStateError
        assert createdSystemStockageStateError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageStateError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageStateError = SystemStockageStateError.__init_from_json__(self.systemStockageStateError.to_json())
        assert isinstance(createdSystemStockageStateError, SystemStockageStateError)
        assert createdSystemStockageStateError == self.systemStockageStateError

        with self.assertRaises(TypeError):
            SystemStockageStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageStateError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageStateError = SystemStockageStateError.__init_from_bytes__(self.systemStockageStateError.to_bytes())
        assert isinstance(createdSystemStockageStateError, SystemStockageStateError)
        assert createdSystemStockageStateError == self.systemStockageStateError

        with self.assertRaises(TypeError):
            SystemStockageStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageStateError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageStateError, attributeName, newValue)
            assert getattr(self.systemStockageStateError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageStateError, attributeName, badValue)
            assert getattr(self.systemStockageStateError, attributeName) == newValue

            self.systemStockageStateError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageStateError, attributeName, newValue)
            self.systemStockageStateError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageStateError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageStateError, attributeName)
            setattr(self.systemStockageStateError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageStateError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageStateError.check_attributes_conformity() == False
            assert self.systemStockageStateError.isConform == False
            assert str(self.systemStockageStateError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageStateError, f"_{attributeName}", value)
            assert getattr(self.systemStockageStateError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageStateError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageStateError.set_target_from_instance(source) == True
        assert self.systemStockageStateError.targetId == 55
        assert self.systemStockageStateError.targetClassUuid == source.uuid
        assert self.systemStockageStateError.targetClassName == source.className
        assert self.systemStockageStateError.targetClassId == 12
        assert self.systemStockageStateError.targetClassCode == 0x120
        assert self.systemStockageStateError.targetComponentName == source.componentName
        assert self.systemStockageStateError.targetComponentType == source.componentType
        assert self.systemStockageStateError.targetSystemId == source.systemId
        assert self.systemStockageStateError.targetFolderPath == source.folderPath
        assert self.systemStockageStateError.targetFolderName == source.folderName
        assert self.systemStockageStateError.targetFolderSize == source.folderSize
        assert self.systemStockageStateError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageStateError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageStateError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageStateError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageStateError.set_target_from_instance(badSource) == False
        assert self.systemStockageStateError.targetId == 55

        source._componentName = 123
        assert self.systemStockageStateError.set_target_from_instance(source) == False

        self.systemStockageStateError.lock()
        assert self.systemStockageStateError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageStateError.set_target_from_component(source) == True
        assert self.systemStockageStateError.targetId == 55
        assert self.systemStockageStateError.targetClassUuid == source.uuid
        assert self.systemStockageStateError.targetClassName == source.className
        assert self.systemStockageStateError.targetClassId == 12
        assert self.systemStockageStateError.targetClassCode == 0x120
        assert self.systemStockageStateError.targetComponentName == source.componentName
        assert self.systemStockageStateError.targetComponentType == source.componentType
        assert self.systemStockageStateError.targetSystemId == source.systemId
        assert self.systemStockageStateError.targetFolderPath == source.folderPath
        assert self.systemStockageStateError.targetFolderName == source.folderName
        assert self.systemStockageStateError.targetFolderSize == source.folderSize
        assert self.systemStockageStateError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageStateError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageStateError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageStateError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageStateError.set_target_from_component(badSource) == False
        assert self.systemStockageStateError.targetId == 55

        source._componentName = 123
        assert self.systemStockageStateError.set_target_from_component(source) == False

        self.systemStockageStateError.lock()
        assert self.systemStockageStateError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageStateError.set_target_from_folder(source) == True
        assert self.systemStockageStateError.targetId == 55
        assert self.systemStockageStateError.targetClassUuid == source.uuid
        assert self.systemStockageStateError.targetClassName == source.className
        assert self.systemStockageStateError.targetClassId == 12
        assert self.systemStockageStateError.targetClassCode == 0x120
        assert self.systemStockageStateError.targetComponentName == source.componentName
        assert self.systemStockageStateError.targetComponentType == source.componentType
        assert self.systemStockageStateError.targetSystemId == source.systemId
        assert self.systemStockageStateError.targetFolderPath == source.folderPath
        assert self.systemStockageStateError.targetFolderName == source.folderName
        assert self.systemStockageStateError.targetFolderSize == source.folderSize
        assert self.systemStockageStateError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageStateError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageStateError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageStateError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageStateError.set_target_from_folder(badSource) == False
        assert self.systemStockageStateError.targetId == 55

        source._componentName = 123
        assert self.systemStockageStateError.set_target_from_folder(source) == False

        self.systemStockageStateError.lock()
        assert self.systemStockageStateError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageStateError.update({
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
        assert self.systemStockageStateError.stateName == "isActive"
        assert self.systemStockageStateError.oldState == "old"
        assert self.systemStockageStateError.newState == "new"
        assert self.systemStockageStateError.targetFolderPath == "data/new"
        assert self.systemStockageStateError.targetFolderName == "new"
        assert self.systemStockageStateError.targetFolderSize == 200
        assert self.systemStockageStateError.targetFolderFileCount == 13
        assert self.systemStockageStateError.targetStockageTotalMemory == 2000
        assert self.systemStockageStateError.targetStockageAvailableMemory == 100
        assert self.systemStockageStateError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageStateError.targetComponentName == "new component"
        assert self.systemStockageStateError.targetComponentType == "soundCard"
        assert self.systemStockageStateError.targetSystemId == 8
        assert self.systemStockageStateError.targetId == 43
        assert self.systemStockageStateError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageStateError.targetClassName == "NewTarget"
        assert self.systemStockageStateError.targetClassId == 11
        assert self.systemStockageStateError.targetClassCode == 257
        assert self.systemStockageStateError.description == "updated"

        assert self.systemStockageStateError.update({"unknownKey": 1}) == False
        assert self.systemStockageStateError.update("not_a_dict") == False
        assert self.systemStockageStateError.update({"readOnly": True}) == True
        assert self.systemStockageStateError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageStateError.to_dict()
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
        assert data["checksum"] == self.systemStockageStateError.checksum
        assert "checksum" not in self.systemStockageStateError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageStateError(readOnly=False)
        assert target.from_dict(self.systemStockageStateError.to_dict()) == True
        assert target == self.systemStockageStateError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageStateError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageStateError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageStateError)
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
        assert self.systemStockageStateError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageStateError.uuid == "restored-uuid"
        assert self.systemStockageStateError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageStateError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageStateError.checksum
        assert self.systemStockageStateError.restore_identity({}) == False
        assert self.systemStockageStateError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageStateError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageStateError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageStateError.clone()
            assert clone.uuid != self.systemStockageStateError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageStateError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageStateError = self.build_systemStockageStateError(readOnly=True)
        assert lockedSystemStockageStateError.unlock() == True
        assert lockedSystemStockageStateError.instanceVersion == 2
        assert lockedSystemStockageStateError.unlock() == False
        assert lockedSystemStockageStateError.instanceVersion == 2
