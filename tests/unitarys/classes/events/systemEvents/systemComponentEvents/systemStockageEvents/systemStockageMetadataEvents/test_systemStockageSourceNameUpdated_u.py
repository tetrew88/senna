"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageSourceNameUpdated import *

class Test_systemStockageSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the SystemStockageSourceNameUpdated

            attribute:
                systemStockageSourceNameUpdated: class to test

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

    def build_systemStockageSourceNameUpdated(self, readOnly: bool = False):
        return SystemStockageSourceNameUpdated(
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
            eventType="systemStockageSourceNameUpdated",
            event="system stockage source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageSourceNameUpdated",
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
            self.systemStockageSourceNameUpdated = self.build_systemStockageSourceNameUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageSourceNameUpdated, SystemStockageSourceNameUpdated)
        assert isinstance(self.systemStockageSourceNameUpdated, SystemStockageMetadataEvent)
        assert isinstance(self.systemStockageSourceNameUpdated, SystemStockageEvent)
        assert isinstance(self.systemStockageSourceNameUpdated, FolderSourceNameUpdated)
        assert isinstance(self.systemStockageSourceNameUpdated, FolderMetadataEvent)
        assert isinstance(self.systemStockageSourceNameUpdated, FolderEvent)
        assert isinstance(self.systemStockageSourceNameUpdated, SystemComponentSourceNameUpdated)
        assert isinstance(self.systemStockageSourceNameUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.systemStockageSourceNameUpdated, SystemComponentEvent)
        assert isinstance(self.systemStockageSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.systemStockageSourceNameUpdated, ClassEvent)
        assert isinstance(self.systemStockageSourceNameUpdated, Event)
        assert isinstance(self.systemStockageSourceNameUpdated, MainClass)
        assert isinstance(self.systemStockageSourceNameUpdated, Exception)

        assert self.systemStockageSourceNameUpdated.id == 1
        assert self.systemStockageSourceNameUpdated.modifiedKeys == ["description"]
        assert self.systemStockageSourceNameUpdated.metadataField == "description"
        assert self.systemStockageSourceNameUpdated.targetFolderPath == "data/disk"
        assert self.systemStockageSourceNameUpdated.targetFolderName == "disk"
        assert self.systemStockageSourceNameUpdated.targetFolderSize == 100
        assert self.systemStockageSourceNameUpdated.targetFolderFileCount == 12
        assert self.systemStockageSourceNameUpdated.targetStockageTotalMemory == 1000
        assert self.systemStockageSourceNameUpdated.targetStockageAvailableMemory == 750
        assert self.systemStockageSourceNameUpdated.targetStockageUsagePercentage == 25.0
        assert self.systemStockageSourceNameUpdated.targetComponentName == "test component"
        assert self.systemStockageSourceNameUpdated.targetComponentType == "graphicCard"
        assert self.systemStockageSourceNameUpdated.targetSystemId == 7
        assert self.systemStockageSourceNameUpdated.targetId == 42
        assert self.systemStockageSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageSourceNameUpdated.targetClassName == "TestTarget"
        assert self.systemStockageSourceNameUpdated.targetClassId == 10
        assert self.systemStockageSourceNameUpdated.targetClassCode == 256
        assert self.systemStockageSourceNameUpdated.eventType == "systemStockageSourceNameUpdated"
        assert self.systemStockageSourceNameUpdated.event == "system stockage source name updated"
        assert self.systemStockageSourceNameUpdated.classType == "SystemStockageSourceNameUpdated"
        assert self.systemStockageSourceNameUpdated.className == "SystemStockageSourceNameUpdated"
        assert self.systemStockageSourceNameUpdated.isConform == True

    def test_creation(self):
        defaultSystemStockageSourceNameUpdated = SystemStockageSourceNameUpdated()
        assert defaultSystemStockageSourceNameUpdated.id == 0
        assert defaultSystemStockageSourceNameUpdated.readOnly == True
        assert defaultSystemStockageSourceNameUpdated.modifiedKeys == []
        assert defaultSystemStockageSourceNameUpdated.metadataField == "sourceName"
        assert defaultSystemStockageSourceNameUpdated.targetFolderPath == ""
        assert defaultSystemStockageSourceNameUpdated.targetFolderName == ""
        assert defaultSystemStockageSourceNameUpdated.targetFolderSize == -1
        assert defaultSystemStockageSourceNameUpdated.targetFolderFileCount == -1
        assert defaultSystemStockageSourceNameUpdated.targetStockageTotalMemory == -1
        assert defaultSystemStockageSourceNameUpdated.targetStockageAvailableMemory == -1
        assert defaultSystemStockageSourceNameUpdated.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageSourceNameUpdated.targetComponentName == ""
        assert defaultSystemStockageSourceNameUpdated.targetComponentType == ""
        assert defaultSystemStockageSourceNameUpdated.targetSystemId == 0
        assert defaultSystemStockageSourceNameUpdated.targetId == 0
        assert defaultSystemStockageSourceNameUpdated.targetClassUuid == ""
        assert defaultSystemStockageSourceNameUpdated.targetClassName == ""
        assert defaultSystemStockageSourceNameUpdated.targetClassId == 0
        assert defaultSystemStockageSourceNameUpdated.targetClassCode == 0
        assert defaultSystemStockageSourceNameUpdated.eventType == "systemStockageMetadataEvent"
        assert defaultSystemStockageSourceNameUpdated.event == "system stockage source name updated"
        assert defaultSystemStockageSourceNameUpdated.eventCode == 0
        assert defaultSystemStockageSourceNameUpdated.eventLevel == 0
        assert defaultSystemStockageSourceNameUpdated.classType == "SystemStockageSourceNameUpdated"
        assert defaultSystemStockageSourceNameUpdated.className == "SystemStockageSourceNameUpdated"
        assert defaultSystemStockageSourceNameUpdated.isConform == True

        with self.assertRaises(SystemStockageSourceNameUpdated):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(FolderSourceNameUpdated):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(SystemComponentSourceNameUpdated):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageSourceNameUpdated
        with self.assertRaises(Event):
            raise defaultSystemStockageSourceNameUpdated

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
                SystemStockageSourceNameUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageSourceNameUpdated.to_dict()
        createdSystemStockageSourceNameUpdated = SystemStockageSourceNameUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageSourceNameUpdated, SystemStockageSourceNameUpdated)
        assert createdSystemStockageSourceNameUpdated == self.systemStockageSourceNameUpdated
        assert createdSystemStockageSourceNameUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageSourceNameUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageSourceNameUpdated = SystemStockageSourceNameUpdated.__init_from_json__(self.systemStockageSourceNameUpdated.to_json())
        assert isinstance(createdSystemStockageSourceNameUpdated, SystemStockageSourceNameUpdated)
        assert createdSystemStockageSourceNameUpdated == self.systemStockageSourceNameUpdated

        with self.assertRaises(TypeError):
            SystemStockageSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageSourceNameUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageSourceNameUpdated = SystemStockageSourceNameUpdated.__init_from_bytes__(self.systemStockageSourceNameUpdated.to_bytes())
        assert isinstance(createdSystemStockageSourceNameUpdated, SystemStockageSourceNameUpdated)
        assert createdSystemStockageSourceNameUpdated == self.systemStockageSourceNameUpdated

        with self.assertRaises(TypeError):
            SystemStockageSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageSourceNameUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageSourceNameUpdated, attributeName, newValue)
            assert getattr(self.systemStockageSourceNameUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageSourceNameUpdated, attributeName, badValue)
            assert getattr(self.systemStockageSourceNameUpdated, attributeName) == newValue

            self.systemStockageSourceNameUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageSourceNameUpdated, attributeName, newValue)
            self.systemStockageSourceNameUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageSourceNameUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageSourceNameUpdated, attributeName)
            setattr(self.systemStockageSourceNameUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageSourceNameUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageSourceNameUpdated.check_attributes_conformity() == False
            assert self.systemStockageSourceNameUpdated.isConform == False
            assert str(self.systemStockageSourceNameUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemStockageSourceNameUpdated, f"_{attributeName}", value)
            assert getattr(self.systemStockageSourceNameUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageSourceNameUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageSourceNameUpdated.set_target_from_instance(source) == True
        assert self.systemStockageSourceNameUpdated.targetId == 55
        assert self.systemStockageSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemStockageSourceNameUpdated.targetClassName == source.className
        assert self.systemStockageSourceNameUpdated.targetClassId == 12
        assert self.systemStockageSourceNameUpdated.targetClassCode == 0x120
        assert self.systemStockageSourceNameUpdated.targetComponentName == source.componentName
        assert self.systemStockageSourceNameUpdated.targetComponentType == source.componentType
        assert self.systemStockageSourceNameUpdated.targetSystemId == source.systemId
        assert self.systemStockageSourceNameUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageSourceNameUpdated.targetFolderName == source.folderName
        assert self.systemStockageSourceNameUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageSourceNameUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSourceNameUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSourceNameUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSourceNameUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSourceNameUpdated.set_target_from_instance(badSource) == False
        assert self.systemStockageSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageSourceNameUpdated.set_target_from_instance(source) == False

        self.systemStockageSourceNameUpdated.lock()
        assert self.systemStockageSourceNameUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageSourceNameUpdated.set_target_from_component(source) == True
        assert self.systemStockageSourceNameUpdated.targetId == 55
        assert self.systemStockageSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemStockageSourceNameUpdated.targetClassName == source.className
        assert self.systemStockageSourceNameUpdated.targetClassId == 12
        assert self.systemStockageSourceNameUpdated.targetClassCode == 0x120
        assert self.systemStockageSourceNameUpdated.targetComponentName == source.componentName
        assert self.systemStockageSourceNameUpdated.targetComponentType == source.componentType
        assert self.systemStockageSourceNameUpdated.targetSystemId == source.systemId
        assert self.systemStockageSourceNameUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageSourceNameUpdated.targetFolderName == source.folderName
        assert self.systemStockageSourceNameUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageSourceNameUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSourceNameUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSourceNameUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSourceNameUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSourceNameUpdated.set_target_from_component(badSource) == False
        assert self.systemStockageSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageSourceNameUpdated.set_target_from_component(source) == False

        self.systemStockageSourceNameUpdated.lock()
        assert self.systemStockageSourceNameUpdated.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageSourceNameUpdated.set_target_from_folder(source) == True
        assert self.systemStockageSourceNameUpdated.targetId == 55
        assert self.systemStockageSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemStockageSourceNameUpdated.targetClassName == source.className
        assert self.systemStockageSourceNameUpdated.targetClassId == 12
        assert self.systemStockageSourceNameUpdated.targetClassCode == 0x120
        assert self.systemStockageSourceNameUpdated.targetComponentName == source.componentName
        assert self.systemStockageSourceNameUpdated.targetComponentType == source.componentType
        assert self.systemStockageSourceNameUpdated.targetSystemId == source.systemId
        assert self.systemStockageSourceNameUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageSourceNameUpdated.targetFolderName == source.folderName
        assert self.systemStockageSourceNameUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageSourceNameUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSourceNameUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSourceNameUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSourceNameUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSourceNameUpdated.set_target_from_folder(badSource) == False
        assert self.systemStockageSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageSourceNameUpdated.set_target_from_folder(source) == False

        self.systemStockageSourceNameUpdated.lock()
        assert self.systemStockageSourceNameUpdated.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageSourceNameUpdated.update({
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
        assert self.systemStockageSourceNameUpdated.modifiedKeys == ["tags"]
        assert self.systemStockageSourceNameUpdated.metadataField == "tags"
        assert self.systemStockageSourceNameUpdated.targetFolderPath == "data/new"
        assert self.systemStockageSourceNameUpdated.targetFolderName == "new"
        assert self.systemStockageSourceNameUpdated.targetFolderSize == 200
        assert self.systemStockageSourceNameUpdated.targetFolderFileCount == 13
        assert self.systemStockageSourceNameUpdated.targetStockageTotalMemory == 2000
        assert self.systemStockageSourceNameUpdated.targetStockageAvailableMemory == 100
        assert self.systemStockageSourceNameUpdated.targetStockageUsagePercentage == 95.5
        assert self.systemStockageSourceNameUpdated.targetComponentName == "new component"
        assert self.systemStockageSourceNameUpdated.targetComponentType == "soundCard"
        assert self.systemStockageSourceNameUpdated.targetSystemId == 8
        assert self.systemStockageSourceNameUpdated.targetId == 43
        assert self.systemStockageSourceNameUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemStockageSourceNameUpdated.targetClassName == "NewTarget"
        assert self.systemStockageSourceNameUpdated.targetClassId == 11
        assert self.systemStockageSourceNameUpdated.targetClassCode == 257
        assert self.systemStockageSourceNameUpdated.description == "updated"

        assert self.systemStockageSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.systemStockageSourceNameUpdated.update("not_a_dict") == False
        assert self.systemStockageSourceNameUpdated.update({"readOnly": True}) == True
        assert self.systemStockageSourceNameUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageSourceNameUpdated.to_dict()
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
        assert data["checksum"] == self.systemStockageSourceNameUpdated.checksum
        assert "checksum" not in self.systemStockageSourceNameUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageSourceNameUpdated(readOnly=False)
        assert target.from_dict(self.systemStockageSourceNameUpdated.to_dict()) == True
        assert target == self.systemStockageSourceNameUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageSourceNameUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageSourceNameUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageSourceNameUpdated)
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
        assert self.systemStockageSourceNameUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageSourceNameUpdated.uuid == "restored-uuid"
        assert self.systemStockageSourceNameUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageSourceNameUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageSourceNameUpdated.checksum
        assert self.systemStockageSourceNameUpdated.restore_identity({}) == False
        assert self.systemStockageSourceNameUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageSourceNameUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageSourceNameUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageSourceNameUpdated.clone()
            assert clone.uuid != self.systemStockageSourceNameUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageSourceNameUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageSourceNameUpdated = self.build_systemStockageSourceNameUpdated(readOnly=True)
        assert lockedSystemStockageSourceNameUpdated.unlock() == True
        assert lockedSystemStockageSourceNameUpdated.instanceVersion == 2
        assert lockedSystemStockageSourceNameUpdated.unlock() == False
        assert lockedSystemStockageSourceNameUpdated.instanceVersion == 2
