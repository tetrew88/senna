"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageRefreshed import *

class Test_systemStockageRefreshed_u(unittest.TestCase):
    """
        testing class of the SystemStockageRefreshed

            attribute:
                systemStockageRefreshed: class to test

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

    def build_systemStockageRefreshed(self, readOnly: bool = False):
        return SystemStockageRefreshed(
            id=1,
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
            eventType="systemStockageRefreshed",
            event="system stockage refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageRefreshed",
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
            self.systemStockageRefreshed = self.build_systemStockageRefreshed()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageRefreshed, SystemStockageRefreshed)
        assert isinstance(self.systemStockageRefreshed, SystemStockageLifeCycleEvent)
        assert isinstance(self.systemStockageRefreshed, SystemStockageEvent)
        assert isinstance(self.systemStockageRefreshed, FolderLifeCycleEvent)
        assert isinstance(self.systemStockageRefreshed, FolderEvent)
        assert isinstance(self.systemStockageRefreshed, SystemComponentRefreshed)
        assert isinstance(self.systemStockageRefreshed, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemStockageRefreshed, SystemComponentEvent)
        assert isinstance(self.systemStockageRefreshed, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageRefreshed, ClassEvent)
        assert isinstance(self.systemStockageRefreshed, Event)
        assert isinstance(self.systemStockageRefreshed, MainClass)
        assert isinstance(self.systemStockageRefreshed, Exception)

        assert self.systemStockageRefreshed.id == 1
        assert self.systemStockageRefreshed.targetFolderPath == "data/disk"
        assert self.systemStockageRefreshed.targetFolderName == "disk"
        assert self.systemStockageRefreshed.targetFolderSize == 100
        assert self.systemStockageRefreshed.targetFolderFileCount == 12
        assert self.systemStockageRefreshed.targetStockageTotalMemory == 1000
        assert self.systemStockageRefreshed.targetStockageAvailableMemory == 750
        assert self.systemStockageRefreshed.targetStockageUsagePercentage == 25.0
        assert self.systemStockageRefreshed.targetComponentName == "test component"
        assert self.systemStockageRefreshed.targetComponentType == "graphicCard"
        assert self.systemStockageRefreshed.targetSystemId == 7
        assert self.systemStockageRefreshed.targetId == 42
        assert self.systemStockageRefreshed.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageRefreshed.targetClassName == "TestTarget"
        assert self.systemStockageRefreshed.targetClassId == 10
        assert self.systemStockageRefreshed.targetClassCode == 256
        assert self.systemStockageRefreshed.eventType == "systemStockageRefreshed"
        assert self.systemStockageRefreshed.event == "system stockage refreshed"
        assert self.systemStockageRefreshed.classType == "SystemStockageRefreshed"
        assert self.systemStockageRefreshed.className == "SystemStockageRefreshed"
        assert self.systemStockageRefreshed.isConform == True

    def test_creation(self):
        defaultSystemStockageRefreshed = SystemStockageRefreshed()
        assert defaultSystemStockageRefreshed.id == 0
        assert defaultSystemStockageRefreshed.readOnly == True
        assert defaultSystemStockageRefreshed.targetFolderPath == ""
        assert defaultSystemStockageRefreshed.targetFolderName == ""
        assert defaultSystemStockageRefreshed.targetFolderSize == -1
        assert defaultSystemStockageRefreshed.targetFolderFileCount == -1
        assert defaultSystemStockageRefreshed.targetStockageTotalMemory == -1
        assert defaultSystemStockageRefreshed.targetStockageAvailableMemory == -1
        assert defaultSystemStockageRefreshed.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageRefreshed.targetComponentName == ""
        assert defaultSystemStockageRefreshed.targetComponentType == ""
        assert defaultSystemStockageRefreshed.targetSystemId == 0
        assert defaultSystemStockageRefreshed.targetId == 0
        assert defaultSystemStockageRefreshed.targetClassUuid == ""
        assert defaultSystemStockageRefreshed.targetClassName == ""
        assert defaultSystemStockageRefreshed.targetClassId == 0
        assert defaultSystemStockageRefreshed.targetClassCode == 0
        assert defaultSystemStockageRefreshed.eventType == "systemStockageLifeCycleEvent"
        assert defaultSystemStockageRefreshed.event == "system stockage refreshed"
        assert defaultSystemStockageRefreshed.eventCode == 0
        assert defaultSystemStockageRefreshed.eventLevel == 0
        assert defaultSystemStockageRefreshed.classType == "SystemStockageRefreshed"
        assert defaultSystemStockageRefreshed.className == "SystemStockageRefreshed"
        assert defaultSystemStockageRefreshed.isConform == True

        with self.assertRaises(SystemStockageRefreshed):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(SystemComponentRefreshed):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageRefreshed
        with self.assertRaises(Event):
            raise defaultSystemStockageRefreshed

        for attributeName, badValue in [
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
                SystemStockageRefreshed(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageRefreshed.to_dict()
        createdSystemStockageRefreshed = SystemStockageRefreshed.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageRefreshed, SystemStockageRefreshed)
        assert createdSystemStockageRefreshed == self.systemStockageRefreshed
        assert createdSystemStockageRefreshed.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageRefreshed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageRefreshed.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageRefreshed = SystemStockageRefreshed.__init_from_json__(self.systemStockageRefreshed.to_json())
        assert isinstance(createdSystemStockageRefreshed, SystemStockageRefreshed)
        assert createdSystemStockageRefreshed == self.systemStockageRefreshed

        with self.assertRaises(TypeError):
            SystemStockageRefreshed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageRefreshed.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageRefreshed = SystemStockageRefreshed.__init_from_bytes__(self.systemStockageRefreshed.to_bytes())
        assert isinstance(createdSystemStockageRefreshed, SystemStockageRefreshed)
        assert createdSystemStockageRefreshed == self.systemStockageRefreshed

        with self.assertRaises(TypeError):
            SystemStockageRefreshed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageRefreshed.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.systemStockageRefreshed, attributeName, newValue)
            assert getattr(self.systemStockageRefreshed, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageRefreshed, attributeName, badValue)
            assert getattr(self.systemStockageRefreshed, attributeName) == newValue

            self.systemStockageRefreshed.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageRefreshed, attributeName, newValue)
            self.systemStockageRefreshed.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageRefreshed.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.systemStockageRefreshed, attributeName)
            setattr(self.systemStockageRefreshed, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageRefreshed, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageRefreshed.check_attributes_conformity() == False
            assert self.systemStockageRefreshed.isConform == False
            assert str(self.systemStockageRefreshed) == NOT_CONFORM_TEXT

            setattr(self.systemStockageRefreshed, f"_{attributeName}", value)
            assert getattr(self.systemStockageRefreshed, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageRefreshed.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageRefreshed.set_target_from_instance(source) == True
        assert self.systemStockageRefreshed.targetId == 55
        assert self.systemStockageRefreshed.targetClassUuid == source.uuid
        assert self.systemStockageRefreshed.targetClassName == source.className
        assert self.systemStockageRefreshed.targetClassId == 12
        assert self.systemStockageRefreshed.targetClassCode == 0x120
        assert self.systemStockageRefreshed.targetComponentName == source.componentName
        assert self.systemStockageRefreshed.targetComponentType == source.componentType
        assert self.systemStockageRefreshed.targetSystemId == source.systemId
        assert self.systemStockageRefreshed.targetFolderPath == source.folderPath
        assert self.systemStockageRefreshed.targetFolderName == source.folderName
        assert self.systemStockageRefreshed.targetFolderSize == source.folderSize
        assert self.systemStockageRefreshed.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageRefreshed.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageRefreshed.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageRefreshed.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageRefreshed.set_target_from_instance(badSource) == False
        assert self.systemStockageRefreshed.targetId == 55

        source._componentName = 123
        assert self.systemStockageRefreshed.set_target_from_instance(source) == False

        self.systemStockageRefreshed.lock()
        assert self.systemStockageRefreshed.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageRefreshed.set_target_from_component(source) == True
        assert self.systemStockageRefreshed.targetId == 55
        assert self.systemStockageRefreshed.targetClassUuid == source.uuid
        assert self.systemStockageRefreshed.targetClassName == source.className
        assert self.systemStockageRefreshed.targetClassId == 12
        assert self.systemStockageRefreshed.targetClassCode == 0x120
        assert self.systemStockageRefreshed.targetComponentName == source.componentName
        assert self.systemStockageRefreshed.targetComponentType == source.componentType
        assert self.systemStockageRefreshed.targetSystemId == source.systemId
        assert self.systemStockageRefreshed.targetFolderPath == source.folderPath
        assert self.systemStockageRefreshed.targetFolderName == source.folderName
        assert self.systemStockageRefreshed.targetFolderSize == source.folderSize
        assert self.systemStockageRefreshed.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageRefreshed.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageRefreshed.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageRefreshed.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageRefreshed.set_target_from_component(badSource) == False
        assert self.systemStockageRefreshed.targetId == 55

        source._componentName = 123
        assert self.systemStockageRefreshed.set_target_from_component(source) == False

        self.systemStockageRefreshed.lock()
        assert self.systemStockageRefreshed.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageRefreshed.set_target_from_folder(source) == True
        assert self.systemStockageRefreshed.targetId == 55
        assert self.systemStockageRefreshed.targetClassUuid == source.uuid
        assert self.systemStockageRefreshed.targetClassName == source.className
        assert self.systemStockageRefreshed.targetClassId == 12
        assert self.systemStockageRefreshed.targetClassCode == 0x120
        assert self.systemStockageRefreshed.targetComponentName == source.componentName
        assert self.systemStockageRefreshed.targetComponentType == source.componentType
        assert self.systemStockageRefreshed.targetSystemId == source.systemId
        assert self.systemStockageRefreshed.targetFolderPath == source.folderPath
        assert self.systemStockageRefreshed.targetFolderName == source.folderName
        assert self.systemStockageRefreshed.targetFolderSize == source.folderSize
        assert self.systemStockageRefreshed.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageRefreshed.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageRefreshed.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageRefreshed.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageRefreshed.set_target_from_folder(badSource) == False
        assert self.systemStockageRefreshed.targetId == 55

        source._componentName = 123
        assert self.systemStockageRefreshed.set_target_from_folder(source) == False

        self.systemStockageRefreshed.lock()
        assert self.systemStockageRefreshed.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageRefreshed.update({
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
        assert self.systemStockageRefreshed.targetFolderPath == "data/new"
        assert self.systemStockageRefreshed.targetFolderName == "new"
        assert self.systemStockageRefreshed.targetFolderSize == 200
        assert self.systemStockageRefreshed.targetFolderFileCount == 13
        assert self.systemStockageRefreshed.targetStockageTotalMemory == 2000
        assert self.systemStockageRefreshed.targetStockageAvailableMemory == 100
        assert self.systemStockageRefreshed.targetStockageUsagePercentage == 95.5
        assert self.systemStockageRefreshed.targetComponentName == "new component"
        assert self.systemStockageRefreshed.targetComponentType == "soundCard"
        assert self.systemStockageRefreshed.targetSystemId == 8
        assert self.systemStockageRefreshed.targetId == 43
        assert self.systemStockageRefreshed.targetClassUuid == "new-target-uuid"
        assert self.systemStockageRefreshed.targetClassName == "NewTarget"
        assert self.systemStockageRefreshed.targetClassId == 11
        assert self.systemStockageRefreshed.targetClassCode == 257
        assert self.systemStockageRefreshed.description == "updated"

        assert self.systemStockageRefreshed.update({"unknownKey": 1}) == False
        assert self.systemStockageRefreshed.update("not_a_dict") == False
        assert self.systemStockageRefreshed.update({"readOnly": True}) == True
        assert self.systemStockageRefreshed.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageRefreshed.to_dict()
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
        assert data["checksum"] == self.systemStockageRefreshed.checksum
        assert "checksum" not in self.systemStockageRefreshed.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageRefreshed(readOnly=False)
        assert target.from_dict(self.systemStockageRefreshed.to_dict()) == True
        assert target == self.systemStockageRefreshed

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageRefreshed.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageRefreshed.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageRefreshed)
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
        assert self.systemStockageRefreshed.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageRefreshed.uuid == "restored-uuid"
        assert self.systemStockageRefreshed.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageRefreshed.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageRefreshed.checksum
        assert self.systemStockageRefreshed.restore_identity({}) == False
        assert self.systemStockageRefreshed.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageRefreshed.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageRefreshed.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageRefreshed.clone()
            assert clone.uuid != self.systemStockageRefreshed.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageRefreshed.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageRefreshed = self.build_systemStockageRefreshed(readOnly=True)
        assert lockedSystemStockageRefreshed.unlock() == True
        assert lockedSystemStockageRefreshed.instanceVersion == 2
        assert lockedSystemStockageRefreshed.unlock() == False
        assert lockedSystemStockageRefreshed.instanceVersion == 2
