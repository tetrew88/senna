"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageDescriptionUpdated import *

class Test_systemStockageDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the SystemStockageDescriptionUpdated

            attribute:
                systemStockageDescriptionUpdated: class to test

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

    def build_systemStockageDescriptionUpdated(self, readOnly: bool = False):
        return SystemStockageDescriptionUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="systemStockageDescriptionUpdated",
            event="system stockage description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageDescriptionUpdated",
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
            self.systemStockageDescriptionUpdated = self.build_systemStockageDescriptionUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageDescriptionUpdated, SystemStockageDescriptionUpdated)
        assert isinstance(self.systemStockageDescriptionUpdated, SystemStockageMetadataEvent)
        assert isinstance(self.systemStockageDescriptionUpdated, SystemStockageEvent)
        assert isinstance(self.systemStockageDescriptionUpdated, FolderDescriptionUpdated)
        assert isinstance(self.systemStockageDescriptionUpdated, FolderMetadataEvent)
        assert isinstance(self.systemStockageDescriptionUpdated, FolderEvent)
        assert isinstance(self.systemStockageDescriptionUpdated, SystemComponentDescriptionUpdated)
        assert isinstance(self.systemStockageDescriptionUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.systemStockageDescriptionUpdated, SystemComponentEvent)
        assert isinstance(self.systemStockageDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.systemStockageDescriptionUpdated, ClassEvent)
        assert isinstance(self.systemStockageDescriptionUpdated, Event)
        assert isinstance(self.systemStockageDescriptionUpdated, MainClass)
        assert isinstance(self.systemStockageDescriptionUpdated, Exception)

        assert self.systemStockageDescriptionUpdated.id == 1
        assert self.systemStockageDescriptionUpdated.modifiedKeys == ["description"]
        assert self.systemStockageDescriptionUpdated.metadataField == "description"
        assert self.systemStockageDescriptionUpdated.targetFolderPath == "data/disk"
        assert self.systemStockageDescriptionUpdated.targetFolderName == "disk"
        assert self.systemStockageDescriptionUpdated.targetFolderSize == 100
        assert self.systemStockageDescriptionUpdated.targetFolderFileCount == 12
        assert self.systemStockageDescriptionUpdated.targetStockageTotalMemory == 1000
        assert self.systemStockageDescriptionUpdated.targetStockageAvailableMemory == 750
        assert self.systemStockageDescriptionUpdated.targetStockageUsagePercentage == 25.0
        assert self.systemStockageDescriptionUpdated.targetComponentName == "test component"
        assert self.systemStockageDescriptionUpdated.targetComponentType == "graphicCard"
        assert self.systemStockageDescriptionUpdated.targetSystemId == 7
        assert self.systemStockageDescriptionUpdated.targetId == 42
        assert self.systemStockageDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageDescriptionUpdated.targetClassName == "TestTarget"
        assert self.systemStockageDescriptionUpdated.targetClassId == 10
        assert self.systemStockageDescriptionUpdated.targetClassCode == 256
        assert self.systemStockageDescriptionUpdated.eventType == "systemStockageDescriptionUpdated"
        assert self.systemStockageDescriptionUpdated.event == "system stockage description updated"
        assert self.systemStockageDescriptionUpdated.classType == "SystemStockageDescriptionUpdated"
        assert self.systemStockageDescriptionUpdated.className == "SystemStockageDescriptionUpdated"
        assert self.systemStockageDescriptionUpdated.isConform == True

    def test_creation(self):
        defaultSystemStockageDescriptionUpdated = SystemStockageDescriptionUpdated()
        assert defaultSystemStockageDescriptionUpdated.id == 0
        assert defaultSystemStockageDescriptionUpdated.readOnly == True
        assert defaultSystemStockageDescriptionUpdated.modifiedKeys == []
        assert defaultSystemStockageDescriptionUpdated.metadataField == "description"
        assert defaultSystemStockageDescriptionUpdated.targetFolderPath == ""
        assert defaultSystemStockageDescriptionUpdated.targetFolderName == ""
        assert defaultSystemStockageDescriptionUpdated.targetFolderSize == -1
        assert defaultSystemStockageDescriptionUpdated.targetFolderFileCount == -1
        assert defaultSystemStockageDescriptionUpdated.targetStockageTotalMemory == -1
        assert defaultSystemStockageDescriptionUpdated.targetStockageAvailableMemory == -1
        assert defaultSystemStockageDescriptionUpdated.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageDescriptionUpdated.targetComponentName == ""
        assert defaultSystemStockageDescriptionUpdated.targetComponentType == ""
        assert defaultSystemStockageDescriptionUpdated.targetSystemId == 0
        assert defaultSystemStockageDescriptionUpdated.targetId == 0
        assert defaultSystemStockageDescriptionUpdated.targetClassUuid == ""
        assert defaultSystemStockageDescriptionUpdated.targetClassName == ""
        assert defaultSystemStockageDescriptionUpdated.targetClassId == 0
        assert defaultSystemStockageDescriptionUpdated.targetClassCode == 0
        assert defaultSystemStockageDescriptionUpdated.eventType == "systemStockageMetadataEvent"
        assert defaultSystemStockageDescriptionUpdated.event == "system stockage description updated"
        assert defaultSystemStockageDescriptionUpdated.eventCode == 0
        assert defaultSystemStockageDescriptionUpdated.eventLevel == 0
        assert defaultSystemStockageDescriptionUpdated.classType == "SystemStockageDescriptionUpdated"
        assert defaultSystemStockageDescriptionUpdated.className == "SystemStockageDescriptionUpdated"
        assert defaultSystemStockageDescriptionUpdated.isConform == True

        with self.assertRaises(SystemStockageDescriptionUpdated):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(FolderDescriptionUpdated):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageDescriptionUpdated
        with self.assertRaises(Event):
            raise defaultSystemStockageDescriptionUpdated

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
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
                SystemStockageDescriptionUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageDescriptionUpdated.to_dict()
        createdSystemStockageDescriptionUpdated = SystemStockageDescriptionUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageDescriptionUpdated, SystemStockageDescriptionUpdated)
        assert createdSystemStockageDescriptionUpdated == self.systemStockageDescriptionUpdated
        assert createdSystemStockageDescriptionUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageDescriptionUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageDescriptionUpdated = SystemStockageDescriptionUpdated.__init_from_json__(self.systemStockageDescriptionUpdated.to_json())
        assert isinstance(createdSystemStockageDescriptionUpdated, SystemStockageDescriptionUpdated)
        assert createdSystemStockageDescriptionUpdated == self.systemStockageDescriptionUpdated

        with self.assertRaises(TypeError):
            SystemStockageDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageDescriptionUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageDescriptionUpdated = SystemStockageDescriptionUpdated.__init_from_bytes__(self.systemStockageDescriptionUpdated.to_bytes())
        assert isinstance(createdSystemStockageDescriptionUpdated, SystemStockageDescriptionUpdated)
        assert createdSystemStockageDescriptionUpdated == self.systemStockageDescriptionUpdated

        with self.assertRaises(TypeError):
            SystemStockageDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageDescriptionUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("modifiedKeys", ["tags"], "bad_list"),
            ("metadataField", "tags", 123),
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
            setattr(self.systemStockageDescriptionUpdated, attributeName, newValue)
            assert getattr(self.systemStockageDescriptionUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageDescriptionUpdated, attributeName, badValue)
            assert getattr(self.systemStockageDescriptionUpdated, attributeName) == newValue

            self.systemStockageDescriptionUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageDescriptionUpdated, attributeName, newValue)
            self.systemStockageDescriptionUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageDescriptionUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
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
            value = getattr(self.systemStockageDescriptionUpdated, attributeName)
            setattr(self.systemStockageDescriptionUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageDescriptionUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageDescriptionUpdated.check_attributes_conformity() == False
            assert self.systemStockageDescriptionUpdated.isConform == False
            assert str(self.systemStockageDescriptionUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemStockageDescriptionUpdated, f"_{attributeName}", value)
            assert getattr(self.systemStockageDescriptionUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageDescriptionUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageDescriptionUpdated.set_target_from_instance(source) == True
        assert self.systemStockageDescriptionUpdated.targetId == 55
        assert self.systemStockageDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemStockageDescriptionUpdated.targetClassName == source.className
        assert self.systemStockageDescriptionUpdated.targetClassId == 12
        assert self.systemStockageDescriptionUpdated.targetClassCode == 0x120
        assert self.systemStockageDescriptionUpdated.targetComponentName == source.componentName
        assert self.systemStockageDescriptionUpdated.targetComponentType == source.componentType
        assert self.systemStockageDescriptionUpdated.targetSystemId == source.systemId
        assert self.systemStockageDescriptionUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageDescriptionUpdated.targetFolderName == source.folderName
        assert self.systemStockageDescriptionUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageDescriptionUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDescriptionUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDescriptionUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDescriptionUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDescriptionUpdated.set_target_from_instance(badSource) == False
        assert self.systemStockageDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageDescriptionUpdated.set_target_from_instance(source) == False

        self.systemStockageDescriptionUpdated.lock()
        assert self.systemStockageDescriptionUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageDescriptionUpdated.set_target_from_component(source) == True
        assert self.systemStockageDescriptionUpdated.targetId == 55
        assert self.systemStockageDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemStockageDescriptionUpdated.targetClassName == source.className
        assert self.systemStockageDescriptionUpdated.targetClassId == 12
        assert self.systemStockageDescriptionUpdated.targetClassCode == 0x120
        assert self.systemStockageDescriptionUpdated.targetComponentName == source.componentName
        assert self.systemStockageDescriptionUpdated.targetComponentType == source.componentType
        assert self.systemStockageDescriptionUpdated.targetSystemId == source.systemId
        assert self.systemStockageDescriptionUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageDescriptionUpdated.targetFolderName == source.folderName
        assert self.systemStockageDescriptionUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageDescriptionUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDescriptionUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDescriptionUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDescriptionUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDescriptionUpdated.set_target_from_component(badSource) == False
        assert self.systemStockageDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageDescriptionUpdated.set_target_from_component(source) == False

        self.systemStockageDescriptionUpdated.lock()
        assert self.systemStockageDescriptionUpdated.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageDescriptionUpdated.set_target_from_folder(source) == True
        assert self.systemStockageDescriptionUpdated.targetId == 55
        assert self.systemStockageDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemStockageDescriptionUpdated.targetClassName == source.className
        assert self.systemStockageDescriptionUpdated.targetClassId == 12
        assert self.systemStockageDescriptionUpdated.targetClassCode == 0x120
        assert self.systemStockageDescriptionUpdated.targetComponentName == source.componentName
        assert self.systemStockageDescriptionUpdated.targetComponentType == source.componentType
        assert self.systemStockageDescriptionUpdated.targetSystemId == source.systemId
        assert self.systemStockageDescriptionUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageDescriptionUpdated.targetFolderName == source.folderName
        assert self.systemStockageDescriptionUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageDescriptionUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDescriptionUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDescriptionUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDescriptionUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDescriptionUpdated.set_target_from_folder(badSource) == False
        assert self.systemStockageDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageDescriptionUpdated.set_target_from_folder(source) == False

        self.systemStockageDescriptionUpdated.lock()
        assert self.systemStockageDescriptionUpdated.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageDescriptionUpdated.update({
            "modifiedKeys": ["tags"],
            "metadataField": "tags",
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
        assert self.systemStockageDescriptionUpdated.modifiedKeys == ["tags"]
        assert self.systemStockageDescriptionUpdated.metadataField == "tags"
        assert self.systemStockageDescriptionUpdated.targetFolderPath == "data/new"
        assert self.systemStockageDescriptionUpdated.targetFolderName == "new"
        assert self.systemStockageDescriptionUpdated.targetFolderSize == 200
        assert self.systemStockageDescriptionUpdated.targetFolderFileCount == 13
        assert self.systemStockageDescriptionUpdated.targetStockageTotalMemory == 2000
        assert self.systemStockageDescriptionUpdated.targetStockageAvailableMemory == 100
        assert self.systemStockageDescriptionUpdated.targetStockageUsagePercentage == 95.5
        assert self.systemStockageDescriptionUpdated.targetComponentName == "new component"
        assert self.systemStockageDescriptionUpdated.targetComponentType == "soundCard"
        assert self.systemStockageDescriptionUpdated.targetSystemId == 8
        assert self.systemStockageDescriptionUpdated.targetId == 43
        assert self.systemStockageDescriptionUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemStockageDescriptionUpdated.targetClassName == "NewTarget"
        assert self.systemStockageDescriptionUpdated.targetClassId == 11
        assert self.systemStockageDescriptionUpdated.targetClassCode == 257
        assert self.systemStockageDescriptionUpdated.description == "updated"

        assert self.systemStockageDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.systemStockageDescriptionUpdated.update("not_a_dict") == False
        assert self.systemStockageDescriptionUpdated.update({"readOnly": True}) == True
        assert self.systemStockageDescriptionUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageDescriptionUpdated.to_dict()
        assert data["modifiedKeys"] == ["description"]
        assert data["metadataField"] == "description"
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
        assert data["checksum"] == self.systemStockageDescriptionUpdated.checksum
        assert "checksum" not in self.systemStockageDescriptionUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageDescriptionUpdated(readOnly=False)
        assert target.from_dict(self.systemStockageDescriptionUpdated.to_dict()) == True
        assert target == self.systemStockageDescriptionUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageDescriptionUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageDescriptionUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageDescriptionUpdated)
        assert "metadataField: description" in text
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
        assert self.systemStockageDescriptionUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageDescriptionUpdated.uuid == "restored-uuid"
        assert self.systemStockageDescriptionUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageDescriptionUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageDescriptionUpdated.checksum
        assert self.systemStockageDescriptionUpdated.restore_identity({}) == False
        assert self.systemStockageDescriptionUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageDescriptionUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageDescriptionUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageDescriptionUpdated.clone()
            assert clone.uuid != self.systemStockageDescriptionUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageDescriptionUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageDescriptionUpdated = self.build_systemStockageDescriptionUpdated(readOnly=True)
        assert lockedSystemStockageDescriptionUpdated.unlock() == True
        assert lockedSystemStockageDescriptionUpdated.instanceVersion == 2
        assert lockedSystemStockageDescriptionUpdated.unlock() == False
        assert lockedSystemStockageDescriptionUpdated.instanceVersion == 2
