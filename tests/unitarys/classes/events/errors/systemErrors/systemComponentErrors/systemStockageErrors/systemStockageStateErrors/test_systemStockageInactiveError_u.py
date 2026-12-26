"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageInactiveError import *

class Test_systemStockageInactiveError_u(unittest.TestCase):
    """
        testing class of the SystemStockageInactiveError

            attribute:
                systemStockageInactiveError: class to test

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

    def build_systemStockageInactiveError(self, readOnly: bool = False):
        return SystemStockageInactiveError(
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
            eventType="systemStockageInactiveError",
            event="system stockage inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageInactiveError",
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
            self.systemStockageInactiveError = self.build_systemStockageInactiveError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageInactiveError, SystemStockageInactiveError)
        assert isinstance(self.systemStockageInactiveError, SystemStockageStateError)
        assert isinstance(self.systemStockageInactiveError, SystemStockageError)
        assert isinstance(self.systemStockageInactiveError, SystemStockageEvent)
        assert isinstance(self.systemStockageInactiveError, FolderInactiveError)
        assert isinstance(self.systemStockageInactiveError, FolderStateError)
        assert isinstance(self.systemStockageInactiveError, FolderError)
        assert isinstance(self.systemStockageInactiveError, FolderEvent)
        assert isinstance(self.systemStockageInactiveError, SystemComponentInactiveError)
        assert isinstance(self.systemStockageInactiveError, SystemComponentStateError)
        assert isinstance(self.systemStockageInactiveError, SystemComponentError)
        assert isinstance(self.systemStockageInactiveError, SystemComponentEvent)
        assert isinstance(self.systemStockageInactiveError, ClassStateError)
        assert isinstance(self.systemStockageInactiveError, ClassStateEvent)
        assert isinstance(self.systemStockageInactiveError, ClassError)
        assert isinstance(self.systemStockageInactiveError, ClassEvent)
        assert isinstance(self.systemStockageInactiveError, Error)
        assert isinstance(self.systemStockageInactiveError, Event)
        assert isinstance(self.systemStockageInactiveError, MainClass)
        assert isinstance(self.systemStockageInactiveError, Exception)

        assert self.systemStockageInactiveError.id == 1
        assert self.systemStockageInactiveError.stateName == "readOnly"
        assert self.systemStockageInactiveError.oldState == "False"
        assert self.systemStockageInactiveError.newState == "True"
        assert self.systemStockageInactiveError.targetFolderPath == "data/disk"
        assert self.systemStockageInactiveError.targetFolderName == "disk"
        assert self.systemStockageInactiveError.targetFolderSize == 100
        assert self.systemStockageInactiveError.targetFolderFileCount == 12
        assert self.systemStockageInactiveError.targetStockageTotalMemory == 1000
        assert self.systemStockageInactiveError.targetStockageAvailableMemory == 750
        assert self.systemStockageInactiveError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageInactiveError.targetComponentName == "test component"
        assert self.systemStockageInactiveError.targetComponentType == "graphicCard"
        assert self.systemStockageInactiveError.targetSystemId == 7
        assert self.systemStockageInactiveError.targetId == 42
        assert self.systemStockageInactiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageInactiveError.targetClassName == "TestTarget"
        assert self.systemStockageInactiveError.targetClassId == 10
        assert self.systemStockageInactiveError.targetClassCode == 256
        assert self.systemStockageInactiveError.eventType == "systemStockageInactiveError"
        assert self.systemStockageInactiveError.event == "system stockage inactive error"
        assert self.systemStockageInactiveError.classType == "SystemStockageInactiveError"
        assert self.systemStockageInactiveError.className == "SystemStockageInactiveError"
        assert self.systemStockageInactiveError.isConform == True

    def test_creation(self):
        defaultSystemStockageInactiveError = SystemStockageInactiveError()
        assert defaultSystemStockageInactiveError.id == 0
        assert defaultSystemStockageInactiveError.readOnly == True
        assert defaultSystemStockageInactiveError.stateName == "isActive"
        assert defaultSystemStockageInactiveError.oldState == "False"
        assert defaultSystemStockageInactiveError.newState == "True"
        assert defaultSystemStockageInactiveError.targetFolderPath == ""
        assert defaultSystemStockageInactiveError.targetFolderName == ""
        assert defaultSystemStockageInactiveError.targetFolderSize == -1
        assert defaultSystemStockageInactiveError.targetFolderFileCount == -1
        assert defaultSystemStockageInactiveError.targetStockageTotalMemory == -1
        assert defaultSystemStockageInactiveError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageInactiveError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageInactiveError.targetComponentName == ""
        assert defaultSystemStockageInactiveError.targetComponentType == ""
        assert defaultSystemStockageInactiveError.targetSystemId == 0
        assert defaultSystemStockageInactiveError.targetId == 0
        assert defaultSystemStockageInactiveError.targetClassUuid == ""
        assert defaultSystemStockageInactiveError.targetClassName == ""
        assert defaultSystemStockageInactiveError.targetClassId == 0
        assert defaultSystemStockageInactiveError.targetClassCode == 0
        assert defaultSystemStockageInactiveError.eventType == "systemStockageStateError"
        assert defaultSystemStockageInactiveError.event == "system stockage inactive error"
        assert defaultSystemStockageInactiveError.eventCode == 409
        assert defaultSystemStockageInactiveError.eventLevel == 2
        assert defaultSystemStockageInactiveError.classType == "SystemStockageInactiveError"
        assert defaultSystemStockageInactiveError.className == "SystemStockageInactiveError"
        assert defaultSystemStockageInactiveError.isConform == True

        with self.assertRaises(SystemStockageInactiveError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(SystemStockageStateError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(FolderInactiveError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(FolderStateError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(SystemComponentInactiveError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(Error):
            raise defaultSystemStockageInactiveError
        with self.assertRaises(Event):
            raise defaultSystemStockageInactiveError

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
                SystemStockageInactiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageInactiveError.to_dict()
        createdSystemStockageInactiveError = SystemStockageInactiveError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageInactiveError, SystemStockageInactiveError)
        assert createdSystemStockageInactiveError == self.systemStockageInactiveError
        assert createdSystemStockageInactiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageInactiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageInactiveError = SystemStockageInactiveError.__init_from_json__(self.systemStockageInactiveError.to_json())
        assert isinstance(createdSystemStockageInactiveError, SystemStockageInactiveError)
        assert createdSystemStockageInactiveError == self.systemStockageInactiveError

        with self.assertRaises(TypeError):
            SystemStockageInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageInactiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageInactiveError = SystemStockageInactiveError.__init_from_bytes__(self.systemStockageInactiveError.to_bytes())
        assert isinstance(createdSystemStockageInactiveError, SystemStockageInactiveError)
        assert createdSystemStockageInactiveError == self.systemStockageInactiveError

        with self.assertRaises(TypeError):
            SystemStockageInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageInactiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageInactiveError, attributeName, newValue)
            assert getattr(self.systemStockageInactiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageInactiveError, attributeName, badValue)
            assert getattr(self.systemStockageInactiveError, attributeName) == newValue

            self.systemStockageInactiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageInactiveError, attributeName, newValue)
            self.systemStockageInactiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageInactiveError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageInactiveError, attributeName)
            setattr(self.systemStockageInactiveError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageInactiveError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageInactiveError.check_attributes_conformity() == False
            assert self.systemStockageInactiveError.isConform == False
            assert str(self.systemStockageInactiveError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageInactiveError, f"_{attributeName}", value)
            assert getattr(self.systemStockageInactiveError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageInactiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageInactiveError.set_target_from_instance(source) == True
        assert self.systemStockageInactiveError.targetId == 55
        assert self.systemStockageInactiveError.targetClassUuid == source.uuid
        assert self.systemStockageInactiveError.targetClassName == source.className
        assert self.systemStockageInactiveError.targetClassId == 12
        assert self.systemStockageInactiveError.targetClassCode == 0x120
        assert self.systemStockageInactiveError.targetComponentName == source.componentName
        assert self.systemStockageInactiveError.targetComponentType == source.componentType
        assert self.systemStockageInactiveError.targetSystemId == source.systemId
        assert self.systemStockageInactiveError.targetFolderPath == source.folderPath
        assert self.systemStockageInactiveError.targetFolderName == source.folderName
        assert self.systemStockageInactiveError.targetFolderSize == source.folderSize
        assert self.systemStockageInactiveError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInactiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInactiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInactiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInactiveError.set_target_from_instance(badSource) == False
        assert self.systemStockageInactiveError.targetId == 55

        source._componentName = 123
        assert self.systemStockageInactiveError.set_target_from_instance(source) == False

        self.systemStockageInactiveError.lock()
        assert self.systemStockageInactiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageInactiveError.set_target_from_component(source) == True
        assert self.systemStockageInactiveError.targetId == 55
        assert self.systemStockageInactiveError.targetClassUuid == source.uuid
        assert self.systemStockageInactiveError.targetClassName == source.className
        assert self.systemStockageInactiveError.targetClassId == 12
        assert self.systemStockageInactiveError.targetClassCode == 0x120
        assert self.systemStockageInactiveError.targetComponentName == source.componentName
        assert self.systemStockageInactiveError.targetComponentType == source.componentType
        assert self.systemStockageInactiveError.targetSystemId == source.systemId
        assert self.systemStockageInactiveError.targetFolderPath == source.folderPath
        assert self.systemStockageInactiveError.targetFolderName == source.folderName
        assert self.systemStockageInactiveError.targetFolderSize == source.folderSize
        assert self.systemStockageInactiveError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInactiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInactiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInactiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInactiveError.set_target_from_component(badSource) == False
        assert self.systemStockageInactiveError.targetId == 55

        source._componentName = 123
        assert self.systemStockageInactiveError.set_target_from_component(source) == False

        self.systemStockageInactiveError.lock()
        assert self.systemStockageInactiveError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageInactiveError.set_target_from_folder(source) == True
        assert self.systemStockageInactiveError.targetId == 55
        assert self.systemStockageInactiveError.targetClassUuid == source.uuid
        assert self.systemStockageInactiveError.targetClassName == source.className
        assert self.systemStockageInactiveError.targetClassId == 12
        assert self.systemStockageInactiveError.targetClassCode == 0x120
        assert self.systemStockageInactiveError.targetComponentName == source.componentName
        assert self.systemStockageInactiveError.targetComponentType == source.componentType
        assert self.systemStockageInactiveError.targetSystemId == source.systemId
        assert self.systemStockageInactiveError.targetFolderPath == source.folderPath
        assert self.systemStockageInactiveError.targetFolderName == source.folderName
        assert self.systemStockageInactiveError.targetFolderSize == source.folderSize
        assert self.systemStockageInactiveError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInactiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInactiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInactiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInactiveError.set_target_from_folder(badSource) == False
        assert self.systemStockageInactiveError.targetId == 55

        source._componentName = 123
        assert self.systemStockageInactiveError.set_target_from_folder(source) == False

        self.systemStockageInactiveError.lock()
        assert self.systemStockageInactiveError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageInactiveError.update({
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
        assert self.systemStockageInactiveError.stateName == "isActive"
        assert self.systemStockageInactiveError.oldState == "old"
        assert self.systemStockageInactiveError.newState == "new"
        assert self.systemStockageInactiveError.targetFolderPath == "data/new"
        assert self.systemStockageInactiveError.targetFolderName == "new"
        assert self.systemStockageInactiveError.targetFolderSize == 200
        assert self.systemStockageInactiveError.targetFolderFileCount == 13
        assert self.systemStockageInactiveError.targetStockageTotalMemory == 2000
        assert self.systemStockageInactiveError.targetStockageAvailableMemory == 100
        assert self.systemStockageInactiveError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageInactiveError.targetComponentName == "new component"
        assert self.systemStockageInactiveError.targetComponentType == "soundCard"
        assert self.systemStockageInactiveError.targetSystemId == 8
        assert self.systemStockageInactiveError.targetId == 43
        assert self.systemStockageInactiveError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageInactiveError.targetClassName == "NewTarget"
        assert self.systemStockageInactiveError.targetClassId == 11
        assert self.systemStockageInactiveError.targetClassCode == 257
        assert self.systemStockageInactiveError.description == "updated"

        assert self.systemStockageInactiveError.update({"unknownKey": 1}) == False
        assert self.systemStockageInactiveError.update("not_a_dict") == False
        assert self.systemStockageInactiveError.update({"readOnly": True}) == True
        assert self.systemStockageInactiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageInactiveError.to_dict()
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
        assert data["checksum"] == self.systemStockageInactiveError.checksum
        assert "checksum" not in self.systemStockageInactiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageInactiveError(readOnly=False)
        assert target.from_dict(self.systemStockageInactiveError.to_dict()) == True
        assert target == self.systemStockageInactiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageInactiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageInactiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageInactiveError)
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
        assert self.systemStockageInactiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageInactiveError.uuid == "restored-uuid"
        assert self.systemStockageInactiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageInactiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageInactiveError.checksum
        assert self.systemStockageInactiveError.restore_identity({}) == False
        assert self.systemStockageInactiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageInactiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageInactiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageInactiveError.clone()
            assert clone.uuid != self.systemStockageInactiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageInactiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageInactiveError = self.build_systemStockageInactiveError(readOnly=True)
        assert lockedSystemStockageInactiveError.unlock() == True
        assert lockedSystemStockageInactiveError.instanceVersion == 2
        assert lockedSystemStockageInactiveError.unlock() == False
        assert lockedSystemStockageInactiveError.instanceVersion == 2
