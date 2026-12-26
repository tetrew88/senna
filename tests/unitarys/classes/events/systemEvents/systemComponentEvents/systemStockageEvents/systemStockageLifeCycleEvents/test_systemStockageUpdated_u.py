"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageUpdated import *

class Test_systemStockageUpdated_u(unittest.TestCase):
    """
        testing class of the SystemStockageUpdated

            attribute:
                systemStockageUpdated: class to test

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

    def build_systemStockageUpdated(self, readOnly: bool = False):
        return SystemStockageUpdated(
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
            eventType="systemStockageUpdated",
            event="system stockage updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageUpdated",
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
            self.systemStockageUpdated = self.build_systemStockageUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageUpdated, SystemStockageUpdated)
        assert isinstance(self.systemStockageUpdated, SystemStockageLifeCycleEvent)
        assert isinstance(self.systemStockageUpdated, SystemStockageEvent)
        assert isinstance(self.systemStockageUpdated, FolderUpdated)
        assert isinstance(self.systemStockageUpdated, FolderLifeCycleEvent)
        assert isinstance(self.systemStockageUpdated, FolderEvent)
        assert isinstance(self.systemStockageUpdated, SystemComponentUpdated)
        assert isinstance(self.systemStockageUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemStockageUpdated, SystemComponentEvent)
        assert isinstance(self.systemStockageUpdated, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageUpdated, ClassEvent)
        assert isinstance(self.systemStockageUpdated, Event)
        assert isinstance(self.systemStockageUpdated, MainClass)
        assert isinstance(self.systemStockageUpdated, Exception)

        assert self.systemStockageUpdated.id == 1
        assert self.systemStockageUpdated.targetFolderPath == "data/disk"
        assert self.systemStockageUpdated.targetFolderName == "disk"
        assert self.systemStockageUpdated.targetFolderSize == 100
        assert self.systemStockageUpdated.targetFolderFileCount == 12
        assert self.systemStockageUpdated.targetStockageTotalMemory == 1000
        assert self.systemStockageUpdated.targetStockageAvailableMemory == 750
        assert self.systemStockageUpdated.targetStockageUsagePercentage == 25.0
        assert self.systemStockageUpdated.targetComponentName == "test component"
        assert self.systemStockageUpdated.targetComponentType == "graphicCard"
        assert self.systemStockageUpdated.targetSystemId == 7
        assert self.systemStockageUpdated.targetId == 42
        assert self.systemStockageUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageUpdated.targetClassName == "TestTarget"
        assert self.systemStockageUpdated.targetClassId == 10
        assert self.systemStockageUpdated.targetClassCode == 256
        assert self.systemStockageUpdated.eventType == "systemStockageUpdated"
        assert self.systemStockageUpdated.event == "system stockage updated"
        assert self.systemStockageUpdated.classType == "SystemStockageUpdated"
        assert self.systemStockageUpdated.className == "SystemStockageUpdated"
        assert self.systemStockageUpdated.isConform == True

    def test_creation(self):
        defaultSystemStockageUpdated = SystemStockageUpdated()
        assert defaultSystemStockageUpdated.id == 0
        assert defaultSystemStockageUpdated.readOnly == True
        assert defaultSystemStockageUpdated.targetFolderPath == ""
        assert defaultSystemStockageUpdated.targetFolderName == ""
        assert defaultSystemStockageUpdated.targetFolderSize == -1
        assert defaultSystemStockageUpdated.targetFolderFileCount == -1
        assert defaultSystemStockageUpdated.targetStockageTotalMemory == -1
        assert defaultSystemStockageUpdated.targetStockageAvailableMemory == -1
        assert defaultSystemStockageUpdated.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageUpdated.targetComponentName == ""
        assert defaultSystemStockageUpdated.targetComponentType == ""
        assert defaultSystemStockageUpdated.targetSystemId == 0
        assert defaultSystemStockageUpdated.targetId == 0
        assert defaultSystemStockageUpdated.targetClassUuid == ""
        assert defaultSystemStockageUpdated.targetClassName == ""
        assert defaultSystemStockageUpdated.targetClassId == 0
        assert defaultSystemStockageUpdated.targetClassCode == 0
        assert defaultSystemStockageUpdated.eventType == "systemStockageLifeCycleEvent"
        assert defaultSystemStockageUpdated.event == "system stockage updated"
        assert defaultSystemStockageUpdated.eventCode == 0
        assert defaultSystemStockageUpdated.eventLevel == 0
        assert defaultSystemStockageUpdated.classType == "SystemStockageUpdated"
        assert defaultSystemStockageUpdated.className == "SystemStockageUpdated"
        assert defaultSystemStockageUpdated.isConform == True

        with self.assertRaises(SystemStockageUpdated):
            raise defaultSystemStockageUpdated
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultSystemStockageUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageUpdated
        with self.assertRaises(FolderUpdated):
            raise defaultSystemStockageUpdated
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultSystemStockageUpdated
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageUpdated
        with self.assertRaises(SystemComponentUpdated):
            raise defaultSystemStockageUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemStockageUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageUpdated
        with self.assertRaises(Event):
            raise defaultSystemStockageUpdated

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
                SystemStockageUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageUpdated.to_dict()
        createdSystemStockageUpdated = SystemStockageUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageUpdated, SystemStockageUpdated)
        assert createdSystemStockageUpdated == self.systemStockageUpdated
        assert createdSystemStockageUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageUpdated = SystemStockageUpdated.__init_from_json__(self.systemStockageUpdated.to_json())
        assert isinstance(createdSystemStockageUpdated, SystemStockageUpdated)
        assert createdSystemStockageUpdated == self.systemStockageUpdated

        with self.assertRaises(TypeError):
            SystemStockageUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageUpdated = SystemStockageUpdated.__init_from_bytes__(self.systemStockageUpdated.to_bytes())
        assert isinstance(createdSystemStockageUpdated, SystemStockageUpdated)
        assert createdSystemStockageUpdated == self.systemStockageUpdated

        with self.assertRaises(TypeError):
            SystemStockageUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageUpdated, attributeName, newValue)
            assert getattr(self.systemStockageUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageUpdated, attributeName, badValue)
            assert getattr(self.systemStockageUpdated, attributeName) == newValue

            self.systemStockageUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageUpdated, attributeName, newValue)
            self.systemStockageUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageUpdated, attributeName)
            setattr(self.systemStockageUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageUpdated.check_attributes_conformity() == False
            assert self.systemStockageUpdated.isConform == False
            assert str(self.systemStockageUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemStockageUpdated, f"_{attributeName}", value)
            assert getattr(self.systemStockageUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageUpdated.set_target_from_instance(source) == True
        assert self.systemStockageUpdated.targetId == 55
        assert self.systemStockageUpdated.targetClassUuid == source.uuid
        assert self.systemStockageUpdated.targetClassName == source.className
        assert self.systemStockageUpdated.targetClassId == 12
        assert self.systemStockageUpdated.targetClassCode == 0x120
        assert self.systemStockageUpdated.targetComponentName == source.componentName
        assert self.systemStockageUpdated.targetComponentType == source.componentType
        assert self.systemStockageUpdated.targetSystemId == source.systemId
        assert self.systemStockageUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageUpdated.targetFolderName == source.folderName
        assert self.systemStockageUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUpdated.set_target_from_instance(badSource) == False
        assert self.systemStockageUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageUpdated.set_target_from_instance(source) == False

        self.systemStockageUpdated.lock()
        assert self.systemStockageUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageUpdated.set_target_from_component(source) == True
        assert self.systemStockageUpdated.targetId == 55
        assert self.systemStockageUpdated.targetClassUuid == source.uuid
        assert self.systemStockageUpdated.targetClassName == source.className
        assert self.systemStockageUpdated.targetClassId == 12
        assert self.systemStockageUpdated.targetClassCode == 0x120
        assert self.systemStockageUpdated.targetComponentName == source.componentName
        assert self.systemStockageUpdated.targetComponentType == source.componentType
        assert self.systemStockageUpdated.targetSystemId == source.systemId
        assert self.systemStockageUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageUpdated.targetFolderName == source.folderName
        assert self.systemStockageUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUpdated.set_target_from_component(badSource) == False
        assert self.systemStockageUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageUpdated.set_target_from_component(source) == False

        self.systemStockageUpdated.lock()
        assert self.systemStockageUpdated.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageUpdated.set_target_from_folder(source) == True
        assert self.systemStockageUpdated.targetId == 55
        assert self.systemStockageUpdated.targetClassUuid == source.uuid
        assert self.systemStockageUpdated.targetClassName == source.className
        assert self.systemStockageUpdated.targetClassId == 12
        assert self.systemStockageUpdated.targetClassCode == 0x120
        assert self.systemStockageUpdated.targetComponentName == source.componentName
        assert self.systemStockageUpdated.targetComponentType == source.componentType
        assert self.systemStockageUpdated.targetSystemId == source.systemId
        assert self.systemStockageUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageUpdated.targetFolderName == source.folderName
        assert self.systemStockageUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUpdated.set_target_from_folder(badSource) == False
        assert self.systemStockageUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageUpdated.set_target_from_folder(source) == False

        self.systemStockageUpdated.lock()
        assert self.systemStockageUpdated.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageUpdated.update({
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
        assert self.systemStockageUpdated.targetFolderPath == "data/new"
        assert self.systemStockageUpdated.targetFolderName == "new"
        assert self.systemStockageUpdated.targetFolderSize == 200
        assert self.systemStockageUpdated.targetFolderFileCount == 13
        assert self.systemStockageUpdated.targetStockageTotalMemory == 2000
        assert self.systemStockageUpdated.targetStockageAvailableMemory == 100
        assert self.systemStockageUpdated.targetStockageUsagePercentage == 95.5
        assert self.systemStockageUpdated.targetComponentName == "new component"
        assert self.systemStockageUpdated.targetComponentType == "soundCard"
        assert self.systemStockageUpdated.targetSystemId == 8
        assert self.systemStockageUpdated.targetId == 43
        assert self.systemStockageUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemStockageUpdated.targetClassName == "NewTarget"
        assert self.systemStockageUpdated.targetClassId == 11
        assert self.systemStockageUpdated.targetClassCode == 257
        assert self.systemStockageUpdated.description == "updated"

        assert self.systemStockageUpdated.update({"unknownKey": 1}) == False
        assert self.systemStockageUpdated.update("not_a_dict") == False
        assert self.systemStockageUpdated.update({"readOnly": True}) == True
        assert self.systemStockageUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageUpdated.to_dict()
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
        assert data["checksum"] == self.systemStockageUpdated.checksum
        assert "checksum" not in self.systemStockageUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageUpdated(readOnly=False)
        assert target.from_dict(self.systemStockageUpdated.to_dict()) == True
        assert target == self.systemStockageUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageUpdated)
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
        assert self.systemStockageUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageUpdated.uuid == "restored-uuid"
        assert self.systemStockageUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageUpdated.checksum
        assert self.systemStockageUpdated.restore_identity({}) == False
        assert self.systemStockageUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageUpdated.clone()
            assert clone.uuid != self.systemStockageUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageUpdated = self.build_systemStockageUpdated(readOnly=True)
        assert lockedSystemStockageUpdated.unlock() == True
        assert lockedSystemStockageUpdated.instanceVersion == 2
        assert lockedSystemStockageUpdated.unlock() == False
        assert lockedSystemStockageUpdated.instanceVersion == 2
