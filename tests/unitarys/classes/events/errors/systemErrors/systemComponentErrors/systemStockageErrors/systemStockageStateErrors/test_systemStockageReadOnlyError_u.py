"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageReadOnlyError import *

class Test_systemStockageReadOnlyError_u(unittest.TestCase):
    """
        testing class of the SystemStockageReadOnlyError

            attribute:
                systemStockageReadOnlyError: class to test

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

    def build_systemStockageReadOnlyError(self, readOnly: bool = False):
        return SystemStockageReadOnlyError(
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
            eventType="systemStockageReadOnlyError",
            event="system stockage read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageReadOnlyError",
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
            self.systemStockageReadOnlyError = self.build_systemStockageReadOnlyError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageReadOnlyError, SystemStockageReadOnlyError)
        assert isinstance(self.systemStockageReadOnlyError, SystemStockageStateError)
        assert isinstance(self.systemStockageReadOnlyError, SystemStockageError)
        assert isinstance(self.systemStockageReadOnlyError, SystemStockageEvent)
        assert isinstance(self.systemStockageReadOnlyError, FolderReadOnlyError)
        assert isinstance(self.systemStockageReadOnlyError, FolderStateError)
        assert isinstance(self.systemStockageReadOnlyError, FolderError)
        assert isinstance(self.systemStockageReadOnlyError, FolderEvent)
        assert isinstance(self.systemStockageReadOnlyError, SystemComponentReadOnlyError)
        assert isinstance(self.systemStockageReadOnlyError, SystemComponentStateError)
        assert isinstance(self.systemStockageReadOnlyError, SystemComponentError)
        assert isinstance(self.systemStockageReadOnlyError, SystemComponentEvent)
        assert isinstance(self.systemStockageReadOnlyError, ClassStateError)
        assert isinstance(self.systemStockageReadOnlyError, ClassStateEvent)
        assert isinstance(self.systemStockageReadOnlyError, ClassError)
        assert isinstance(self.systemStockageReadOnlyError, ClassEvent)
        assert isinstance(self.systemStockageReadOnlyError, Error)
        assert isinstance(self.systemStockageReadOnlyError, Event)
        assert isinstance(self.systemStockageReadOnlyError, MainClass)
        assert isinstance(self.systemStockageReadOnlyError, Exception)

        assert self.systemStockageReadOnlyError.id == 1
        assert self.systemStockageReadOnlyError.stateName == "readOnly"
        assert self.systemStockageReadOnlyError.oldState == "False"
        assert self.systemStockageReadOnlyError.newState == "True"
        assert self.systemStockageReadOnlyError.targetFolderPath == "data/disk"
        assert self.systemStockageReadOnlyError.targetFolderName == "disk"
        assert self.systemStockageReadOnlyError.targetFolderSize == 100
        assert self.systemStockageReadOnlyError.targetFolderFileCount == 12
        assert self.systemStockageReadOnlyError.targetStockageTotalMemory == 1000
        assert self.systemStockageReadOnlyError.targetStockageAvailableMemory == 750
        assert self.systemStockageReadOnlyError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageReadOnlyError.targetComponentName == "test component"
        assert self.systemStockageReadOnlyError.targetComponentType == "graphicCard"
        assert self.systemStockageReadOnlyError.targetSystemId == 7
        assert self.systemStockageReadOnlyError.targetId == 42
        assert self.systemStockageReadOnlyError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageReadOnlyError.targetClassName == "TestTarget"
        assert self.systemStockageReadOnlyError.targetClassId == 10
        assert self.systemStockageReadOnlyError.targetClassCode == 256
        assert self.systemStockageReadOnlyError.eventType == "systemStockageReadOnlyError"
        assert self.systemStockageReadOnlyError.event == "system stockage read only error"
        assert self.systemStockageReadOnlyError.classType == "SystemStockageReadOnlyError"
        assert self.systemStockageReadOnlyError.className == "SystemStockageReadOnlyError"
        assert self.systemStockageReadOnlyError.isConform == True

    def test_creation(self):
        defaultSystemStockageReadOnlyError = SystemStockageReadOnlyError()
        assert defaultSystemStockageReadOnlyError.id == 0
        assert defaultSystemStockageReadOnlyError.readOnly == True
        assert defaultSystemStockageReadOnlyError.stateName == "readOnly"
        assert defaultSystemStockageReadOnlyError.oldState == "True"
        assert defaultSystemStockageReadOnlyError.newState == "False"
        assert defaultSystemStockageReadOnlyError.targetFolderPath == ""
        assert defaultSystemStockageReadOnlyError.targetFolderName == ""
        assert defaultSystemStockageReadOnlyError.targetFolderSize == -1
        assert defaultSystemStockageReadOnlyError.targetFolderFileCount == -1
        assert defaultSystemStockageReadOnlyError.targetStockageTotalMemory == -1
        assert defaultSystemStockageReadOnlyError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageReadOnlyError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageReadOnlyError.targetComponentName == ""
        assert defaultSystemStockageReadOnlyError.targetComponentType == ""
        assert defaultSystemStockageReadOnlyError.targetSystemId == 0
        assert defaultSystemStockageReadOnlyError.targetId == 0
        assert defaultSystemStockageReadOnlyError.targetClassUuid == ""
        assert defaultSystemStockageReadOnlyError.targetClassName == ""
        assert defaultSystemStockageReadOnlyError.targetClassId == 0
        assert defaultSystemStockageReadOnlyError.targetClassCode == 0
        assert defaultSystemStockageReadOnlyError.eventType == "systemStockageStateError"
        assert defaultSystemStockageReadOnlyError.event == "system stockage read only error"
        assert defaultSystemStockageReadOnlyError.eventCode == 403
        assert defaultSystemStockageReadOnlyError.eventLevel == 2
        assert defaultSystemStockageReadOnlyError.classType == "SystemStockageReadOnlyError"
        assert defaultSystemStockageReadOnlyError.className == "SystemStockageReadOnlyError"
        assert defaultSystemStockageReadOnlyError.isConform == True

        with self.assertRaises(SystemStockageReadOnlyError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(SystemStockageStateError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(FolderReadOnlyError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(FolderStateError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(SystemComponentReadOnlyError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(Error):
            raise defaultSystemStockageReadOnlyError
        with self.assertRaises(Event):
            raise defaultSystemStockageReadOnlyError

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
                SystemStockageReadOnlyError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageReadOnlyError.to_dict()
        createdSystemStockageReadOnlyError = SystemStockageReadOnlyError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageReadOnlyError, SystemStockageReadOnlyError)
        assert createdSystemStockageReadOnlyError == self.systemStockageReadOnlyError
        assert createdSystemStockageReadOnlyError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageReadOnlyError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageReadOnlyError = SystemStockageReadOnlyError.__init_from_json__(self.systemStockageReadOnlyError.to_json())
        assert isinstance(createdSystemStockageReadOnlyError, SystemStockageReadOnlyError)
        assert createdSystemStockageReadOnlyError == self.systemStockageReadOnlyError

        with self.assertRaises(TypeError):
            SystemStockageReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageReadOnlyError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageReadOnlyError = SystemStockageReadOnlyError.__init_from_bytes__(self.systemStockageReadOnlyError.to_bytes())
        assert isinstance(createdSystemStockageReadOnlyError, SystemStockageReadOnlyError)
        assert createdSystemStockageReadOnlyError == self.systemStockageReadOnlyError

        with self.assertRaises(TypeError):
            SystemStockageReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageReadOnlyError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageReadOnlyError, attributeName, newValue)
            assert getattr(self.systemStockageReadOnlyError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageReadOnlyError, attributeName, badValue)
            assert getattr(self.systemStockageReadOnlyError, attributeName) == newValue

            self.systemStockageReadOnlyError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageReadOnlyError, attributeName, newValue)
            self.systemStockageReadOnlyError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageReadOnlyError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageReadOnlyError, attributeName)
            setattr(self.systemStockageReadOnlyError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageReadOnlyError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageReadOnlyError.check_attributes_conformity() == False
            assert self.systemStockageReadOnlyError.isConform == False
            assert str(self.systemStockageReadOnlyError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageReadOnlyError, f"_{attributeName}", value)
            assert getattr(self.systemStockageReadOnlyError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageReadOnlyError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageReadOnlyError.set_target_from_instance(source) == True
        assert self.systemStockageReadOnlyError.targetId == 55
        assert self.systemStockageReadOnlyError.targetClassUuid == source.uuid
        assert self.systemStockageReadOnlyError.targetClassName == source.className
        assert self.systemStockageReadOnlyError.targetClassId == 12
        assert self.systemStockageReadOnlyError.targetClassCode == 0x120
        assert self.systemStockageReadOnlyError.targetComponentName == source.componentName
        assert self.systemStockageReadOnlyError.targetComponentType == source.componentType
        assert self.systemStockageReadOnlyError.targetSystemId == source.systemId
        assert self.systemStockageReadOnlyError.targetFolderPath == source.folderPath
        assert self.systemStockageReadOnlyError.targetFolderName == source.folderName
        assert self.systemStockageReadOnlyError.targetFolderSize == source.folderSize
        assert self.systemStockageReadOnlyError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageReadOnlyError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageReadOnlyError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageReadOnlyError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageReadOnlyError.set_target_from_instance(badSource) == False
        assert self.systemStockageReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.systemStockageReadOnlyError.set_target_from_instance(source) == False

        self.systemStockageReadOnlyError.lock()
        assert self.systemStockageReadOnlyError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageReadOnlyError.set_target_from_component(source) == True
        assert self.systemStockageReadOnlyError.targetId == 55
        assert self.systemStockageReadOnlyError.targetClassUuid == source.uuid
        assert self.systemStockageReadOnlyError.targetClassName == source.className
        assert self.systemStockageReadOnlyError.targetClassId == 12
        assert self.systemStockageReadOnlyError.targetClassCode == 0x120
        assert self.systemStockageReadOnlyError.targetComponentName == source.componentName
        assert self.systemStockageReadOnlyError.targetComponentType == source.componentType
        assert self.systemStockageReadOnlyError.targetSystemId == source.systemId
        assert self.systemStockageReadOnlyError.targetFolderPath == source.folderPath
        assert self.systemStockageReadOnlyError.targetFolderName == source.folderName
        assert self.systemStockageReadOnlyError.targetFolderSize == source.folderSize
        assert self.systemStockageReadOnlyError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageReadOnlyError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageReadOnlyError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageReadOnlyError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageReadOnlyError.set_target_from_component(badSource) == False
        assert self.systemStockageReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.systemStockageReadOnlyError.set_target_from_component(source) == False

        self.systemStockageReadOnlyError.lock()
        assert self.systemStockageReadOnlyError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageReadOnlyError.set_target_from_folder(source) == True
        assert self.systemStockageReadOnlyError.targetId == 55
        assert self.systemStockageReadOnlyError.targetClassUuid == source.uuid
        assert self.systemStockageReadOnlyError.targetClassName == source.className
        assert self.systemStockageReadOnlyError.targetClassId == 12
        assert self.systemStockageReadOnlyError.targetClassCode == 0x120
        assert self.systemStockageReadOnlyError.targetComponentName == source.componentName
        assert self.systemStockageReadOnlyError.targetComponentType == source.componentType
        assert self.systemStockageReadOnlyError.targetSystemId == source.systemId
        assert self.systemStockageReadOnlyError.targetFolderPath == source.folderPath
        assert self.systemStockageReadOnlyError.targetFolderName == source.folderName
        assert self.systemStockageReadOnlyError.targetFolderSize == source.folderSize
        assert self.systemStockageReadOnlyError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageReadOnlyError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageReadOnlyError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageReadOnlyError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageReadOnlyError.set_target_from_folder(badSource) == False
        assert self.systemStockageReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.systemStockageReadOnlyError.set_target_from_folder(source) == False

        self.systemStockageReadOnlyError.lock()
        assert self.systemStockageReadOnlyError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageReadOnlyError.update({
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
        assert self.systemStockageReadOnlyError.stateName == "isActive"
        assert self.systemStockageReadOnlyError.oldState == "old"
        assert self.systemStockageReadOnlyError.newState == "new"
        assert self.systemStockageReadOnlyError.targetFolderPath == "data/new"
        assert self.systemStockageReadOnlyError.targetFolderName == "new"
        assert self.systemStockageReadOnlyError.targetFolderSize == 200
        assert self.systemStockageReadOnlyError.targetFolderFileCount == 13
        assert self.systemStockageReadOnlyError.targetStockageTotalMemory == 2000
        assert self.systemStockageReadOnlyError.targetStockageAvailableMemory == 100
        assert self.systemStockageReadOnlyError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageReadOnlyError.targetComponentName == "new component"
        assert self.systemStockageReadOnlyError.targetComponentType == "soundCard"
        assert self.systemStockageReadOnlyError.targetSystemId == 8
        assert self.systemStockageReadOnlyError.targetId == 43
        assert self.systemStockageReadOnlyError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageReadOnlyError.targetClassName == "NewTarget"
        assert self.systemStockageReadOnlyError.targetClassId == 11
        assert self.systemStockageReadOnlyError.targetClassCode == 257
        assert self.systemStockageReadOnlyError.description == "updated"

        assert self.systemStockageReadOnlyError.update({"unknownKey": 1}) == False
        assert self.systemStockageReadOnlyError.update("not_a_dict") == False
        assert self.systemStockageReadOnlyError.update({"readOnly": True}) == True
        assert self.systemStockageReadOnlyError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageReadOnlyError.to_dict()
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
        assert data["checksum"] == self.systemStockageReadOnlyError.checksum
        assert "checksum" not in self.systemStockageReadOnlyError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageReadOnlyError(readOnly=False)
        assert target.from_dict(self.systemStockageReadOnlyError.to_dict()) == True
        assert target == self.systemStockageReadOnlyError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageReadOnlyError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageReadOnlyError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageReadOnlyError)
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
        assert self.systemStockageReadOnlyError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageReadOnlyError.uuid == "restored-uuid"
        assert self.systemStockageReadOnlyError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageReadOnlyError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageReadOnlyError.checksum
        assert self.systemStockageReadOnlyError.restore_identity({}) == False
        assert self.systemStockageReadOnlyError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageReadOnlyError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageReadOnlyError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageReadOnlyError.clone()
            assert clone.uuid != self.systemStockageReadOnlyError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageReadOnlyError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageReadOnlyError = self.build_systemStockageReadOnlyError(readOnly=True)
        assert lockedSystemStockageReadOnlyError.unlock() == True
        assert lockedSystemStockageReadOnlyError.instanceVersion == 2
        assert lockedSystemStockageReadOnlyError.unlock() == False
        assert lockedSystemStockageReadOnlyError.instanceVersion == 2
