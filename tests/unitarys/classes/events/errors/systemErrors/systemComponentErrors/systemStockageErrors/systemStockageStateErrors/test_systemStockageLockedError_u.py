"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageLockedError import *

class Test_systemStockageLockedError_u(unittest.TestCase):
    """
        testing class of the SystemStockageLockedError

            attribute:
                systemStockageLockedError: class to test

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

    def build_systemStockageLockedError(self, readOnly: bool = False):
        return SystemStockageLockedError(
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
            eventType="systemStockageLockedError",
            event="system stockage locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLockedError",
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
            self.systemStockageLockedError = self.build_systemStockageLockedError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageLockedError, SystemStockageLockedError)
        assert isinstance(self.systemStockageLockedError, SystemStockageStateError)
        assert isinstance(self.systemStockageLockedError, SystemStockageError)
        assert isinstance(self.systemStockageLockedError, SystemStockageEvent)
        assert isinstance(self.systemStockageLockedError, FolderLockedError)
        assert isinstance(self.systemStockageLockedError, FolderStateError)
        assert isinstance(self.systemStockageLockedError, FolderError)
        assert isinstance(self.systemStockageLockedError, FolderEvent)
        assert isinstance(self.systemStockageLockedError, SystemComponentLockedError)
        assert isinstance(self.systemStockageLockedError, SystemComponentStateError)
        assert isinstance(self.systemStockageLockedError, SystemComponentError)
        assert isinstance(self.systemStockageLockedError, SystemComponentEvent)
        assert isinstance(self.systemStockageLockedError, ClassStateError)
        assert isinstance(self.systemStockageLockedError, ClassStateEvent)
        assert isinstance(self.systemStockageLockedError, ClassError)
        assert isinstance(self.systemStockageLockedError, ClassEvent)
        assert isinstance(self.systemStockageLockedError, Error)
        assert isinstance(self.systemStockageLockedError, Event)
        assert isinstance(self.systemStockageLockedError, MainClass)
        assert isinstance(self.systemStockageLockedError, Exception)

        assert self.systemStockageLockedError.id == 1
        assert self.systemStockageLockedError.stateName == "readOnly"
        assert self.systemStockageLockedError.oldState == "False"
        assert self.systemStockageLockedError.newState == "True"
        assert self.systemStockageLockedError.targetFolderPath == "data/disk"
        assert self.systemStockageLockedError.targetFolderName == "disk"
        assert self.systemStockageLockedError.targetFolderSize == 100
        assert self.systemStockageLockedError.targetFolderFileCount == 12
        assert self.systemStockageLockedError.targetStockageTotalMemory == 1000
        assert self.systemStockageLockedError.targetStockageAvailableMemory == 750
        assert self.systemStockageLockedError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageLockedError.targetComponentName == "test component"
        assert self.systemStockageLockedError.targetComponentType == "graphicCard"
        assert self.systemStockageLockedError.targetSystemId == 7
        assert self.systemStockageLockedError.targetId == 42
        assert self.systemStockageLockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageLockedError.targetClassName == "TestTarget"
        assert self.systemStockageLockedError.targetClassId == 10
        assert self.systemStockageLockedError.targetClassCode == 256
        assert self.systemStockageLockedError.eventType == "systemStockageLockedError"
        assert self.systemStockageLockedError.event == "system stockage locked error"
        assert self.systemStockageLockedError.classType == "SystemStockageLockedError"
        assert self.systemStockageLockedError.className == "SystemStockageLockedError"
        assert self.systemStockageLockedError.isConform == True

    def test_creation(self):
        defaultSystemStockageLockedError = SystemStockageLockedError()
        assert defaultSystemStockageLockedError.id == 0
        assert defaultSystemStockageLockedError.readOnly == True
        assert defaultSystemStockageLockedError.stateName == "readOnly"
        assert defaultSystemStockageLockedError.oldState == "True"
        assert defaultSystemStockageLockedError.newState == "False"
        assert defaultSystemStockageLockedError.targetFolderPath == ""
        assert defaultSystemStockageLockedError.targetFolderName == ""
        assert defaultSystemStockageLockedError.targetFolderSize == -1
        assert defaultSystemStockageLockedError.targetFolderFileCount == -1
        assert defaultSystemStockageLockedError.targetStockageTotalMemory == -1
        assert defaultSystemStockageLockedError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageLockedError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageLockedError.targetComponentName == ""
        assert defaultSystemStockageLockedError.targetComponentType == ""
        assert defaultSystemStockageLockedError.targetSystemId == 0
        assert defaultSystemStockageLockedError.targetId == 0
        assert defaultSystemStockageLockedError.targetClassUuid == ""
        assert defaultSystemStockageLockedError.targetClassName == ""
        assert defaultSystemStockageLockedError.targetClassId == 0
        assert defaultSystemStockageLockedError.targetClassCode == 0
        assert defaultSystemStockageLockedError.eventType == "systemStockageStateError"
        assert defaultSystemStockageLockedError.event == "system stockage locked error"
        assert defaultSystemStockageLockedError.eventCode == 423
        assert defaultSystemStockageLockedError.eventLevel == 2
        assert defaultSystemStockageLockedError.classType == "SystemStockageLockedError"
        assert defaultSystemStockageLockedError.className == "SystemStockageLockedError"
        assert defaultSystemStockageLockedError.isConform == True

        with self.assertRaises(SystemStockageLockedError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(SystemStockageStateError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageLockedError
        with self.assertRaises(FolderLockedError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(FolderStateError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageLockedError
        with self.assertRaises(SystemComponentLockedError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageLockedError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageLockedError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageLockedError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageLockedError
        with self.assertRaises(Error):
            raise defaultSystemStockageLockedError
        with self.assertRaises(Event):
            raise defaultSystemStockageLockedError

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
                SystemStockageLockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageLockedError.to_dict()
        createdSystemStockageLockedError = SystemStockageLockedError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageLockedError, SystemStockageLockedError)
        assert createdSystemStockageLockedError == self.systemStockageLockedError
        assert createdSystemStockageLockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageLockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageLockedError = SystemStockageLockedError.__init_from_json__(self.systemStockageLockedError.to_json())
        assert isinstance(createdSystemStockageLockedError, SystemStockageLockedError)
        assert createdSystemStockageLockedError == self.systemStockageLockedError

        with self.assertRaises(TypeError):
            SystemStockageLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageLockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageLockedError = SystemStockageLockedError.__init_from_bytes__(self.systemStockageLockedError.to_bytes())
        assert isinstance(createdSystemStockageLockedError, SystemStockageLockedError)
        assert createdSystemStockageLockedError == self.systemStockageLockedError

        with self.assertRaises(TypeError):
            SystemStockageLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageLockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageLockedError, attributeName, newValue)
            assert getattr(self.systemStockageLockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageLockedError, attributeName, badValue)
            assert getattr(self.systemStockageLockedError, attributeName) == newValue

            self.systemStockageLockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageLockedError, attributeName, newValue)
            self.systemStockageLockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageLockedError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageLockedError, attributeName)
            setattr(self.systemStockageLockedError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageLockedError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageLockedError.check_attributes_conformity() == False
            assert self.systemStockageLockedError.isConform == False
            assert str(self.systemStockageLockedError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageLockedError, f"_{attributeName}", value)
            assert getattr(self.systemStockageLockedError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageLockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageLockedError.set_target_from_instance(source) == True
        assert self.systemStockageLockedError.targetId == 55
        assert self.systemStockageLockedError.targetClassUuid == source.uuid
        assert self.systemStockageLockedError.targetClassName == source.className
        assert self.systemStockageLockedError.targetClassId == 12
        assert self.systemStockageLockedError.targetClassCode == 0x120
        assert self.systemStockageLockedError.targetComponentName == source.componentName
        assert self.systemStockageLockedError.targetComponentType == source.componentType
        assert self.systemStockageLockedError.targetSystemId == source.systemId
        assert self.systemStockageLockedError.targetFolderPath == source.folderPath
        assert self.systemStockageLockedError.targetFolderName == source.folderName
        assert self.systemStockageLockedError.targetFolderSize == source.folderSize
        assert self.systemStockageLockedError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLockedError.set_target_from_instance(badSource) == False
        assert self.systemStockageLockedError.targetId == 55

        source._componentName = 123
        assert self.systemStockageLockedError.set_target_from_instance(source) == False

        self.systemStockageLockedError.lock()
        assert self.systemStockageLockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageLockedError.set_target_from_component(source) == True
        assert self.systemStockageLockedError.targetId == 55
        assert self.systemStockageLockedError.targetClassUuid == source.uuid
        assert self.systemStockageLockedError.targetClassName == source.className
        assert self.systemStockageLockedError.targetClassId == 12
        assert self.systemStockageLockedError.targetClassCode == 0x120
        assert self.systemStockageLockedError.targetComponentName == source.componentName
        assert self.systemStockageLockedError.targetComponentType == source.componentType
        assert self.systemStockageLockedError.targetSystemId == source.systemId
        assert self.systemStockageLockedError.targetFolderPath == source.folderPath
        assert self.systemStockageLockedError.targetFolderName == source.folderName
        assert self.systemStockageLockedError.targetFolderSize == source.folderSize
        assert self.systemStockageLockedError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLockedError.set_target_from_component(badSource) == False
        assert self.systemStockageLockedError.targetId == 55

        source._componentName = 123
        assert self.systemStockageLockedError.set_target_from_component(source) == False

        self.systemStockageLockedError.lock()
        assert self.systemStockageLockedError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageLockedError.set_target_from_folder(source) == True
        assert self.systemStockageLockedError.targetId == 55
        assert self.systemStockageLockedError.targetClassUuid == source.uuid
        assert self.systemStockageLockedError.targetClassName == source.className
        assert self.systemStockageLockedError.targetClassId == 12
        assert self.systemStockageLockedError.targetClassCode == 0x120
        assert self.systemStockageLockedError.targetComponentName == source.componentName
        assert self.systemStockageLockedError.targetComponentType == source.componentType
        assert self.systemStockageLockedError.targetSystemId == source.systemId
        assert self.systemStockageLockedError.targetFolderPath == source.folderPath
        assert self.systemStockageLockedError.targetFolderName == source.folderName
        assert self.systemStockageLockedError.targetFolderSize == source.folderSize
        assert self.systemStockageLockedError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLockedError.set_target_from_folder(badSource) == False
        assert self.systemStockageLockedError.targetId == 55

        source._componentName = 123
        assert self.systemStockageLockedError.set_target_from_folder(source) == False

        self.systemStockageLockedError.lock()
        assert self.systemStockageLockedError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageLockedError.update({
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
        assert self.systemStockageLockedError.stateName == "isActive"
        assert self.systemStockageLockedError.oldState == "old"
        assert self.systemStockageLockedError.newState == "new"
        assert self.systemStockageLockedError.targetFolderPath == "data/new"
        assert self.systemStockageLockedError.targetFolderName == "new"
        assert self.systemStockageLockedError.targetFolderSize == 200
        assert self.systemStockageLockedError.targetFolderFileCount == 13
        assert self.systemStockageLockedError.targetStockageTotalMemory == 2000
        assert self.systemStockageLockedError.targetStockageAvailableMemory == 100
        assert self.systemStockageLockedError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageLockedError.targetComponentName == "new component"
        assert self.systemStockageLockedError.targetComponentType == "soundCard"
        assert self.systemStockageLockedError.targetSystemId == 8
        assert self.systemStockageLockedError.targetId == 43
        assert self.systemStockageLockedError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageLockedError.targetClassName == "NewTarget"
        assert self.systemStockageLockedError.targetClassId == 11
        assert self.systemStockageLockedError.targetClassCode == 257
        assert self.systemStockageLockedError.description == "updated"

        assert self.systemStockageLockedError.update({"unknownKey": 1}) == False
        assert self.systemStockageLockedError.update("not_a_dict") == False
        assert self.systemStockageLockedError.update({"readOnly": True}) == True
        assert self.systemStockageLockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageLockedError.to_dict()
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
        assert data["checksum"] == self.systemStockageLockedError.checksum
        assert "checksum" not in self.systemStockageLockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageLockedError(readOnly=False)
        assert target.from_dict(self.systemStockageLockedError.to_dict()) == True
        assert target == self.systemStockageLockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageLockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageLockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageLockedError)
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
        assert self.systemStockageLockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageLockedError.uuid == "restored-uuid"
        assert self.systemStockageLockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageLockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageLockedError.checksum
        assert self.systemStockageLockedError.restore_identity({}) == False
        assert self.systemStockageLockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageLockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageLockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageLockedError.clone()
            assert clone.uuid != self.systemStockageLockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageLockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageLockedError = self.build_systemStockageLockedError(readOnly=True)
        assert lockedSystemStockageLockedError.unlock() == True
        assert lockedSystemStockageLockedError.instanceVersion == 2
        assert lockedSystemStockageLockedError.unlock() == False
        assert lockedSystemStockageLockedError.instanceVersion == 2
