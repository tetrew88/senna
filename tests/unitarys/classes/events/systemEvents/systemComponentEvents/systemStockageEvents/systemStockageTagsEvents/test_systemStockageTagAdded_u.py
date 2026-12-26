"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagAdded import *

class Test_systemStockageTagAdded_u(unittest.TestCase):
    """
        testing class of the SystemStockageTagAdded

            attribute:
                systemStockageTagAdded: class to test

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

    def build_systemStockageTagAdded(self, readOnly: bool = False):
        return SystemStockageTagAdded(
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
            eventType="systemStockageTagAdded",
            event="system stockage tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagAdded",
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
            self.systemStockageTagAdded = self.build_systemStockageTagAdded()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageTagAdded, SystemStockageTagAdded)
        assert isinstance(self.systemStockageTagAdded, SystemStockageTagsEvent)
        assert isinstance(self.systemStockageTagAdded, SystemStockageEvent)
        assert isinstance(self.systemStockageTagAdded, FolderTagAdded)
        assert isinstance(self.systemStockageTagAdded, FolderTagsEvent)
        assert isinstance(self.systemStockageTagAdded, FolderEvent)
        assert isinstance(self.systemStockageTagAdded, SystemComponentTagAdded)
        assert isinstance(self.systemStockageTagAdded, SystemComponentTagsEvent)
        assert isinstance(self.systemStockageTagAdded, SystemComponentEvent)
        assert isinstance(self.systemStockageTagAdded, ClassTagsEvent)
        assert isinstance(self.systemStockageTagAdded, ClassEvent)
        assert isinstance(self.systemStockageTagAdded, Event)
        assert isinstance(self.systemStockageTagAdded, MainClass)
        assert isinstance(self.systemStockageTagAdded, Exception)

        assert self.systemStockageTagAdded.id == 1
        assert self.systemStockageTagAdded.targetTag == "office"
        assert self.systemStockageTagAdded.tagAction == "added"
        assert self.systemStockageTagAdded.targetFolderPath == "data/disk"
        assert self.systemStockageTagAdded.targetFolderName == "disk"
        assert self.systemStockageTagAdded.targetFolderSize == 100
        assert self.systemStockageTagAdded.targetFolderFileCount == 12
        assert self.systemStockageTagAdded.targetStockageTotalMemory == 1000
        assert self.systemStockageTagAdded.targetStockageAvailableMemory == 750
        assert self.systemStockageTagAdded.targetStockageUsagePercentage == 25.0
        assert self.systemStockageTagAdded.targetComponentName == "test component"
        assert self.systemStockageTagAdded.targetComponentType == "graphicCard"
        assert self.systemStockageTagAdded.targetSystemId == 7
        assert self.systemStockageTagAdded.targetId == 42
        assert self.systemStockageTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageTagAdded.targetClassName == "TestTarget"
        assert self.systemStockageTagAdded.targetClassId == 10
        assert self.systemStockageTagAdded.targetClassCode == 256
        assert self.systemStockageTagAdded.eventType == "systemStockageTagAdded"
        assert self.systemStockageTagAdded.event == "system stockage tag added"
        assert self.systemStockageTagAdded.classType == "SystemStockageTagAdded"
        assert self.systemStockageTagAdded.className == "SystemStockageTagAdded"
        assert self.systemStockageTagAdded.isConform == True

    def test_creation(self):
        defaultSystemStockageTagAdded = SystemStockageTagAdded()
        assert defaultSystemStockageTagAdded.id == 0
        assert defaultSystemStockageTagAdded.readOnly == True
        assert defaultSystemStockageTagAdded.targetTag == ""
        assert defaultSystemStockageTagAdded.tagAction == "added"
        assert defaultSystemStockageTagAdded.targetFolderPath == ""
        assert defaultSystemStockageTagAdded.targetFolderName == ""
        assert defaultSystemStockageTagAdded.targetFolderSize == -1
        assert defaultSystemStockageTagAdded.targetFolderFileCount == -1
        assert defaultSystemStockageTagAdded.targetStockageTotalMemory == -1
        assert defaultSystemStockageTagAdded.targetStockageAvailableMemory == -1
        assert defaultSystemStockageTagAdded.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageTagAdded.targetComponentName == ""
        assert defaultSystemStockageTagAdded.targetComponentType == ""
        assert defaultSystemStockageTagAdded.targetSystemId == 0
        assert defaultSystemStockageTagAdded.targetId == 0
        assert defaultSystemStockageTagAdded.targetClassUuid == ""
        assert defaultSystemStockageTagAdded.targetClassName == ""
        assert defaultSystemStockageTagAdded.targetClassId == 0
        assert defaultSystemStockageTagAdded.targetClassCode == 0
        assert defaultSystemStockageTagAdded.eventType == "systemStockageTagsEvent"
        assert defaultSystemStockageTagAdded.event == "system stockage tag added"
        assert defaultSystemStockageTagAdded.eventCode == 0
        assert defaultSystemStockageTagAdded.eventLevel == 0
        assert defaultSystemStockageTagAdded.classType == "SystemStockageTagAdded"
        assert defaultSystemStockageTagAdded.className == "SystemStockageTagAdded"
        assert defaultSystemStockageTagAdded.isConform == True

        with self.assertRaises(SystemStockageTagAdded):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(SystemStockageTagsEvent):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(FolderTagAdded):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(FolderTagsEvent):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(SystemComponentTagAdded):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageTagAdded
        with self.assertRaises(Event):
            raise defaultSystemStockageTagAdded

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
                SystemStockageTagAdded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageTagAdded.to_dict()
        createdSystemStockageTagAdded = SystemStockageTagAdded.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageTagAdded, SystemStockageTagAdded)
        assert createdSystemStockageTagAdded == self.systemStockageTagAdded
        assert createdSystemStockageTagAdded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageTagAdded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagAdded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageTagAdded = SystemStockageTagAdded.__init_from_json__(self.systemStockageTagAdded.to_json())
        assert isinstance(createdSystemStockageTagAdded, SystemStockageTagAdded)
        assert createdSystemStockageTagAdded == self.systemStockageTagAdded

        with self.assertRaises(TypeError):
            SystemStockageTagAdded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagAdded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageTagAdded = SystemStockageTagAdded.__init_from_bytes__(self.systemStockageTagAdded.to_bytes())
        assert isinstance(createdSystemStockageTagAdded, SystemStockageTagAdded)
        assert createdSystemStockageTagAdded == self.systemStockageTagAdded

        with self.assertRaises(TypeError):
            SystemStockageTagAdded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagAdded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageTagAdded, attributeName, newValue)
            assert getattr(self.systemStockageTagAdded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageTagAdded, attributeName, badValue)
            assert getattr(self.systemStockageTagAdded, attributeName) == newValue

            self.systemStockageTagAdded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageTagAdded, attributeName, newValue)
            self.systemStockageTagAdded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageTagAdded.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageTagAdded, attributeName)
            setattr(self.systemStockageTagAdded, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageTagAdded, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageTagAdded.check_attributes_conformity() == False
            assert self.systemStockageTagAdded.isConform == False
            assert str(self.systemStockageTagAdded) == NOT_CONFORM_TEXT

            setattr(self.systemStockageTagAdded, f"_{attributeName}", value)
            assert getattr(self.systemStockageTagAdded, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageTagAdded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageTagAdded.set_target_from_instance(source) == True
        assert self.systemStockageTagAdded.targetId == 55
        assert self.systemStockageTagAdded.targetClassUuid == source.uuid
        assert self.systemStockageTagAdded.targetClassName == source.className
        assert self.systemStockageTagAdded.targetClassId == 12
        assert self.systemStockageTagAdded.targetClassCode == 0x120
        assert self.systemStockageTagAdded.targetComponentName == source.componentName
        assert self.systemStockageTagAdded.targetComponentType == source.componentType
        assert self.systemStockageTagAdded.targetSystemId == source.systemId
        assert self.systemStockageTagAdded.targetFolderPath == source.folderPath
        assert self.systemStockageTagAdded.targetFolderName == source.folderName
        assert self.systemStockageTagAdded.targetFolderSize == source.folderSize
        assert self.systemStockageTagAdded.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagAdded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagAdded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagAdded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagAdded.set_target_from_instance(badSource) == False
        assert self.systemStockageTagAdded.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagAdded.set_target_from_instance(source) == False

        self.systemStockageTagAdded.lock()
        assert self.systemStockageTagAdded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageTagAdded.set_target_from_component(source) == True
        assert self.systemStockageTagAdded.targetId == 55
        assert self.systemStockageTagAdded.targetClassUuid == source.uuid
        assert self.systemStockageTagAdded.targetClassName == source.className
        assert self.systemStockageTagAdded.targetClassId == 12
        assert self.systemStockageTagAdded.targetClassCode == 0x120
        assert self.systemStockageTagAdded.targetComponentName == source.componentName
        assert self.systemStockageTagAdded.targetComponentType == source.componentType
        assert self.systemStockageTagAdded.targetSystemId == source.systemId
        assert self.systemStockageTagAdded.targetFolderPath == source.folderPath
        assert self.systemStockageTagAdded.targetFolderName == source.folderName
        assert self.systemStockageTagAdded.targetFolderSize == source.folderSize
        assert self.systemStockageTagAdded.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagAdded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagAdded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagAdded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagAdded.set_target_from_component(badSource) == False
        assert self.systemStockageTagAdded.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagAdded.set_target_from_component(source) == False

        self.systemStockageTagAdded.lock()
        assert self.systemStockageTagAdded.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageTagAdded.set_target_from_folder(source) == True
        assert self.systemStockageTagAdded.targetId == 55
        assert self.systemStockageTagAdded.targetClassUuid == source.uuid
        assert self.systemStockageTagAdded.targetClassName == source.className
        assert self.systemStockageTagAdded.targetClassId == 12
        assert self.systemStockageTagAdded.targetClassCode == 0x120
        assert self.systemStockageTagAdded.targetComponentName == source.componentName
        assert self.systemStockageTagAdded.targetComponentType == source.componentType
        assert self.systemStockageTagAdded.targetSystemId == source.systemId
        assert self.systemStockageTagAdded.targetFolderPath == source.folderPath
        assert self.systemStockageTagAdded.targetFolderName == source.folderName
        assert self.systemStockageTagAdded.targetFolderSize == source.folderSize
        assert self.systemStockageTagAdded.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagAdded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagAdded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagAdded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagAdded.set_target_from_folder(badSource) == False
        assert self.systemStockageTagAdded.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagAdded.set_target_from_folder(source) == False

        self.systemStockageTagAdded.lock()
        assert self.systemStockageTagAdded.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageTagAdded.update({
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
        assert self.systemStockageTagAdded.targetTag == "home"
        assert self.systemStockageTagAdded.tagAction == "removed"
        assert self.systemStockageTagAdded.targetFolderPath == "data/new"
        assert self.systemStockageTagAdded.targetFolderName == "new"
        assert self.systemStockageTagAdded.targetFolderSize == 200
        assert self.systemStockageTagAdded.targetFolderFileCount == 13
        assert self.systemStockageTagAdded.targetStockageTotalMemory == 2000
        assert self.systemStockageTagAdded.targetStockageAvailableMemory == 100
        assert self.systemStockageTagAdded.targetStockageUsagePercentage == 95.5
        assert self.systemStockageTagAdded.targetComponentName == "new component"
        assert self.systemStockageTagAdded.targetComponentType == "soundCard"
        assert self.systemStockageTagAdded.targetSystemId == 8
        assert self.systemStockageTagAdded.targetId == 43
        assert self.systemStockageTagAdded.targetClassUuid == "new-target-uuid"
        assert self.systemStockageTagAdded.targetClassName == "NewTarget"
        assert self.systemStockageTagAdded.targetClassId == 11
        assert self.systemStockageTagAdded.targetClassCode == 257
        assert self.systemStockageTagAdded.description == "updated"

        assert self.systemStockageTagAdded.update({"unknownKey": 1}) == False
        assert self.systemStockageTagAdded.update("not_a_dict") == False
        assert self.systemStockageTagAdded.update({"readOnly": True}) == True
        assert self.systemStockageTagAdded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageTagAdded.to_dict()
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
        assert data["checksum"] == self.systemStockageTagAdded.checksum
        assert "checksum" not in self.systemStockageTagAdded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageTagAdded(readOnly=False)
        assert target.from_dict(self.systemStockageTagAdded.to_dict()) == True
        assert target == self.systemStockageTagAdded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageTagAdded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageTagAdded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageTagAdded)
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
        assert self.systemStockageTagAdded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageTagAdded.uuid == "restored-uuid"
        assert self.systemStockageTagAdded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageTagAdded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageTagAdded.checksum
        assert self.systemStockageTagAdded.restore_identity({}) == False
        assert self.systemStockageTagAdded.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageTagAdded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageTagAdded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageTagAdded.clone()
            assert clone.uuid != self.systemStockageTagAdded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageTagAdded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageTagAdded = self.build_systemStockageTagAdded(readOnly=True)
        assert lockedSystemStockageTagAdded.unlock() == True
        assert lockedSystemStockageTagAdded.instanceVersion == 2
        assert lockedSystemStockageTagAdded.unlock() == False
        assert lockedSystemStockageTagAdded.instanceVersion == 2
