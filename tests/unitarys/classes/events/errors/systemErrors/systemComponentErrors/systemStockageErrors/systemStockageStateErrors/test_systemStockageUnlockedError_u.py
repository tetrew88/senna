"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageUnlockedError import *

class Test_systemStockageUnlockedError_u(unittest.TestCase):
    """
        testing class of the SystemStockageUnlockedError

            attribute:
                systemStockageUnlockedError: class to test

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

    def build_systemStockageUnlockedError(self, readOnly: bool = False):
        return SystemStockageUnlockedError(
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
            eventType="systemStockageUnlockedError",
            event="system stockage unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageUnlockedError",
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
            self.systemStockageUnlockedError = self.build_systemStockageUnlockedError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageUnlockedError, SystemStockageUnlockedError)
        assert isinstance(self.systemStockageUnlockedError, SystemStockageStateError)
        assert isinstance(self.systemStockageUnlockedError, SystemStockageError)
        assert isinstance(self.systemStockageUnlockedError, SystemStockageEvent)
        assert isinstance(self.systemStockageUnlockedError, FolderUnlockedError)
        assert isinstance(self.systemStockageUnlockedError, FolderStateError)
        assert isinstance(self.systemStockageUnlockedError, FolderError)
        assert isinstance(self.systemStockageUnlockedError, FolderEvent)
        assert isinstance(self.systemStockageUnlockedError, SystemComponentUnlockedError)
        assert isinstance(self.systemStockageUnlockedError, SystemComponentStateError)
        assert isinstance(self.systemStockageUnlockedError, SystemComponentError)
        assert isinstance(self.systemStockageUnlockedError, SystemComponentEvent)
        assert isinstance(self.systemStockageUnlockedError, ClassStateError)
        assert isinstance(self.systemStockageUnlockedError, ClassStateEvent)
        assert isinstance(self.systemStockageUnlockedError, ClassError)
        assert isinstance(self.systemStockageUnlockedError, ClassEvent)
        assert isinstance(self.systemStockageUnlockedError, Error)
        assert isinstance(self.systemStockageUnlockedError, Event)
        assert isinstance(self.systemStockageUnlockedError, MainClass)
        assert isinstance(self.systemStockageUnlockedError, Exception)

        assert self.systemStockageUnlockedError.id == 1
        assert self.systemStockageUnlockedError.stateName == "readOnly"
        assert self.systemStockageUnlockedError.oldState == "False"
        assert self.systemStockageUnlockedError.newState == "True"
        assert self.systemStockageUnlockedError.targetFolderPath == "data/disk"
        assert self.systemStockageUnlockedError.targetFolderName == "disk"
        assert self.systemStockageUnlockedError.targetFolderSize == 100
        assert self.systemStockageUnlockedError.targetFolderFileCount == 12
        assert self.systemStockageUnlockedError.targetStockageTotalMemory == 1000
        assert self.systemStockageUnlockedError.targetStockageAvailableMemory == 750
        assert self.systemStockageUnlockedError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageUnlockedError.targetComponentName == "test component"
        assert self.systemStockageUnlockedError.targetComponentType == "graphicCard"
        assert self.systemStockageUnlockedError.targetSystemId == 7
        assert self.systemStockageUnlockedError.targetId == 42
        assert self.systemStockageUnlockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageUnlockedError.targetClassName == "TestTarget"
        assert self.systemStockageUnlockedError.targetClassId == 10
        assert self.systemStockageUnlockedError.targetClassCode == 256
        assert self.systemStockageUnlockedError.eventType == "systemStockageUnlockedError"
        assert self.systemStockageUnlockedError.event == "system stockage unlocked error"
        assert self.systemStockageUnlockedError.classType == "SystemStockageUnlockedError"
        assert self.systemStockageUnlockedError.className == "SystemStockageUnlockedError"
        assert self.systemStockageUnlockedError.isConform == True

    def test_creation(self):
        defaultSystemStockageUnlockedError = SystemStockageUnlockedError()
        assert defaultSystemStockageUnlockedError.id == 0
        assert defaultSystemStockageUnlockedError.readOnly == True
        assert defaultSystemStockageUnlockedError.stateName == "readOnly"
        assert defaultSystemStockageUnlockedError.oldState == "False"
        assert defaultSystemStockageUnlockedError.newState == "True"
        assert defaultSystemStockageUnlockedError.targetFolderPath == ""
        assert defaultSystemStockageUnlockedError.targetFolderName == ""
        assert defaultSystemStockageUnlockedError.targetFolderSize == -1
        assert defaultSystemStockageUnlockedError.targetFolderFileCount == -1
        assert defaultSystemStockageUnlockedError.targetStockageTotalMemory == -1
        assert defaultSystemStockageUnlockedError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageUnlockedError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageUnlockedError.targetComponentName == ""
        assert defaultSystemStockageUnlockedError.targetComponentType == ""
        assert defaultSystemStockageUnlockedError.targetSystemId == 0
        assert defaultSystemStockageUnlockedError.targetId == 0
        assert defaultSystemStockageUnlockedError.targetClassUuid == ""
        assert defaultSystemStockageUnlockedError.targetClassName == ""
        assert defaultSystemStockageUnlockedError.targetClassId == 0
        assert defaultSystemStockageUnlockedError.targetClassCode == 0
        assert defaultSystemStockageUnlockedError.eventType == "systemStockageStateError"
        assert defaultSystemStockageUnlockedError.event == "system stockage unlocked error"
        assert defaultSystemStockageUnlockedError.eventCode == 409
        assert defaultSystemStockageUnlockedError.eventLevel == 2
        assert defaultSystemStockageUnlockedError.classType == "SystemStockageUnlockedError"
        assert defaultSystemStockageUnlockedError.className == "SystemStockageUnlockedError"
        assert defaultSystemStockageUnlockedError.isConform == True

        with self.assertRaises(SystemStockageUnlockedError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(SystemStockageStateError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(FolderUnlockedError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(FolderStateError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(SystemComponentUnlockedError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(Error):
            raise defaultSystemStockageUnlockedError
        with self.assertRaises(Event):
            raise defaultSystemStockageUnlockedError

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
                SystemStockageUnlockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageUnlockedError.to_dict()
        createdSystemStockageUnlockedError = SystemStockageUnlockedError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageUnlockedError, SystemStockageUnlockedError)
        assert createdSystemStockageUnlockedError == self.systemStockageUnlockedError
        assert createdSystemStockageUnlockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnlockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageUnlockedError = SystemStockageUnlockedError.__init_from_json__(self.systemStockageUnlockedError.to_json())
        assert isinstance(createdSystemStockageUnlockedError, SystemStockageUnlockedError)
        assert createdSystemStockageUnlockedError == self.systemStockageUnlockedError

        with self.assertRaises(TypeError):
            SystemStockageUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnlockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageUnlockedError = SystemStockageUnlockedError.__init_from_bytes__(self.systemStockageUnlockedError.to_bytes())
        assert isinstance(createdSystemStockageUnlockedError, SystemStockageUnlockedError)
        assert createdSystemStockageUnlockedError == self.systemStockageUnlockedError

        with self.assertRaises(TypeError):
            SystemStockageUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnlockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageUnlockedError, attributeName, newValue)
            assert getattr(self.systemStockageUnlockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageUnlockedError, attributeName, badValue)
            assert getattr(self.systemStockageUnlockedError, attributeName) == newValue

            self.systemStockageUnlockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageUnlockedError, attributeName, newValue)
            self.systemStockageUnlockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageUnlockedError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageUnlockedError, attributeName)
            setattr(self.systemStockageUnlockedError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageUnlockedError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageUnlockedError.check_attributes_conformity() == False
            assert self.systemStockageUnlockedError.isConform == False
            assert str(self.systemStockageUnlockedError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageUnlockedError, f"_{attributeName}", value)
            assert getattr(self.systemStockageUnlockedError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageUnlockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageUnlockedError.set_target_from_instance(source) == True
        assert self.systemStockageUnlockedError.targetId == 55
        assert self.systemStockageUnlockedError.targetClassUuid == source.uuid
        assert self.systemStockageUnlockedError.targetClassName == source.className
        assert self.systemStockageUnlockedError.targetClassId == 12
        assert self.systemStockageUnlockedError.targetClassCode == 0x120
        assert self.systemStockageUnlockedError.targetComponentName == source.componentName
        assert self.systemStockageUnlockedError.targetComponentType == source.componentType
        assert self.systemStockageUnlockedError.targetSystemId == source.systemId
        assert self.systemStockageUnlockedError.targetFolderPath == source.folderPath
        assert self.systemStockageUnlockedError.targetFolderName == source.folderName
        assert self.systemStockageUnlockedError.targetFolderSize == source.folderSize
        assert self.systemStockageUnlockedError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnlockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnlockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnlockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnlockedError.set_target_from_instance(badSource) == False
        assert self.systemStockageUnlockedError.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnlockedError.set_target_from_instance(source) == False

        self.systemStockageUnlockedError.lock()
        assert self.systemStockageUnlockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageUnlockedError.set_target_from_component(source) == True
        assert self.systemStockageUnlockedError.targetId == 55
        assert self.systemStockageUnlockedError.targetClassUuid == source.uuid
        assert self.systemStockageUnlockedError.targetClassName == source.className
        assert self.systemStockageUnlockedError.targetClassId == 12
        assert self.systemStockageUnlockedError.targetClassCode == 0x120
        assert self.systemStockageUnlockedError.targetComponentName == source.componentName
        assert self.systemStockageUnlockedError.targetComponentType == source.componentType
        assert self.systemStockageUnlockedError.targetSystemId == source.systemId
        assert self.systemStockageUnlockedError.targetFolderPath == source.folderPath
        assert self.systemStockageUnlockedError.targetFolderName == source.folderName
        assert self.systemStockageUnlockedError.targetFolderSize == source.folderSize
        assert self.systemStockageUnlockedError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnlockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnlockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnlockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnlockedError.set_target_from_component(badSource) == False
        assert self.systemStockageUnlockedError.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnlockedError.set_target_from_component(source) == False

        self.systemStockageUnlockedError.lock()
        assert self.systemStockageUnlockedError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageUnlockedError.set_target_from_folder(source) == True
        assert self.systemStockageUnlockedError.targetId == 55
        assert self.systemStockageUnlockedError.targetClassUuid == source.uuid
        assert self.systemStockageUnlockedError.targetClassName == source.className
        assert self.systemStockageUnlockedError.targetClassId == 12
        assert self.systemStockageUnlockedError.targetClassCode == 0x120
        assert self.systemStockageUnlockedError.targetComponentName == source.componentName
        assert self.systemStockageUnlockedError.targetComponentType == source.componentType
        assert self.systemStockageUnlockedError.targetSystemId == source.systemId
        assert self.systemStockageUnlockedError.targetFolderPath == source.folderPath
        assert self.systemStockageUnlockedError.targetFolderName == source.folderName
        assert self.systemStockageUnlockedError.targetFolderSize == source.folderSize
        assert self.systemStockageUnlockedError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnlockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnlockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnlockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnlockedError.set_target_from_folder(badSource) == False
        assert self.systemStockageUnlockedError.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnlockedError.set_target_from_folder(source) == False

        self.systemStockageUnlockedError.lock()
        assert self.systemStockageUnlockedError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageUnlockedError.update({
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
        assert self.systemStockageUnlockedError.stateName == "isActive"
        assert self.systemStockageUnlockedError.oldState == "old"
        assert self.systemStockageUnlockedError.newState == "new"
        assert self.systemStockageUnlockedError.targetFolderPath == "data/new"
        assert self.systemStockageUnlockedError.targetFolderName == "new"
        assert self.systemStockageUnlockedError.targetFolderSize == 200
        assert self.systemStockageUnlockedError.targetFolderFileCount == 13
        assert self.systemStockageUnlockedError.targetStockageTotalMemory == 2000
        assert self.systemStockageUnlockedError.targetStockageAvailableMemory == 100
        assert self.systemStockageUnlockedError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageUnlockedError.targetComponentName == "new component"
        assert self.systemStockageUnlockedError.targetComponentType == "soundCard"
        assert self.systemStockageUnlockedError.targetSystemId == 8
        assert self.systemStockageUnlockedError.targetId == 43
        assert self.systemStockageUnlockedError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageUnlockedError.targetClassName == "NewTarget"
        assert self.systemStockageUnlockedError.targetClassId == 11
        assert self.systemStockageUnlockedError.targetClassCode == 257
        assert self.systemStockageUnlockedError.description == "updated"

        assert self.systemStockageUnlockedError.update({"unknownKey": 1}) == False
        assert self.systemStockageUnlockedError.update("not_a_dict") == False
        assert self.systemStockageUnlockedError.update({"readOnly": True}) == True
        assert self.systemStockageUnlockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageUnlockedError.to_dict()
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
        assert data["checksum"] == self.systemStockageUnlockedError.checksum
        assert "checksum" not in self.systemStockageUnlockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageUnlockedError(readOnly=False)
        assert target.from_dict(self.systemStockageUnlockedError.to_dict()) == True
        assert target == self.systemStockageUnlockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageUnlockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageUnlockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageUnlockedError)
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
        assert self.systemStockageUnlockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageUnlockedError.uuid == "restored-uuid"
        assert self.systemStockageUnlockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageUnlockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageUnlockedError.checksum
        assert self.systemStockageUnlockedError.restore_identity({}) == False
        assert self.systemStockageUnlockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageUnlockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageUnlockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageUnlockedError.clone()
            assert clone.uuid != self.systemStockageUnlockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageUnlockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageUnlockedError = self.build_systemStockageUnlockedError(readOnly=True)
        assert lockedSystemStockageUnlockedError.unlock() == True
        assert lockedSystemStockageUnlockedError.instanceVersion == 2
        assert lockedSystemStockageUnlockedError.unlock() == False
        assert lockedSystemStockageUnlockedError.instanceVersion == 2
