"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagRemoved import *

class Test_systemStockageTagRemoved_u(unittest.TestCase):
    """
        testing class of the SystemStockageTagRemoved

            attribute:
                systemStockageTagRemoved: class to test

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

    def build_systemStockageTagRemoved(self, readOnly: bool = False):
        return SystemStockageTagRemoved(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="systemStockageTagRemoved",
            event="system stockage tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagRemoved",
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
            self.systemStockageTagRemoved = self.build_systemStockageTagRemoved()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageTagRemoved, SystemStockageTagRemoved)
        assert isinstance(self.systemStockageTagRemoved, SystemStockageTagsEvent)
        assert isinstance(self.systemStockageTagRemoved, SystemStockageEvent)
        assert isinstance(self.systemStockageTagRemoved, FolderTagRemoved)
        assert isinstance(self.systemStockageTagRemoved, FolderTagsEvent)
        assert isinstance(self.systemStockageTagRemoved, FolderEvent)
        assert isinstance(self.systemStockageTagRemoved, SystemComponentTagRemoved)
        assert isinstance(self.systemStockageTagRemoved, SystemComponentTagsEvent)
        assert isinstance(self.systemStockageTagRemoved, SystemComponentEvent)
        assert isinstance(self.systemStockageTagRemoved, ClassTagsEvent)
        assert isinstance(self.systemStockageTagRemoved, ClassEvent)
        assert isinstance(self.systemStockageTagRemoved, Event)
        assert isinstance(self.systemStockageTagRemoved, MainClass)
        assert isinstance(self.systemStockageTagRemoved, Exception)

        assert self.systemStockageTagRemoved.id == 1
        assert self.systemStockageTagRemoved.targetTag == "office"
        assert self.systemStockageTagRemoved.tagAction == "added"
        assert self.systemStockageTagRemoved.targetFolderPath == "data/disk"
        assert self.systemStockageTagRemoved.targetFolderName == "disk"
        assert self.systemStockageTagRemoved.targetFolderSize == 100
        assert self.systemStockageTagRemoved.targetFolderFileCount == 12
        assert self.systemStockageTagRemoved.targetStockageTotalMemory == 1000
        assert self.systemStockageTagRemoved.targetStockageAvailableMemory == 750
        assert self.systemStockageTagRemoved.targetStockageUsagePercentage == 25.0
        assert self.systemStockageTagRemoved.targetComponentName == "test component"
        assert self.systemStockageTagRemoved.targetComponentType == "graphicCard"
        assert self.systemStockageTagRemoved.targetSystemId == 7
        assert self.systemStockageTagRemoved.targetId == 42
        assert self.systemStockageTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageTagRemoved.targetClassName == "TestTarget"
        assert self.systemStockageTagRemoved.targetClassId == 10
        assert self.systemStockageTagRemoved.targetClassCode == 256
        assert self.systemStockageTagRemoved.eventType == "systemStockageTagRemoved"
        assert self.systemStockageTagRemoved.event == "system stockage tag removed"
        assert self.systemStockageTagRemoved.classType == "SystemStockageTagRemoved"
        assert self.systemStockageTagRemoved.className == "SystemStockageTagRemoved"
        assert self.systemStockageTagRemoved.isConform == True

    def test_creation(self):
        defaultSystemStockageTagRemoved = SystemStockageTagRemoved()
        assert defaultSystemStockageTagRemoved.id == 0
        assert defaultSystemStockageTagRemoved.readOnly == True
        assert defaultSystemStockageTagRemoved.targetTag == ""
        assert defaultSystemStockageTagRemoved.tagAction == "removed"
        assert defaultSystemStockageTagRemoved.targetFolderPath == ""
        assert defaultSystemStockageTagRemoved.targetFolderName == ""
        assert defaultSystemStockageTagRemoved.targetFolderSize == -1
        assert defaultSystemStockageTagRemoved.targetFolderFileCount == -1
        assert defaultSystemStockageTagRemoved.targetStockageTotalMemory == -1
        assert defaultSystemStockageTagRemoved.targetStockageAvailableMemory == -1
        assert defaultSystemStockageTagRemoved.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageTagRemoved.targetComponentName == ""
        assert defaultSystemStockageTagRemoved.targetComponentType == ""
        assert defaultSystemStockageTagRemoved.targetSystemId == 0
        assert defaultSystemStockageTagRemoved.targetId == 0
        assert defaultSystemStockageTagRemoved.targetClassUuid == ""
        assert defaultSystemStockageTagRemoved.targetClassName == ""
        assert defaultSystemStockageTagRemoved.targetClassId == 0
        assert defaultSystemStockageTagRemoved.targetClassCode == 0
        assert defaultSystemStockageTagRemoved.eventType == "systemStockageTagsEvent"
        assert defaultSystemStockageTagRemoved.event == "system stockage tag removed"
        assert defaultSystemStockageTagRemoved.eventCode == 0
        assert defaultSystemStockageTagRemoved.eventLevel == 0
        assert defaultSystemStockageTagRemoved.classType == "SystemStockageTagRemoved"
        assert defaultSystemStockageTagRemoved.className == "SystemStockageTagRemoved"
        assert defaultSystemStockageTagRemoved.isConform == True

        with self.assertRaises(SystemStockageTagRemoved):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(SystemStockageTagsEvent):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(FolderTagRemoved):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(FolderTagsEvent):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(SystemComponentTagRemoved):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageTagRemoved
        with self.assertRaises(Event):
            raise defaultSystemStockageTagRemoved

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                SystemStockageTagRemoved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageTagRemoved.to_dict()
        createdSystemStockageTagRemoved = SystemStockageTagRemoved.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageTagRemoved, SystemStockageTagRemoved)
        assert createdSystemStockageTagRemoved == self.systemStockageTagRemoved
        assert createdSystemStockageTagRemoved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageTagRemoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagRemoved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageTagRemoved = SystemStockageTagRemoved.__init_from_json__(self.systemStockageTagRemoved.to_json())
        assert isinstance(createdSystemStockageTagRemoved, SystemStockageTagRemoved)
        assert createdSystemStockageTagRemoved == self.systemStockageTagRemoved

        with self.assertRaises(TypeError):
            SystemStockageTagRemoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagRemoved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageTagRemoved = SystemStockageTagRemoved.__init_from_bytes__(self.systemStockageTagRemoved.to_bytes())
        assert isinstance(createdSystemStockageTagRemoved, SystemStockageTagRemoved)
        assert createdSystemStockageTagRemoved == self.systemStockageTagRemoved

        with self.assertRaises(TypeError):
            SystemStockageTagRemoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagRemoved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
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
            setattr(self.systemStockageTagRemoved, attributeName, newValue)
            assert getattr(self.systemStockageTagRemoved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageTagRemoved, attributeName, badValue)
            assert getattr(self.systemStockageTagRemoved, attributeName) == newValue

            self.systemStockageTagRemoved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageTagRemoved, attributeName, newValue)
            self.systemStockageTagRemoved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageTagRemoved.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
            value = getattr(self.systemStockageTagRemoved, attributeName)
            setattr(self.systemStockageTagRemoved, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageTagRemoved, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageTagRemoved.check_attributes_conformity() == False
            assert self.systemStockageTagRemoved.isConform == False
            assert str(self.systemStockageTagRemoved) == NOT_CONFORM_TEXT

            setattr(self.systemStockageTagRemoved, f"_{attributeName}", value)
            assert getattr(self.systemStockageTagRemoved, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageTagRemoved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageTagRemoved.set_target_from_instance(source) == True
        assert self.systemStockageTagRemoved.targetId == 55
        assert self.systemStockageTagRemoved.targetClassUuid == source.uuid
        assert self.systemStockageTagRemoved.targetClassName == source.className
        assert self.systemStockageTagRemoved.targetClassId == 12
        assert self.systemStockageTagRemoved.targetClassCode == 0x120
        assert self.systemStockageTagRemoved.targetComponentName == source.componentName
        assert self.systemStockageTagRemoved.targetComponentType == source.componentType
        assert self.systemStockageTagRemoved.targetSystemId == source.systemId
        assert self.systemStockageTagRemoved.targetFolderPath == source.folderPath
        assert self.systemStockageTagRemoved.targetFolderName == source.folderName
        assert self.systemStockageTagRemoved.targetFolderSize == source.folderSize
        assert self.systemStockageTagRemoved.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagRemoved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagRemoved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagRemoved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagRemoved.set_target_from_instance(badSource) == False
        assert self.systemStockageTagRemoved.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagRemoved.set_target_from_instance(source) == False

        self.systemStockageTagRemoved.lock()
        assert self.systemStockageTagRemoved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageTagRemoved.set_target_from_component(source) == True
        assert self.systemStockageTagRemoved.targetId == 55
        assert self.systemStockageTagRemoved.targetClassUuid == source.uuid
        assert self.systemStockageTagRemoved.targetClassName == source.className
        assert self.systemStockageTagRemoved.targetClassId == 12
        assert self.systemStockageTagRemoved.targetClassCode == 0x120
        assert self.systemStockageTagRemoved.targetComponentName == source.componentName
        assert self.systemStockageTagRemoved.targetComponentType == source.componentType
        assert self.systemStockageTagRemoved.targetSystemId == source.systemId
        assert self.systemStockageTagRemoved.targetFolderPath == source.folderPath
        assert self.systemStockageTagRemoved.targetFolderName == source.folderName
        assert self.systemStockageTagRemoved.targetFolderSize == source.folderSize
        assert self.systemStockageTagRemoved.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagRemoved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagRemoved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagRemoved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagRemoved.set_target_from_component(badSource) == False
        assert self.systemStockageTagRemoved.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagRemoved.set_target_from_component(source) == False

        self.systemStockageTagRemoved.lock()
        assert self.systemStockageTagRemoved.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageTagRemoved.set_target_from_folder(source) == True
        assert self.systemStockageTagRemoved.targetId == 55
        assert self.systemStockageTagRemoved.targetClassUuid == source.uuid
        assert self.systemStockageTagRemoved.targetClassName == source.className
        assert self.systemStockageTagRemoved.targetClassId == 12
        assert self.systemStockageTagRemoved.targetClassCode == 0x120
        assert self.systemStockageTagRemoved.targetComponentName == source.componentName
        assert self.systemStockageTagRemoved.targetComponentType == source.componentType
        assert self.systemStockageTagRemoved.targetSystemId == source.systemId
        assert self.systemStockageTagRemoved.targetFolderPath == source.folderPath
        assert self.systemStockageTagRemoved.targetFolderName == source.folderName
        assert self.systemStockageTagRemoved.targetFolderSize == source.folderSize
        assert self.systemStockageTagRemoved.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagRemoved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagRemoved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagRemoved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagRemoved.set_target_from_folder(badSource) == False
        assert self.systemStockageTagRemoved.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagRemoved.set_target_from_folder(source) == False

        self.systemStockageTagRemoved.lock()
        assert self.systemStockageTagRemoved.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageTagRemoved.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.systemStockageTagRemoved.targetTag == "home"
        assert self.systemStockageTagRemoved.tagAction == "removed"
        assert self.systemStockageTagRemoved.targetFolderPath == "data/new"
        assert self.systemStockageTagRemoved.targetFolderName == "new"
        assert self.systemStockageTagRemoved.targetFolderSize == 200
        assert self.systemStockageTagRemoved.targetFolderFileCount == 13
        assert self.systemStockageTagRemoved.targetStockageTotalMemory == 2000
        assert self.systemStockageTagRemoved.targetStockageAvailableMemory == 100
        assert self.systemStockageTagRemoved.targetStockageUsagePercentage == 95.5
        assert self.systemStockageTagRemoved.targetComponentName == "new component"
        assert self.systemStockageTagRemoved.targetComponentType == "soundCard"
        assert self.systemStockageTagRemoved.targetSystemId == 8
        assert self.systemStockageTagRemoved.targetId == 43
        assert self.systemStockageTagRemoved.targetClassUuid == "new-target-uuid"
        assert self.systemStockageTagRemoved.targetClassName == "NewTarget"
        assert self.systemStockageTagRemoved.targetClassId == 11
        assert self.systemStockageTagRemoved.targetClassCode == 257
        assert self.systemStockageTagRemoved.description == "updated"

        assert self.systemStockageTagRemoved.update({"unknownKey": 1}) == False
        assert self.systemStockageTagRemoved.update("not_a_dict") == False
        assert self.systemStockageTagRemoved.update({"readOnly": True}) == True
        assert self.systemStockageTagRemoved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageTagRemoved.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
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
        assert data["checksum"] == self.systemStockageTagRemoved.checksum
        assert "checksum" not in self.systemStockageTagRemoved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageTagRemoved(readOnly=False)
        assert target.from_dict(self.systemStockageTagRemoved.to_dict()) == True
        assert target == self.systemStockageTagRemoved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageTagRemoved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageTagRemoved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageTagRemoved)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.systemStockageTagRemoved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageTagRemoved.uuid == "restored-uuid"
        assert self.systemStockageTagRemoved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageTagRemoved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageTagRemoved.checksum
        assert self.systemStockageTagRemoved.restore_identity({}) == False
        assert self.systemStockageTagRemoved.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageTagRemoved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageTagRemoved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageTagRemoved.clone()
            assert clone.uuid != self.systemStockageTagRemoved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageTagRemoved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageTagRemoved = self.build_systemStockageTagRemoved(readOnly=True)
        assert lockedSystemStockageTagRemoved.unlock() == True
        assert lockedSystemStockageTagRemoved.instanceVersion == 2
        assert lockedSystemStockageTagRemoved.unlock() == False
        assert lockedSystemStockageTagRemoved.instanceVersion == 2
