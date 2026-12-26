"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsUpdated import *

class Test_systemStockageTagsUpdated_u(unittest.TestCase):
    """
        testing class of the SystemStockageTagsUpdated

            attribute:
                systemStockageTagsUpdated: class to test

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

    def build_systemStockageTagsUpdated(self, readOnly: bool = False):
        return SystemStockageTagsUpdated(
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
            eventType="systemStockageTagsUpdated",
            event="system stockage tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagsUpdated",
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
            self.systemStockageTagsUpdated = self.build_systemStockageTagsUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageTagsUpdated, SystemStockageTagsUpdated)
        assert isinstance(self.systemStockageTagsUpdated, SystemStockageTagsEvent)
        assert isinstance(self.systemStockageTagsUpdated, SystemStockageEvent)
        assert isinstance(self.systemStockageTagsUpdated, FolderTagsUpdated)
        assert isinstance(self.systemStockageTagsUpdated, FolderTagsEvent)
        assert isinstance(self.systemStockageTagsUpdated, FolderEvent)
        assert isinstance(self.systemStockageTagsUpdated, SystemComponentTagsUpdated)
        assert isinstance(self.systemStockageTagsUpdated, SystemComponentTagsEvent)
        assert isinstance(self.systemStockageTagsUpdated, SystemComponentEvent)
        assert isinstance(self.systemStockageTagsUpdated, ClassTagsEvent)
        assert isinstance(self.systemStockageTagsUpdated, ClassEvent)
        assert isinstance(self.systemStockageTagsUpdated, Event)
        assert isinstance(self.systemStockageTagsUpdated, MainClass)
        assert isinstance(self.systemStockageTagsUpdated, Exception)

        assert self.systemStockageTagsUpdated.id == 1
        assert self.systemStockageTagsUpdated.targetTag == "office"
        assert self.systemStockageTagsUpdated.tagAction == "added"
        assert self.systemStockageTagsUpdated.targetFolderPath == "data/disk"
        assert self.systemStockageTagsUpdated.targetFolderName == "disk"
        assert self.systemStockageTagsUpdated.targetFolderSize == 100
        assert self.systemStockageTagsUpdated.targetFolderFileCount == 12
        assert self.systemStockageTagsUpdated.targetStockageTotalMemory == 1000
        assert self.systemStockageTagsUpdated.targetStockageAvailableMemory == 750
        assert self.systemStockageTagsUpdated.targetStockageUsagePercentage == 25.0
        assert self.systemStockageTagsUpdated.targetComponentName == "test component"
        assert self.systemStockageTagsUpdated.targetComponentType == "graphicCard"
        assert self.systemStockageTagsUpdated.targetSystemId == 7
        assert self.systemStockageTagsUpdated.targetId == 42
        assert self.systemStockageTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageTagsUpdated.targetClassName == "TestTarget"
        assert self.systemStockageTagsUpdated.targetClassId == 10
        assert self.systemStockageTagsUpdated.targetClassCode == 256
        assert self.systemStockageTagsUpdated.eventType == "systemStockageTagsUpdated"
        assert self.systemStockageTagsUpdated.event == "system stockage tags updated"
        assert self.systemStockageTagsUpdated.classType == "SystemStockageTagsUpdated"
        assert self.systemStockageTagsUpdated.className == "SystemStockageTagsUpdated"
        assert self.systemStockageTagsUpdated.isConform == True

    def test_creation(self):
        defaultSystemStockageTagsUpdated = SystemStockageTagsUpdated()
        assert defaultSystemStockageTagsUpdated.id == 0
        assert defaultSystemStockageTagsUpdated.readOnly == True
        assert defaultSystemStockageTagsUpdated.targetTag == ""
        assert defaultSystemStockageTagsUpdated.tagAction == "updated"
        assert defaultSystemStockageTagsUpdated.targetFolderPath == ""
        assert defaultSystemStockageTagsUpdated.targetFolderName == ""
        assert defaultSystemStockageTagsUpdated.targetFolderSize == -1
        assert defaultSystemStockageTagsUpdated.targetFolderFileCount == -1
        assert defaultSystemStockageTagsUpdated.targetStockageTotalMemory == -1
        assert defaultSystemStockageTagsUpdated.targetStockageAvailableMemory == -1
        assert defaultSystemStockageTagsUpdated.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageTagsUpdated.targetComponentName == ""
        assert defaultSystemStockageTagsUpdated.targetComponentType == ""
        assert defaultSystemStockageTagsUpdated.targetSystemId == 0
        assert defaultSystemStockageTagsUpdated.targetId == 0
        assert defaultSystemStockageTagsUpdated.targetClassUuid == ""
        assert defaultSystemStockageTagsUpdated.targetClassName == ""
        assert defaultSystemStockageTagsUpdated.targetClassId == 0
        assert defaultSystemStockageTagsUpdated.targetClassCode == 0
        assert defaultSystemStockageTagsUpdated.eventType == "systemStockageTagsEvent"
        assert defaultSystemStockageTagsUpdated.event == "system stockage tags updated"
        assert defaultSystemStockageTagsUpdated.eventCode == 0
        assert defaultSystemStockageTagsUpdated.eventLevel == 0
        assert defaultSystemStockageTagsUpdated.classType == "SystemStockageTagsUpdated"
        assert defaultSystemStockageTagsUpdated.className == "SystemStockageTagsUpdated"
        assert defaultSystemStockageTagsUpdated.isConform == True

        with self.assertRaises(SystemStockageTagsUpdated):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(SystemStockageTagsEvent):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(FolderTagsUpdated):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(FolderTagsEvent):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(SystemComponentTagsUpdated):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageTagsUpdated
        with self.assertRaises(Event):
            raise defaultSystemStockageTagsUpdated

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
                SystemStockageTagsUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageTagsUpdated.to_dict()
        createdSystemStockageTagsUpdated = SystemStockageTagsUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageTagsUpdated, SystemStockageTagsUpdated)
        assert createdSystemStockageTagsUpdated == self.systemStockageTagsUpdated
        assert createdSystemStockageTagsUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageTagsUpdated = SystemStockageTagsUpdated.__init_from_json__(self.systemStockageTagsUpdated.to_json())
        assert isinstance(createdSystemStockageTagsUpdated, SystemStockageTagsUpdated)
        assert createdSystemStockageTagsUpdated == self.systemStockageTagsUpdated

        with self.assertRaises(TypeError):
            SystemStockageTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageTagsUpdated = SystemStockageTagsUpdated.__init_from_bytes__(self.systemStockageTagsUpdated.to_bytes())
        assert isinstance(createdSystemStockageTagsUpdated, SystemStockageTagsUpdated)
        assert createdSystemStockageTagsUpdated == self.systemStockageTagsUpdated

        with self.assertRaises(TypeError):
            SystemStockageTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageTagsUpdated, attributeName, newValue)
            assert getattr(self.systemStockageTagsUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageTagsUpdated, attributeName, badValue)
            assert getattr(self.systemStockageTagsUpdated, attributeName) == newValue

            self.systemStockageTagsUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageTagsUpdated, attributeName, newValue)
            self.systemStockageTagsUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageTagsUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageTagsUpdated, attributeName)
            setattr(self.systemStockageTagsUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageTagsUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageTagsUpdated.check_attributes_conformity() == False
            assert self.systemStockageTagsUpdated.isConform == False
            assert str(self.systemStockageTagsUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemStockageTagsUpdated, f"_{attributeName}", value)
            assert getattr(self.systemStockageTagsUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageTagsUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageTagsUpdated.set_target_from_instance(source) == True
        assert self.systemStockageTagsUpdated.targetId == 55
        assert self.systemStockageTagsUpdated.targetClassUuid == source.uuid
        assert self.systemStockageTagsUpdated.targetClassName == source.className
        assert self.systemStockageTagsUpdated.targetClassId == 12
        assert self.systemStockageTagsUpdated.targetClassCode == 0x120
        assert self.systemStockageTagsUpdated.targetComponentName == source.componentName
        assert self.systemStockageTagsUpdated.targetComponentType == source.componentType
        assert self.systemStockageTagsUpdated.targetSystemId == source.systemId
        assert self.systemStockageTagsUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageTagsUpdated.targetFolderName == source.folderName
        assert self.systemStockageTagsUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageTagsUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsUpdated.set_target_from_instance(badSource) == False
        assert self.systemStockageTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsUpdated.set_target_from_instance(source) == False

        self.systemStockageTagsUpdated.lock()
        assert self.systemStockageTagsUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageTagsUpdated.set_target_from_component(source) == True
        assert self.systemStockageTagsUpdated.targetId == 55
        assert self.systemStockageTagsUpdated.targetClassUuid == source.uuid
        assert self.systemStockageTagsUpdated.targetClassName == source.className
        assert self.systemStockageTagsUpdated.targetClassId == 12
        assert self.systemStockageTagsUpdated.targetClassCode == 0x120
        assert self.systemStockageTagsUpdated.targetComponentName == source.componentName
        assert self.systemStockageTagsUpdated.targetComponentType == source.componentType
        assert self.systemStockageTagsUpdated.targetSystemId == source.systemId
        assert self.systemStockageTagsUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageTagsUpdated.targetFolderName == source.folderName
        assert self.systemStockageTagsUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageTagsUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsUpdated.set_target_from_component(badSource) == False
        assert self.systemStockageTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsUpdated.set_target_from_component(source) == False

        self.systemStockageTagsUpdated.lock()
        assert self.systemStockageTagsUpdated.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageTagsUpdated.set_target_from_folder(source) == True
        assert self.systemStockageTagsUpdated.targetId == 55
        assert self.systemStockageTagsUpdated.targetClassUuid == source.uuid
        assert self.systemStockageTagsUpdated.targetClassName == source.className
        assert self.systemStockageTagsUpdated.targetClassId == 12
        assert self.systemStockageTagsUpdated.targetClassCode == 0x120
        assert self.systemStockageTagsUpdated.targetComponentName == source.componentName
        assert self.systemStockageTagsUpdated.targetComponentType == source.componentType
        assert self.systemStockageTagsUpdated.targetSystemId == source.systemId
        assert self.systemStockageTagsUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageTagsUpdated.targetFolderName == source.folderName
        assert self.systemStockageTagsUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageTagsUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsUpdated.set_target_from_folder(badSource) == False
        assert self.systemStockageTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsUpdated.set_target_from_folder(source) == False

        self.systemStockageTagsUpdated.lock()
        assert self.systemStockageTagsUpdated.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageTagsUpdated.update({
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
        assert self.systemStockageTagsUpdated.targetTag == "home"
        assert self.systemStockageTagsUpdated.tagAction == "removed"
        assert self.systemStockageTagsUpdated.targetFolderPath == "data/new"
        assert self.systemStockageTagsUpdated.targetFolderName == "new"
        assert self.systemStockageTagsUpdated.targetFolderSize == 200
        assert self.systemStockageTagsUpdated.targetFolderFileCount == 13
        assert self.systemStockageTagsUpdated.targetStockageTotalMemory == 2000
        assert self.systemStockageTagsUpdated.targetStockageAvailableMemory == 100
        assert self.systemStockageTagsUpdated.targetStockageUsagePercentage == 95.5
        assert self.systemStockageTagsUpdated.targetComponentName == "new component"
        assert self.systemStockageTagsUpdated.targetComponentType == "soundCard"
        assert self.systemStockageTagsUpdated.targetSystemId == 8
        assert self.systemStockageTagsUpdated.targetId == 43
        assert self.systemStockageTagsUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemStockageTagsUpdated.targetClassName == "NewTarget"
        assert self.systemStockageTagsUpdated.targetClassId == 11
        assert self.systemStockageTagsUpdated.targetClassCode == 257
        assert self.systemStockageTagsUpdated.description == "updated"

        assert self.systemStockageTagsUpdated.update({"unknownKey": 1}) == False
        assert self.systemStockageTagsUpdated.update("not_a_dict") == False
        assert self.systemStockageTagsUpdated.update({"readOnly": True}) == True
        assert self.systemStockageTagsUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageTagsUpdated.to_dict()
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
        assert data["checksum"] == self.systemStockageTagsUpdated.checksum
        assert "checksum" not in self.systemStockageTagsUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageTagsUpdated(readOnly=False)
        assert target.from_dict(self.systemStockageTagsUpdated.to_dict()) == True
        assert target == self.systemStockageTagsUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageTagsUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageTagsUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageTagsUpdated)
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
        assert self.systemStockageTagsUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageTagsUpdated.uuid == "restored-uuid"
        assert self.systemStockageTagsUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageTagsUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageTagsUpdated.checksum
        assert self.systemStockageTagsUpdated.restore_identity({}) == False
        assert self.systemStockageTagsUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageTagsUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageTagsUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageTagsUpdated.clone()
            assert clone.uuid != self.systemStockageTagsUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageTagsUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageTagsUpdated = self.build_systemStockageTagsUpdated(readOnly=True)
        assert lockedSystemStockageTagsUpdated.unlock() == True
        assert lockedSystemStockageTagsUpdated.instanceVersion == 2
        assert lockedSystemStockageTagsUpdated.unlock() == False
        assert lockedSystemStockageTagsUpdated.instanceVersion == 2
