"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageInitialized import *

class Test_systemStockageInitialized_u(unittest.TestCase):
    """
        testing class of the SystemStockageInitialized

            attribute:
                systemStockageInitialized: class to test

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

    def build_systemStockageInitialized(self, readOnly: bool = False):
        return SystemStockageInitialized(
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
            eventType="systemStockageInitialized",
            event="system stockage initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageInitialized",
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
            self.systemStockageInitialized = self.build_systemStockageInitialized()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageInitialized, SystemStockageInitialized)
        assert isinstance(self.systemStockageInitialized, SystemStockageLifeCycleEvent)
        assert isinstance(self.systemStockageInitialized, SystemStockageEvent)
        assert isinstance(self.systemStockageInitialized, FolderInitialized)
        assert isinstance(self.systemStockageInitialized, FolderLifeCycleEvent)
        assert isinstance(self.systemStockageInitialized, FolderEvent)
        assert isinstance(self.systemStockageInitialized, SystemComponentInitialized)
        assert isinstance(self.systemStockageInitialized, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemStockageInitialized, SystemComponentEvent)
        assert isinstance(self.systemStockageInitialized, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageInitialized, ClassEvent)
        assert isinstance(self.systemStockageInitialized, Event)
        assert isinstance(self.systemStockageInitialized, MainClass)
        assert isinstance(self.systemStockageInitialized, Exception)

        assert self.systemStockageInitialized.id == 1
        assert self.systemStockageInitialized.targetFolderPath == "data/disk"
        assert self.systemStockageInitialized.targetFolderName == "disk"
        assert self.systemStockageInitialized.targetFolderSize == 100
        assert self.systemStockageInitialized.targetFolderFileCount == 12
        assert self.systemStockageInitialized.targetStockageTotalMemory == 1000
        assert self.systemStockageInitialized.targetStockageAvailableMemory == 750
        assert self.systemStockageInitialized.targetStockageUsagePercentage == 25.0
        assert self.systemStockageInitialized.targetComponentName == "test component"
        assert self.systemStockageInitialized.targetComponentType == "graphicCard"
        assert self.systemStockageInitialized.targetSystemId == 7
        assert self.systemStockageInitialized.targetId == 42
        assert self.systemStockageInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageInitialized.targetClassName == "TestTarget"
        assert self.systemStockageInitialized.targetClassId == 10
        assert self.systemStockageInitialized.targetClassCode == 256
        assert self.systemStockageInitialized.eventType == "systemStockageInitialized"
        assert self.systemStockageInitialized.event == "system stockage initialized"
        assert self.systemStockageInitialized.classType == "SystemStockageInitialized"
        assert self.systemStockageInitialized.className == "SystemStockageInitialized"
        assert self.systemStockageInitialized.isConform == True

    def test_creation(self):
        defaultSystemStockageInitialized = SystemStockageInitialized()
        assert defaultSystemStockageInitialized.id == 0
        assert defaultSystemStockageInitialized.readOnly == True
        assert defaultSystemStockageInitialized.targetFolderPath == ""
        assert defaultSystemStockageInitialized.targetFolderName == ""
        assert defaultSystemStockageInitialized.targetFolderSize == -1
        assert defaultSystemStockageInitialized.targetFolderFileCount == -1
        assert defaultSystemStockageInitialized.targetStockageTotalMemory == -1
        assert defaultSystemStockageInitialized.targetStockageAvailableMemory == -1
        assert defaultSystemStockageInitialized.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageInitialized.targetComponentName == ""
        assert defaultSystemStockageInitialized.targetComponentType == ""
        assert defaultSystemStockageInitialized.targetSystemId == 0
        assert defaultSystemStockageInitialized.targetId == 0
        assert defaultSystemStockageInitialized.targetClassUuid == ""
        assert defaultSystemStockageInitialized.targetClassName == ""
        assert defaultSystemStockageInitialized.targetClassId == 0
        assert defaultSystemStockageInitialized.targetClassCode == 0
        assert defaultSystemStockageInitialized.eventType == "systemStockageLifeCycleEvent"
        assert defaultSystemStockageInitialized.event == "system stockage initialized"
        assert defaultSystemStockageInitialized.eventCode == 0
        assert defaultSystemStockageInitialized.eventLevel == 0
        assert defaultSystemStockageInitialized.classType == "SystemStockageInitialized"
        assert defaultSystemStockageInitialized.className == "SystemStockageInitialized"
        assert defaultSystemStockageInitialized.isConform == True

        with self.assertRaises(SystemStockageInitialized):
            raise defaultSystemStockageInitialized
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultSystemStockageInitialized
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageInitialized
        with self.assertRaises(FolderInitialized):
            raise defaultSystemStockageInitialized
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultSystemStockageInitialized
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageInitialized
        with self.assertRaises(SystemComponentInitialized):
            raise defaultSystemStockageInitialized
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemStockageInitialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageInitialized
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageInitialized
        with self.assertRaises(Event):
            raise defaultSystemStockageInitialized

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
                SystemStockageInitialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageInitialized.to_dict()
        createdSystemStockageInitialized = SystemStockageInitialized.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageInitialized, SystemStockageInitialized)
        assert createdSystemStockageInitialized == self.systemStockageInitialized
        assert createdSystemStockageInitialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageInitialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageInitialized = SystemStockageInitialized.__init_from_json__(self.systemStockageInitialized.to_json())
        assert isinstance(createdSystemStockageInitialized, SystemStockageInitialized)
        assert createdSystemStockageInitialized == self.systemStockageInitialized

        with self.assertRaises(TypeError):
            SystemStockageInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageInitialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageInitialized = SystemStockageInitialized.__init_from_bytes__(self.systemStockageInitialized.to_bytes())
        assert isinstance(createdSystemStockageInitialized, SystemStockageInitialized)
        assert createdSystemStockageInitialized == self.systemStockageInitialized

        with self.assertRaises(TypeError):
            SystemStockageInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageInitialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageInitialized, attributeName, newValue)
            assert getattr(self.systemStockageInitialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageInitialized, attributeName, badValue)
            assert getattr(self.systemStockageInitialized, attributeName) == newValue

            self.systemStockageInitialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageInitialized, attributeName, newValue)
            self.systemStockageInitialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageInitialized.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageInitialized, attributeName)
            setattr(self.systemStockageInitialized, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageInitialized, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageInitialized.check_attributes_conformity() == False
            assert self.systemStockageInitialized.isConform == False
            assert str(self.systemStockageInitialized) == NOT_CONFORM_TEXT

            setattr(self.systemStockageInitialized, f"_{attributeName}", value)
            assert getattr(self.systemStockageInitialized, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageInitialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageInitialized.set_target_from_instance(source) == True
        assert self.systemStockageInitialized.targetId == 55
        assert self.systemStockageInitialized.targetClassUuid == source.uuid
        assert self.systemStockageInitialized.targetClassName == source.className
        assert self.systemStockageInitialized.targetClassId == 12
        assert self.systemStockageInitialized.targetClassCode == 0x120
        assert self.systemStockageInitialized.targetComponentName == source.componentName
        assert self.systemStockageInitialized.targetComponentType == source.componentType
        assert self.systemStockageInitialized.targetSystemId == source.systemId
        assert self.systemStockageInitialized.targetFolderPath == source.folderPath
        assert self.systemStockageInitialized.targetFolderName == source.folderName
        assert self.systemStockageInitialized.targetFolderSize == source.folderSize
        assert self.systemStockageInitialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInitialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInitialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInitialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInitialized.set_target_from_instance(badSource) == False
        assert self.systemStockageInitialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageInitialized.set_target_from_instance(source) == False

        self.systemStockageInitialized.lock()
        assert self.systemStockageInitialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageInitialized.set_target_from_component(source) == True
        assert self.systemStockageInitialized.targetId == 55
        assert self.systemStockageInitialized.targetClassUuid == source.uuid
        assert self.systemStockageInitialized.targetClassName == source.className
        assert self.systemStockageInitialized.targetClassId == 12
        assert self.systemStockageInitialized.targetClassCode == 0x120
        assert self.systemStockageInitialized.targetComponentName == source.componentName
        assert self.systemStockageInitialized.targetComponentType == source.componentType
        assert self.systemStockageInitialized.targetSystemId == source.systemId
        assert self.systemStockageInitialized.targetFolderPath == source.folderPath
        assert self.systemStockageInitialized.targetFolderName == source.folderName
        assert self.systemStockageInitialized.targetFolderSize == source.folderSize
        assert self.systemStockageInitialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInitialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInitialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInitialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInitialized.set_target_from_component(badSource) == False
        assert self.systemStockageInitialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageInitialized.set_target_from_component(source) == False

        self.systemStockageInitialized.lock()
        assert self.systemStockageInitialized.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageInitialized.set_target_from_folder(source) == True
        assert self.systemStockageInitialized.targetId == 55
        assert self.systemStockageInitialized.targetClassUuid == source.uuid
        assert self.systemStockageInitialized.targetClassName == source.className
        assert self.systemStockageInitialized.targetClassId == 12
        assert self.systemStockageInitialized.targetClassCode == 0x120
        assert self.systemStockageInitialized.targetComponentName == source.componentName
        assert self.systemStockageInitialized.targetComponentType == source.componentType
        assert self.systemStockageInitialized.targetSystemId == source.systemId
        assert self.systemStockageInitialized.targetFolderPath == source.folderPath
        assert self.systemStockageInitialized.targetFolderName == source.folderName
        assert self.systemStockageInitialized.targetFolderSize == source.folderSize
        assert self.systemStockageInitialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageInitialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageInitialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageInitialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageInitialized.set_target_from_folder(badSource) == False
        assert self.systemStockageInitialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageInitialized.set_target_from_folder(source) == False

        self.systemStockageInitialized.lock()
        assert self.systemStockageInitialized.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageInitialized.update({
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
        assert self.systemStockageInitialized.targetFolderPath == "data/new"
        assert self.systemStockageInitialized.targetFolderName == "new"
        assert self.systemStockageInitialized.targetFolderSize == 200
        assert self.systemStockageInitialized.targetFolderFileCount == 13
        assert self.systemStockageInitialized.targetStockageTotalMemory == 2000
        assert self.systemStockageInitialized.targetStockageAvailableMemory == 100
        assert self.systemStockageInitialized.targetStockageUsagePercentage == 95.5
        assert self.systemStockageInitialized.targetComponentName == "new component"
        assert self.systemStockageInitialized.targetComponentType == "soundCard"
        assert self.systemStockageInitialized.targetSystemId == 8
        assert self.systemStockageInitialized.targetId == 43
        assert self.systemStockageInitialized.targetClassUuid == "new-target-uuid"
        assert self.systemStockageInitialized.targetClassName == "NewTarget"
        assert self.systemStockageInitialized.targetClassId == 11
        assert self.systemStockageInitialized.targetClassCode == 257
        assert self.systemStockageInitialized.description == "updated"

        assert self.systemStockageInitialized.update({"unknownKey": 1}) == False
        assert self.systemStockageInitialized.update("not_a_dict") == False
        assert self.systemStockageInitialized.update({"readOnly": True}) == True
        assert self.systemStockageInitialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageInitialized.to_dict()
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
        assert data["checksum"] == self.systemStockageInitialized.checksum
        assert "checksum" not in self.systemStockageInitialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageInitialized(readOnly=False)
        assert target.from_dict(self.systemStockageInitialized.to_dict()) == True
        assert target == self.systemStockageInitialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageInitialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageInitialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageInitialized)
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
        assert self.systemStockageInitialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageInitialized.uuid == "restored-uuid"
        assert self.systemStockageInitialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageInitialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageInitialized.checksum
        assert self.systemStockageInitialized.restore_identity({}) == False
        assert self.systemStockageInitialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageInitialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageInitialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageInitialized.clone()
            assert clone.uuid != self.systemStockageInitialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageInitialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageInitialized = self.build_systemStockageInitialized(readOnly=True)
        assert lockedSystemStockageInitialized.unlock() == True
        assert lockedSystemStockageInitialized.instanceVersion == 2
        assert lockedSystemStockageInitialized.unlock() == False
        assert lockedSystemStockageInitialized.instanceVersion == 2
