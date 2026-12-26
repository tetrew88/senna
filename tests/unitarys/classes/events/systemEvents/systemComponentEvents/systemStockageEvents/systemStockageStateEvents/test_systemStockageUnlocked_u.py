"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUnlocked import *

class Test_systemStockageUnlocked_u(unittest.TestCase):
    """
        testing class of the SystemStockageUnlocked

            attribute:
                systemStockageUnlocked: class to test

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

    def build_systemStockageUnlocked(self, readOnly: bool = False):
        return SystemStockageUnlocked(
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
            eventType="systemStockageUnlocked",
            event="system stockage unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageUnlocked",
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
            self.systemStockageUnlocked = self.build_systemStockageUnlocked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageUnlocked, SystemStockageUnlocked)
        assert isinstance(self.systemStockageUnlocked, SystemStockageStateChanged)
        assert isinstance(self.systemStockageUnlocked, SystemStockageStateEvent)
        assert isinstance(self.systemStockageUnlocked, SystemStockageEvent)
        assert isinstance(self.systemStockageUnlocked, FolderUnlocked)
        assert isinstance(self.systemStockageUnlocked, FolderStateChanged)
        assert isinstance(self.systemStockageUnlocked, FolderStateEvent)
        assert isinstance(self.systemStockageUnlocked, FolderEvent)
        assert isinstance(self.systemStockageUnlocked, SystemComponentUnlocked)
        assert isinstance(self.systemStockageUnlocked, SystemComponentStateChanged)
        assert isinstance(self.systemStockageUnlocked, SystemComponentStateEvent)
        assert isinstance(self.systemStockageUnlocked, SystemComponentEvent)
        assert isinstance(self.systemStockageUnlocked, ClassStateEvent)
        assert isinstance(self.systemStockageUnlocked, ClassEvent)
        assert isinstance(self.systemStockageUnlocked, Event)
        assert isinstance(self.systemStockageUnlocked, MainClass)
        assert isinstance(self.systemStockageUnlocked, Exception)

        assert self.systemStockageUnlocked.id == 1
        assert self.systemStockageUnlocked.stateName == "readOnly"
        assert self.systemStockageUnlocked.oldState == "False"
        assert self.systemStockageUnlocked.newState == "True"
        assert self.systemStockageUnlocked.targetFolderPath == "data/disk"
        assert self.systemStockageUnlocked.targetFolderName == "disk"
        assert self.systemStockageUnlocked.targetFolderSize == 100
        assert self.systemStockageUnlocked.targetFolderFileCount == 12
        assert self.systemStockageUnlocked.targetStockageTotalMemory == 1000
        assert self.systemStockageUnlocked.targetStockageAvailableMemory == 750
        assert self.systemStockageUnlocked.targetStockageUsagePercentage == 25.0
        assert self.systemStockageUnlocked.targetComponentName == "test component"
        assert self.systemStockageUnlocked.targetComponentType == "graphicCard"
        assert self.systemStockageUnlocked.targetSystemId == 7
        assert self.systemStockageUnlocked.targetId == 42
        assert self.systemStockageUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageUnlocked.targetClassName == "TestTarget"
        assert self.systemStockageUnlocked.targetClassId == 10
        assert self.systemStockageUnlocked.targetClassCode == 256
        assert self.systemStockageUnlocked.eventType == "systemStockageUnlocked"
        assert self.systemStockageUnlocked.event == "system stockage unlocked"
        assert self.systemStockageUnlocked.classType == "SystemStockageUnlocked"
        assert self.systemStockageUnlocked.className == "SystemStockageUnlocked"
        assert self.systemStockageUnlocked.isConform == True

    def test_creation(self):
        defaultSystemStockageUnlocked = SystemStockageUnlocked()
        assert defaultSystemStockageUnlocked.id == 0
        assert defaultSystemStockageUnlocked.readOnly == True
        assert defaultSystemStockageUnlocked.stateName == "readOnly"
        assert defaultSystemStockageUnlocked.oldState == "True"
        assert defaultSystemStockageUnlocked.newState == "False"
        assert defaultSystemStockageUnlocked.targetFolderPath == ""
        assert defaultSystemStockageUnlocked.targetFolderName == ""
        assert defaultSystemStockageUnlocked.targetFolderSize == -1
        assert defaultSystemStockageUnlocked.targetFolderFileCount == -1
        assert defaultSystemStockageUnlocked.targetStockageTotalMemory == -1
        assert defaultSystemStockageUnlocked.targetStockageAvailableMemory == -1
        assert defaultSystemStockageUnlocked.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageUnlocked.targetComponentName == ""
        assert defaultSystemStockageUnlocked.targetComponentType == ""
        assert defaultSystemStockageUnlocked.targetSystemId == 0
        assert defaultSystemStockageUnlocked.targetId == 0
        assert defaultSystemStockageUnlocked.targetClassUuid == ""
        assert defaultSystemStockageUnlocked.targetClassName == ""
        assert defaultSystemStockageUnlocked.targetClassId == 0
        assert defaultSystemStockageUnlocked.targetClassCode == 0
        assert defaultSystemStockageUnlocked.eventType == "systemStockageStateEvent"
        assert defaultSystemStockageUnlocked.event == "system stockage unlocked"
        assert defaultSystemStockageUnlocked.eventCode == 0
        assert defaultSystemStockageUnlocked.eventLevel == 0
        assert defaultSystemStockageUnlocked.classType == "SystemStockageUnlocked"
        assert defaultSystemStockageUnlocked.className == "SystemStockageUnlocked"
        assert defaultSystemStockageUnlocked.isConform == True

        with self.assertRaises(SystemStockageUnlocked):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(FolderUnlocked):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(FolderStateChanged):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(FolderStateEvent):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(SystemComponentUnlocked):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageUnlocked
        with self.assertRaises(Event):
            raise defaultSystemStockageUnlocked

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
                SystemStockageUnlocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageUnlocked.to_dict()
        createdSystemStockageUnlocked = SystemStockageUnlocked.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageUnlocked, SystemStockageUnlocked)
        assert createdSystemStockageUnlocked == self.systemStockageUnlocked
        assert createdSystemStockageUnlocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnlocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageUnlocked = SystemStockageUnlocked.__init_from_json__(self.systemStockageUnlocked.to_json())
        assert isinstance(createdSystemStockageUnlocked, SystemStockageUnlocked)
        assert createdSystemStockageUnlocked == self.systemStockageUnlocked

        with self.assertRaises(TypeError):
            SystemStockageUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnlocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageUnlocked = SystemStockageUnlocked.__init_from_bytes__(self.systemStockageUnlocked.to_bytes())
        assert isinstance(createdSystemStockageUnlocked, SystemStockageUnlocked)
        assert createdSystemStockageUnlocked == self.systemStockageUnlocked

        with self.assertRaises(TypeError):
            SystemStockageUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnlocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageUnlocked, attributeName, newValue)
            assert getattr(self.systemStockageUnlocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageUnlocked, attributeName, badValue)
            assert getattr(self.systemStockageUnlocked, attributeName) == newValue

            self.systemStockageUnlocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageUnlocked, attributeName, newValue)
            self.systemStockageUnlocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageUnlocked.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageUnlocked, attributeName)
            setattr(self.systemStockageUnlocked, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageUnlocked, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageUnlocked.check_attributes_conformity() == False
            assert self.systemStockageUnlocked.isConform == False
            assert str(self.systemStockageUnlocked) == NOT_CONFORM_TEXT

            setattr(self.systemStockageUnlocked, f"_{attributeName}", value)
            assert getattr(self.systemStockageUnlocked, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageUnlocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageUnlocked.set_target_from_instance(source) == True
        assert self.systemStockageUnlocked.targetId == 55
        assert self.systemStockageUnlocked.targetClassUuid == source.uuid
        assert self.systemStockageUnlocked.targetClassName == source.className
        assert self.systemStockageUnlocked.targetClassId == 12
        assert self.systemStockageUnlocked.targetClassCode == 0x120
        assert self.systemStockageUnlocked.targetComponentName == source.componentName
        assert self.systemStockageUnlocked.targetComponentType == source.componentType
        assert self.systemStockageUnlocked.targetSystemId == source.systemId
        assert self.systemStockageUnlocked.targetFolderPath == source.folderPath
        assert self.systemStockageUnlocked.targetFolderName == source.folderName
        assert self.systemStockageUnlocked.targetFolderSize == source.folderSize
        assert self.systemStockageUnlocked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnlocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnlocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnlocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnlocked.set_target_from_instance(badSource) == False
        assert self.systemStockageUnlocked.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnlocked.set_target_from_instance(source) == False

        self.systemStockageUnlocked.lock()
        assert self.systemStockageUnlocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageUnlocked.set_target_from_component(source) == True
        assert self.systemStockageUnlocked.targetId == 55
        assert self.systemStockageUnlocked.targetClassUuid == source.uuid
        assert self.systemStockageUnlocked.targetClassName == source.className
        assert self.systemStockageUnlocked.targetClassId == 12
        assert self.systemStockageUnlocked.targetClassCode == 0x120
        assert self.systemStockageUnlocked.targetComponentName == source.componentName
        assert self.systemStockageUnlocked.targetComponentType == source.componentType
        assert self.systemStockageUnlocked.targetSystemId == source.systemId
        assert self.systemStockageUnlocked.targetFolderPath == source.folderPath
        assert self.systemStockageUnlocked.targetFolderName == source.folderName
        assert self.systemStockageUnlocked.targetFolderSize == source.folderSize
        assert self.systemStockageUnlocked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnlocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnlocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnlocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnlocked.set_target_from_component(badSource) == False
        assert self.systemStockageUnlocked.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnlocked.set_target_from_component(source) == False

        self.systemStockageUnlocked.lock()
        assert self.systemStockageUnlocked.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageUnlocked.set_target_from_folder(source) == True
        assert self.systemStockageUnlocked.targetId == 55
        assert self.systemStockageUnlocked.targetClassUuid == source.uuid
        assert self.systemStockageUnlocked.targetClassName == source.className
        assert self.systemStockageUnlocked.targetClassId == 12
        assert self.systemStockageUnlocked.targetClassCode == 0x120
        assert self.systemStockageUnlocked.targetComponentName == source.componentName
        assert self.systemStockageUnlocked.targetComponentType == source.componentType
        assert self.systemStockageUnlocked.targetSystemId == source.systemId
        assert self.systemStockageUnlocked.targetFolderPath == source.folderPath
        assert self.systemStockageUnlocked.targetFolderName == source.folderName
        assert self.systemStockageUnlocked.targetFolderSize == source.folderSize
        assert self.systemStockageUnlocked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnlocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnlocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnlocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnlocked.set_target_from_folder(badSource) == False
        assert self.systemStockageUnlocked.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnlocked.set_target_from_folder(source) == False

        self.systemStockageUnlocked.lock()
        assert self.systemStockageUnlocked.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageUnlocked.update({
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
        assert self.systemStockageUnlocked.stateName == "isActive"
        assert self.systemStockageUnlocked.oldState == "old"
        assert self.systemStockageUnlocked.newState == "new"
        assert self.systemStockageUnlocked.targetFolderPath == "data/new"
        assert self.systemStockageUnlocked.targetFolderName == "new"
        assert self.systemStockageUnlocked.targetFolderSize == 200
        assert self.systemStockageUnlocked.targetFolderFileCount == 13
        assert self.systemStockageUnlocked.targetStockageTotalMemory == 2000
        assert self.systemStockageUnlocked.targetStockageAvailableMemory == 100
        assert self.systemStockageUnlocked.targetStockageUsagePercentage == 95.5
        assert self.systemStockageUnlocked.targetComponentName == "new component"
        assert self.systemStockageUnlocked.targetComponentType == "soundCard"
        assert self.systemStockageUnlocked.targetSystemId == 8
        assert self.systemStockageUnlocked.targetId == 43
        assert self.systemStockageUnlocked.targetClassUuid == "new-target-uuid"
        assert self.systemStockageUnlocked.targetClassName == "NewTarget"
        assert self.systemStockageUnlocked.targetClassId == 11
        assert self.systemStockageUnlocked.targetClassCode == 257
        assert self.systemStockageUnlocked.description == "updated"

        assert self.systemStockageUnlocked.update({"unknownKey": 1}) == False
        assert self.systemStockageUnlocked.update("not_a_dict") == False
        assert self.systemStockageUnlocked.update({"readOnly": True}) == True
        assert self.systemStockageUnlocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageUnlocked.to_dict()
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
        assert data["checksum"] == self.systemStockageUnlocked.checksum
        assert "checksum" not in self.systemStockageUnlocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageUnlocked(readOnly=False)
        assert target.from_dict(self.systemStockageUnlocked.to_dict()) == True
        assert target == self.systemStockageUnlocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageUnlocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageUnlocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageUnlocked)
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
        assert self.systemStockageUnlocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageUnlocked.uuid == "restored-uuid"
        assert self.systemStockageUnlocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageUnlocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageUnlocked.checksum
        assert self.systemStockageUnlocked.restore_identity({}) == False
        assert self.systemStockageUnlocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageUnlocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageUnlocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageUnlocked.clone()
            assert clone.uuid != self.systemStockageUnlocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageUnlocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageUnlocked = self.build_systemStockageUnlocked(readOnly=True)
        assert lockedSystemStockageUnlocked.unlock() == True
        assert lockedSystemStockageUnlocked.instanceVersion == 2
        assert lockedSystemStockageUnlocked.unlock() == False
        assert lockedSystemStockageUnlocked.instanceVersion == 2
