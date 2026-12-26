"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageLocked import *

class Test_systemStockageLocked_u(unittest.TestCase):
    """
        testing class of the SystemStockageLocked

            attribute:
                systemStockageLocked: class to test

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

    def build_systemStockageLocked(self, readOnly: bool = False):
        return SystemStockageLocked(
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
            eventType="systemStockageLocked",
            event="system stockage locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLocked",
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
            self.systemStockageLocked = self.build_systemStockageLocked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageLocked, SystemStockageLocked)
        assert isinstance(self.systemStockageLocked, SystemStockageStateChanged)
        assert isinstance(self.systemStockageLocked, SystemStockageStateEvent)
        assert isinstance(self.systemStockageLocked, SystemStockageEvent)
        assert isinstance(self.systemStockageLocked, FolderLocked)
        assert isinstance(self.systemStockageLocked, FolderStateChanged)
        assert isinstance(self.systemStockageLocked, FolderStateEvent)
        assert isinstance(self.systemStockageLocked, FolderEvent)
        assert isinstance(self.systemStockageLocked, SystemComponentLocked)
        assert isinstance(self.systemStockageLocked, SystemComponentStateChanged)
        assert isinstance(self.systemStockageLocked, SystemComponentStateEvent)
        assert isinstance(self.systemStockageLocked, SystemComponentEvent)
        assert isinstance(self.systemStockageLocked, ClassStateEvent)
        assert isinstance(self.systemStockageLocked, ClassEvent)
        assert isinstance(self.systemStockageLocked, Event)
        assert isinstance(self.systemStockageLocked, MainClass)
        assert isinstance(self.systemStockageLocked, Exception)

        assert self.systemStockageLocked.id == 1
        assert self.systemStockageLocked.stateName == "readOnly"
        assert self.systemStockageLocked.oldState == "False"
        assert self.systemStockageLocked.newState == "True"
        assert self.systemStockageLocked.targetFolderPath == "data/disk"
        assert self.systemStockageLocked.targetFolderName == "disk"
        assert self.systemStockageLocked.targetFolderSize == 100
        assert self.systemStockageLocked.targetFolderFileCount == 12
        assert self.systemStockageLocked.targetStockageTotalMemory == 1000
        assert self.systemStockageLocked.targetStockageAvailableMemory == 750
        assert self.systemStockageLocked.targetStockageUsagePercentage == 25.0
        assert self.systemStockageLocked.targetComponentName == "test component"
        assert self.systemStockageLocked.targetComponentType == "graphicCard"
        assert self.systemStockageLocked.targetSystemId == 7
        assert self.systemStockageLocked.targetId == 42
        assert self.systemStockageLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageLocked.targetClassName == "TestTarget"
        assert self.systemStockageLocked.targetClassId == 10
        assert self.systemStockageLocked.targetClassCode == 256
        assert self.systemStockageLocked.eventType == "systemStockageLocked"
        assert self.systemStockageLocked.event == "system stockage locked"
        assert self.systemStockageLocked.classType == "SystemStockageLocked"
        assert self.systemStockageLocked.className == "SystemStockageLocked"
        assert self.systemStockageLocked.isConform == True

    def test_creation(self):
        defaultSystemStockageLocked = SystemStockageLocked()
        assert defaultSystemStockageLocked.id == 0
        assert defaultSystemStockageLocked.readOnly == True
        assert defaultSystemStockageLocked.stateName == "readOnly"
        assert defaultSystemStockageLocked.oldState == "False"
        assert defaultSystemStockageLocked.newState == "True"
        assert defaultSystemStockageLocked.targetFolderPath == ""
        assert defaultSystemStockageLocked.targetFolderName == ""
        assert defaultSystemStockageLocked.targetFolderSize == -1
        assert defaultSystemStockageLocked.targetFolderFileCount == -1
        assert defaultSystemStockageLocked.targetStockageTotalMemory == -1
        assert defaultSystemStockageLocked.targetStockageAvailableMemory == -1
        assert defaultSystemStockageLocked.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageLocked.targetComponentName == ""
        assert defaultSystemStockageLocked.targetComponentType == ""
        assert defaultSystemStockageLocked.targetSystemId == 0
        assert defaultSystemStockageLocked.targetId == 0
        assert defaultSystemStockageLocked.targetClassUuid == ""
        assert defaultSystemStockageLocked.targetClassName == ""
        assert defaultSystemStockageLocked.targetClassId == 0
        assert defaultSystemStockageLocked.targetClassCode == 0
        assert defaultSystemStockageLocked.eventType == "systemStockageStateEvent"
        assert defaultSystemStockageLocked.event == "system stockage locked"
        assert defaultSystemStockageLocked.eventCode == 0
        assert defaultSystemStockageLocked.eventLevel == 0
        assert defaultSystemStockageLocked.classType == "SystemStockageLocked"
        assert defaultSystemStockageLocked.className == "SystemStockageLocked"
        assert defaultSystemStockageLocked.isConform == True

        with self.assertRaises(SystemStockageLocked):
            raise defaultSystemStockageLocked
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultSystemStockageLocked
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultSystemStockageLocked
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageLocked
        with self.assertRaises(FolderLocked):
            raise defaultSystemStockageLocked
        with self.assertRaises(FolderStateChanged):
            raise defaultSystemStockageLocked
        with self.assertRaises(FolderStateEvent):
            raise defaultSystemStockageLocked
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageLocked
        with self.assertRaises(SystemComponentLocked):
            raise defaultSystemStockageLocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemStockageLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemStockageLocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageLocked
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageLocked
        with self.assertRaises(Event):
            raise defaultSystemStockageLocked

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
                SystemStockageLocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageLocked.to_dict()
        createdSystemStockageLocked = SystemStockageLocked.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageLocked, SystemStockageLocked)
        assert createdSystemStockageLocked == self.systemStockageLocked
        assert createdSystemStockageLocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageLocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageLocked = SystemStockageLocked.__init_from_json__(self.systemStockageLocked.to_json())
        assert isinstance(createdSystemStockageLocked, SystemStockageLocked)
        assert createdSystemStockageLocked == self.systemStockageLocked

        with self.assertRaises(TypeError):
            SystemStockageLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageLocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageLocked = SystemStockageLocked.__init_from_bytes__(self.systemStockageLocked.to_bytes())
        assert isinstance(createdSystemStockageLocked, SystemStockageLocked)
        assert createdSystemStockageLocked == self.systemStockageLocked

        with self.assertRaises(TypeError):
            SystemStockageLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageLocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageLocked, attributeName, newValue)
            assert getattr(self.systemStockageLocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageLocked, attributeName, badValue)
            assert getattr(self.systemStockageLocked, attributeName) == newValue

            self.systemStockageLocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageLocked, attributeName, newValue)
            self.systemStockageLocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageLocked.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageLocked, attributeName)
            setattr(self.systemStockageLocked, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageLocked, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageLocked.check_attributes_conformity() == False
            assert self.systemStockageLocked.isConform == False
            assert str(self.systemStockageLocked) == NOT_CONFORM_TEXT

            setattr(self.systemStockageLocked, f"_{attributeName}", value)
            assert getattr(self.systemStockageLocked, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageLocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageLocked.set_target_from_instance(source) == True
        assert self.systemStockageLocked.targetId == 55
        assert self.systemStockageLocked.targetClassUuid == source.uuid
        assert self.systemStockageLocked.targetClassName == source.className
        assert self.systemStockageLocked.targetClassId == 12
        assert self.systemStockageLocked.targetClassCode == 0x120
        assert self.systemStockageLocked.targetComponentName == source.componentName
        assert self.systemStockageLocked.targetComponentType == source.componentType
        assert self.systemStockageLocked.targetSystemId == source.systemId
        assert self.systemStockageLocked.targetFolderPath == source.folderPath
        assert self.systemStockageLocked.targetFolderName == source.folderName
        assert self.systemStockageLocked.targetFolderSize == source.folderSize
        assert self.systemStockageLocked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLocked.set_target_from_instance(badSource) == False
        assert self.systemStockageLocked.targetId == 55

        source._componentName = 123
        assert self.systemStockageLocked.set_target_from_instance(source) == False

        self.systemStockageLocked.lock()
        assert self.systemStockageLocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageLocked.set_target_from_component(source) == True
        assert self.systemStockageLocked.targetId == 55
        assert self.systemStockageLocked.targetClassUuid == source.uuid
        assert self.systemStockageLocked.targetClassName == source.className
        assert self.systemStockageLocked.targetClassId == 12
        assert self.systemStockageLocked.targetClassCode == 0x120
        assert self.systemStockageLocked.targetComponentName == source.componentName
        assert self.systemStockageLocked.targetComponentType == source.componentType
        assert self.systemStockageLocked.targetSystemId == source.systemId
        assert self.systemStockageLocked.targetFolderPath == source.folderPath
        assert self.systemStockageLocked.targetFolderName == source.folderName
        assert self.systemStockageLocked.targetFolderSize == source.folderSize
        assert self.systemStockageLocked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLocked.set_target_from_component(badSource) == False
        assert self.systemStockageLocked.targetId == 55

        source._componentName = 123
        assert self.systemStockageLocked.set_target_from_component(source) == False

        self.systemStockageLocked.lock()
        assert self.systemStockageLocked.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageLocked.set_target_from_folder(source) == True
        assert self.systemStockageLocked.targetId == 55
        assert self.systemStockageLocked.targetClassUuid == source.uuid
        assert self.systemStockageLocked.targetClassName == source.className
        assert self.systemStockageLocked.targetClassId == 12
        assert self.systemStockageLocked.targetClassCode == 0x120
        assert self.systemStockageLocked.targetComponentName == source.componentName
        assert self.systemStockageLocked.targetComponentType == source.componentType
        assert self.systemStockageLocked.targetSystemId == source.systemId
        assert self.systemStockageLocked.targetFolderPath == source.folderPath
        assert self.systemStockageLocked.targetFolderName == source.folderName
        assert self.systemStockageLocked.targetFolderSize == source.folderSize
        assert self.systemStockageLocked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLocked.set_target_from_folder(badSource) == False
        assert self.systemStockageLocked.targetId == 55

        source._componentName = 123
        assert self.systemStockageLocked.set_target_from_folder(source) == False

        self.systemStockageLocked.lock()
        assert self.systemStockageLocked.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageLocked.update({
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
        assert self.systemStockageLocked.stateName == "isActive"
        assert self.systemStockageLocked.oldState == "old"
        assert self.systemStockageLocked.newState == "new"
        assert self.systemStockageLocked.targetFolderPath == "data/new"
        assert self.systemStockageLocked.targetFolderName == "new"
        assert self.systemStockageLocked.targetFolderSize == 200
        assert self.systemStockageLocked.targetFolderFileCount == 13
        assert self.systemStockageLocked.targetStockageTotalMemory == 2000
        assert self.systemStockageLocked.targetStockageAvailableMemory == 100
        assert self.systemStockageLocked.targetStockageUsagePercentage == 95.5
        assert self.systemStockageLocked.targetComponentName == "new component"
        assert self.systemStockageLocked.targetComponentType == "soundCard"
        assert self.systemStockageLocked.targetSystemId == 8
        assert self.systemStockageLocked.targetId == 43
        assert self.systemStockageLocked.targetClassUuid == "new-target-uuid"
        assert self.systemStockageLocked.targetClassName == "NewTarget"
        assert self.systemStockageLocked.targetClassId == 11
        assert self.systemStockageLocked.targetClassCode == 257
        assert self.systemStockageLocked.description == "updated"

        assert self.systemStockageLocked.update({"unknownKey": 1}) == False
        assert self.systemStockageLocked.update("not_a_dict") == False
        assert self.systemStockageLocked.update({"readOnly": True}) == True
        assert self.systemStockageLocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageLocked.to_dict()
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
        assert data["checksum"] == self.systemStockageLocked.checksum
        assert "checksum" not in self.systemStockageLocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageLocked(readOnly=False)
        assert target.from_dict(self.systemStockageLocked.to_dict()) == True
        assert target == self.systemStockageLocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageLocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageLocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageLocked)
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
        assert self.systemStockageLocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageLocked.uuid == "restored-uuid"
        assert self.systemStockageLocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageLocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageLocked.checksum
        assert self.systemStockageLocked.restore_identity({}) == False
        assert self.systemStockageLocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageLocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageLocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageLocked.clone()
            assert clone.uuid != self.systemStockageLocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageLocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageLocked = self.build_systemStockageLocked(readOnly=True)
        assert lockedSystemStockageLocked.unlock() == True
        assert lockedSystemStockageLocked.instanceVersion == 2
        assert lockedSystemStockageLocked.unlock() == False
        assert lockedSystemStockageLocked.instanceVersion == 2
