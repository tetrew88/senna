"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageIdentityUpdated import *

class Test_systemStockageIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the SystemStockageIdentityUpdated

            attribute:
                systemStockageIdentityUpdated: class to test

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

    def build_systemStockageIdentityUpdated(self, readOnly: bool = False):
        return SystemStockageIdentityUpdated(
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
            eventType="systemStockageIdentityUpdated",
            event="system stockage identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageIdentityUpdated",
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
            self.systemStockageIdentityUpdated = self.build_systemStockageIdentityUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageIdentityUpdated, SystemStockageIdentityUpdated)
        assert isinstance(self.systemStockageIdentityUpdated, SystemStockageMetadataEvent)
        assert isinstance(self.systemStockageIdentityUpdated, SystemStockageEvent)
        assert isinstance(self.systemStockageIdentityUpdated, FolderIdentityUpdated)
        assert isinstance(self.systemStockageIdentityUpdated, FolderMetadataEvent)
        assert isinstance(self.systemStockageIdentityUpdated, FolderEvent)
        assert isinstance(self.systemStockageIdentityUpdated, SystemComponentIdentityUpdated)
        assert isinstance(self.systemStockageIdentityUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.systemStockageIdentityUpdated, SystemComponentEvent)
        assert isinstance(self.systemStockageIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.systemStockageIdentityUpdated, ClassEvent)
        assert isinstance(self.systemStockageIdentityUpdated, Event)
        assert isinstance(self.systemStockageIdentityUpdated, MainClass)
        assert isinstance(self.systemStockageIdentityUpdated, Exception)

        assert self.systemStockageIdentityUpdated.id == 1
        assert self.systemStockageIdentityUpdated.modifiedKeys == ["description"]
        assert self.systemStockageIdentityUpdated.metadataField == "description"
        assert self.systemStockageIdentityUpdated.targetFolderPath == "data/disk"
        assert self.systemStockageIdentityUpdated.targetFolderName == "disk"
        assert self.systemStockageIdentityUpdated.targetFolderSize == 100
        assert self.systemStockageIdentityUpdated.targetFolderFileCount == 12
        assert self.systemStockageIdentityUpdated.targetStockageTotalMemory == 1000
        assert self.systemStockageIdentityUpdated.targetStockageAvailableMemory == 750
        assert self.systemStockageIdentityUpdated.targetStockageUsagePercentage == 25.0
        assert self.systemStockageIdentityUpdated.targetComponentName == "test component"
        assert self.systemStockageIdentityUpdated.targetComponentType == "graphicCard"
        assert self.systemStockageIdentityUpdated.targetSystemId == 7
        assert self.systemStockageIdentityUpdated.targetId == 42
        assert self.systemStockageIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageIdentityUpdated.targetClassName == "TestTarget"
        assert self.systemStockageIdentityUpdated.targetClassId == 10
        assert self.systemStockageIdentityUpdated.targetClassCode == 256
        assert self.systemStockageIdentityUpdated.eventType == "systemStockageIdentityUpdated"
        assert self.systemStockageIdentityUpdated.event == "system stockage identity updated"
        assert self.systemStockageIdentityUpdated.classType == "SystemStockageIdentityUpdated"
        assert self.systemStockageIdentityUpdated.className == "SystemStockageIdentityUpdated"
        assert self.systemStockageIdentityUpdated.isConform == True

    def test_creation(self):
        defaultSystemStockageIdentityUpdated = SystemStockageIdentityUpdated()
        assert defaultSystemStockageIdentityUpdated.id == 0
        assert defaultSystemStockageIdentityUpdated.readOnly == True
        assert defaultSystemStockageIdentityUpdated.modifiedKeys == []
        assert defaultSystemStockageIdentityUpdated.metadataField == "identity"
        assert defaultSystemStockageIdentityUpdated.targetFolderPath == ""
        assert defaultSystemStockageIdentityUpdated.targetFolderName == ""
        assert defaultSystemStockageIdentityUpdated.targetFolderSize == -1
        assert defaultSystemStockageIdentityUpdated.targetFolderFileCount == -1
        assert defaultSystemStockageIdentityUpdated.targetStockageTotalMemory == -1
        assert defaultSystemStockageIdentityUpdated.targetStockageAvailableMemory == -1
        assert defaultSystemStockageIdentityUpdated.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageIdentityUpdated.targetComponentName == ""
        assert defaultSystemStockageIdentityUpdated.targetComponentType == ""
        assert defaultSystemStockageIdentityUpdated.targetSystemId == 0
        assert defaultSystemStockageIdentityUpdated.targetId == 0
        assert defaultSystemStockageIdentityUpdated.targetClassUuid == ""
        assert defaultSystemStockageIdentityUpdated.targetClassName == ""
        assert defaultSystemStockageIdentityUpdated.targetClassId == 0
        assert defaultSystemStockageIdentityUpdated.targetClassCode == 0
        assert defaultSystemStockageIdentityUpdated.eventType == "systemStockageMetadataEvent"
        assert defaultSystemStockageIdentityUpdated.event == "system stockage identity updated"
        assert defaultSystemStockageIdentityUpdated.eventCode == 0
        assert defaultSystemStockageIdentityUpdated.eventLevel == 0
        assert defaultSystemStockageIdentityUpdated.classType == "SystemStockageIdentityUpdated"
        assert defaultSystemStockageIdentityUpdated.className == "SystemStockageIdentityUpdated"
        assert defaultSystemStockageIdentityUpdated.isConform == True

        with self.assertRaises(SystemStockageIdentityUpdated):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(FolderIdentityUpdated):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(SystemComponentIdentityUpdated):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageIdentityUpdated
        with self.assertRaises(Event):
            raise defaultSystemStockageIdentityUpdated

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
                SystemStockageIdentityUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageIdentityUpdated.to_dict()
        createdSystemStockageIdentityUpdated = SystemStockageIdentityUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageIdentityUpdated, SystemStockageIdentityUpdated)
        assert createdSystemStockageIdentityUpdated == self.systemStockageIdentityUpdated
        assert createdSystemStockageIdentityUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageIdentityUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageIdentityUpdated = SystemStockageIdentityUpdated.__init_from_json__(self.systemStockageIdentityUpdated.to_json())
        assert isinstance(createdSystemStockageIdentityUpdated, SystemStockageIdentityUpdated)
        assert createdSystemStockageIdentityUpdated == self.systemStockageIdentityUpdated

        with self.assertRaises(TypeError):
            SystemStockageIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageIdentityUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageIdentityUpdated = SystemStockageIdentityUpdated.__init_from_bytes__(self.systemStockageIdentityUpdated.to_bytes())
        assert isinstance(createdSystemStockageIdentityUpdated, SystemStockageIdentityUpdated)
        assert createdSystemStockageIdentityUpdated == self.systemStockageIdentityUpdated

        with self.assertRaises(TypeError):
            SystemStockageIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageIdentityUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageIdentityUpdated, attributeName, newValue)
            assert getattr(self.systemStockageIdentityUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageIdentityUpdated, attributeName, badValue)
            assert getattr(self.systemStockageIdentityUpdated, attributeName) == newValue

            self.systemStockageIdentityUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageIdentityUpdated, attributeName, newValue)
            self.systemStockageIdentityUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageIdentityUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageIdentityUpdated, attributeName)
            setattr(self.systemStockageIdentityUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageIdentityUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageIdentityUpdated.check_attributes_conformity() == False
            assert self.systemStockageIdentityUpdated.isConform == False
            assert str(self.systemStockageIdentityUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemStockageIdentityUpdated, f"_{attributeName}", value)
            assert getattr(self.systemStockageIdentityUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageIdentityUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageIdentityUpdated.set_target_from_instance(source) == True
        assert self.systemStockageIdentityUpdated.targetId == 55
        assert self.systemStockageIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemStockageIdentityUpdated.targetClassName == source.className
        assert self.systemStockageIdentityUpdated.targetClassId == 12
        assert self.systemStockageIdentityUpdated.targetClassCode == 0x120
        assert self.systemStockageIdentityUpdated.targetComponentName == source.componentName
        assert self.systemStockageIdentityUpdated.targetComponentType == source.componentType
        assert self.systemStockageIdentityUpdated.targetSystemId == source.systemId
        assert self.systemStockageIdentityUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageIdentityUpdated.targetFolderName == source.folderName
        assert self.systemStockageIdentityUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageIdentityUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageIdentityUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageIdentityUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageIdentityUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageIdentityUpdated.set_target_from_instance(badSource) == False
        assert self.systemStockageIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageIdentityUpdated.set_target_from_instance(source) == False

        self.systemStockageIdentityUpdated.lock()
        assert self.systemStockageIdentityUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageIdentityUpdated.set_target_from_component(source) == True
        assert self.systemStockageIdentityUpdated.targetId == 55
        assert self.systemStockageIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemStockageIdentityUpdated.targetClassName == source.className
        assert self.systemStockageIdentityUpdated.targetClassId == 12
        assert self.systemStockageIdentityUpdated.targetClassCode == 0x120
        assert self.systemStockageIdentityUpdated.targetComponentName == source.componentName
        assert self.systemStockageIdentityUpdated.targetComponentType == source.componentType
        assert self.systemStockageIdentityUpdated.targetSystemId == source.systemId
        assert self.systemStockageIdentityUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageIdentityUpdated.targetFolderName == source.folderName
        assert self.systemStockageIdentityUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageIdentityUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageIdentityUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageIdentityUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageIdentityUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageIdentityUpdated.set_target_from_component(badSource) == False
        assert self.systemStockageIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageIdentityUpdated.set_target_from_component(source) == False

        self.systemStockageIdentityUpdated.lock()
        assert self.systemStockageIdentityUpdated.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageIdentityUpdated.set_target_from_folder(source) == True
        assert self.systemStockageIdentityUpdated.targetId == 55
        assert self.systemStockageIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemStockageIdentityUpdated.targetClassName == source.className
        assert self.systemStockageIdentityUpdated.targetClassId == 12
        assert self.systemStockageIdentityUpdated.targetClassCode == 0x120
        assert self.systemStockageIdentityUpdated.targetComponentName == source.componentName
        assert self.systemStockageIdentityUpdated.targetComponentType == source.componentType
        assert self.systemStockageIdentityUpdated.targetSystemId == source.systemId
        assert self.systemStockageIdentityUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageIdentityUpdated.targetFolderName == source.folderName
        assert self.systemStockageIdentityUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageIdentityUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageIdentityUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageIdentityUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageIdentityUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageIdentityUpdated.set_target_from_folder(badSource) == False
        assert self.systemStockageIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageIdentityUpdated.set_target_from_folder(source) == False

        self.systemStockageIdentityUpdated.lock()
        assert self.systemStockageIdentityUpdated.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageIdentityUpdated.update({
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
        assert self.systemStockageIdentityUpdated.modifiedKeys == ["tags"]
        assert self.systemStockageIdentityUpdated.metadataField == "tags"
        assert self.systemStockageIdentityUpdated.targetFolderPath == "data/new"
        assert self.systemStockageIdentityUpdated.targetFolderName == "new"
        assert self.systemStockageIdentityUpdated.targetFolderSize == 200
        assert self.systemStockageIdentityUpdated.targetFolderFileCount == 13
        assert self.systemStockageIdentityUpdated.targetStockageTotalMemory == 2000
        assert self.systemStockageIdentityUpdated.targetStockageAvailableMemory == 100
        assert self.systemStockageIdentityUpdated.targetStockageUsagePercentage == 95.5
        assert self.systemStockageIdentityUpdated.targetComponentName == "new component"
        assert self.systemStockageIdentityUpdated.targetComponentType == "soundCard"
        assert self.systemStockageIdentityUpdated.targetSystemId == 8
        assert self.systemStockageIdentityUpdated.targetId == 43
        assert self.systemStockageIdentityUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemStockageIdentityUpdated.targetClassName == "NewTarget"
        assert self.systemStockageIdentityUpdated.targetClassId == 11
        assert self.systemStockageIdentityUpdated.targetClassCode == 257
        assert self.systemStockageIdentityUpdated.description == "updated"

        assert self.systemStockageIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.systemStockageIdentityUpdated.update("not_a_dict") == False
        assert self.systemStockageIdentityUpdated.update({"readOnly": True}) == True
        assert self.systemStockageIdentityUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageIdentityUpdated.to_dict()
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
        assert data["checksum"] == self.systemStockageIdentityUpdated.checksum
        assert "checksum" not in self.systemStockageIdentityUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageIdentityUpdated(readOnly=False)
        assert target.from_dict(self.systemStockageIdentityUpdated.to_dict()) == True
        assert target == self.systemStockageIdentityUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageIdentityUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageIdentityUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageIdentityUpdated)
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
        assert self.systemStockageIdentityUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageIdentityUpdated.uuid == "restored-uuid"
        assert self.systemStockageIdentityUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageIdentityUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageIdentityUpdated.checksum
        assert self.systemStockageIdentityUpdated.restore_identity({}) == False
        assert self.systemStockageIdentityUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageIdentityUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageIdentityUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageIdentityUpdated.clone()
            assert clone.uuid != self.systemStockageIdentityUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageIdentityUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageIdentityUpdated = self.build_systemStockageIdentityUpdated(readOnly=True)
        assert lockedSystemStockageIdentityUpdated.unlock() == True
        assert lockedSystemStockageIdentityUpdated.instanceVersion == 2
        assert lockedSystemStockageIdentityUpdated.unlock() == False
        assert lockedSystemStockageIdentityUpdated.instanceVersion == 2
