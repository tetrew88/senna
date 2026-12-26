"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageExtraDataUpdated import *

class Test_systemStockageExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the SystemStockageExtraDataUpdated

            attribute:
                systemStockageExtraDataUpdated: class to test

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

    def build_systemStockageExtraDataUpdated(self, readOnly: bool = False):
        return SystemStockageExtraDataUpdated(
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
            eventType="systemStockageExtraDataUpdated",
            event="system stockage extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageExtraDataUpdated",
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
            self.systemStockageExtraDataUpdated = self.build_systemStockageExtraDataUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageExtraDataUpdated, SystemStockageExtraDataUpdated)
        assert isinstance(self.systemStockageExtraDataUpdated, SystemStockageMetadataEvent)
        assert isinstance(self.systemStockageExtraDataUpdated, SystemStockageEvent)
        assert isinstance(self.systemStockageExtraDataUpdated, FolderExtraDataUpdated)
        assert isinstance(self.systemStockageExtraDataUpdated, FolderMetadataEvent)
        assert isinstance(self.systemStockageExtraDataUpdated, FolderEvent)
        assert isinstance(self.systemStockageExtraDataUpdated, SystemComponentExtraDataUpdated)
        assert isinstance(self.systemStockageExtraDataUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.systemStockageExtraDataUpdated, SystemComponentEvent)
        assert isinstance(self.systemStockageExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.systemStockageExtraDataUpdated, ClassEvent)
        assert isinstance(self.systemStockageExtraDataUpdated, Event)
        assert isinstance(self.systemStockageExtraDataUpdated, MainClass)
        assert isinstance(self.systemStockageExtraDataUpdated, Exception)

        assert self.systemStockageExtraDataUpdated.id == 1
        assert self.systemStockageExtraDataUpdated.modifiedKeys == ["description"]
        assert self.systemStockageExtraDataUpdated.metadataField == "description"
        assert self.systemStockageExtraDataUpdated.targetFolderPath == "data/disk"
        assert self.systemStockageExtraDataUpdated.targetFolderName == "disk"
        assert self.systemStockageExtraDataUpdated.targetFolderSize == 100
        assert self.systemStockageExtraDataUpdated.targetFolderFileCount == 12
        assert self.systemStockageExtraDataUpdated.targetStockageTotalMemory == 1000
        assert self.systemStockageExtraDataUpdated.targetStockageAvailableMemory == 750
        assert self.systemStockageExtraDataUpdated.targetStockageUsagePercentage == 25.0
        assert self.systemStockageExtraDataUpdated.targetComponentName == "test component"
        assert self.systemStockageExtraDataUpdated.targetComponentType == "graphicCard"
        assert self.systemStockageExtraDataUpdated.targetSystemId == 7
        assert self.systemStockageExtraDataUpdated.targetId == 42
        assert self.systemStockageExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageExtraDataUpdated.targetClassName == "TestTarget"
        assert self.systemStockageExtraDataUpdated.targetClassId == 10
        assert self.systemStockageExtraDataUpdated.targetClassCode == 256
        assert self.systemStockageExtraDataUpdated.eventType == "systemStockageExtraDataUpdated"
        assert self.systemStockageExtraDataUpdated.event == "system stockage extra data updated"
        assert self.systemStockageExtraDataUpdated.classType == "SystemStockageExtraDataUpdated"
        assert self.systemStockageExtraDataUpdated.className == "SystemStockageExtraDataUpdated"
        assert self.systemStockageExtraDataUpdated.isConform == True

    def test_creation(self):
        defaultSystemStockageExtraDataUpdated = SystemStockageExtraDataUpdated()
        assert defaultSystemStockageExtraDataUpdated.id == 0
        assert defaultSystemStockageExtraDataUpdated.readOnly == True
        assert defaultSystemStockageExtraDataUpdated.modifiedKeys == []
        assert defaultSystemStockageExtraDataUpdated.metadataField == "extraData"
        assert defaultSystemStockageExtraDataUpdated.targetFolderPath == ""
        assert defaultSystemStockageExtraDataUpdated.targetFolderName == ""
        assert defaultSystemStockageExtraDataUpdated.targetFolderSize == -1
        assert defaultSystemStockageExtraDataUpdated.targetFolderFileCount == -1
        assert defaultSystemStockageExtraDataUpdated.targetStockageTotalMemory == -1
        assert defaultSystemStockageExtraDataUpdated.targetStockageAvailableMemory == -1
        assert defaultSystemStockageExtraDataUpdated.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageExtraDataUpdated.targetComponentName == ""
        assert defaultSystemStockageExtraDataUpdated.targetComponentType == ""
        assert defaultSystemStockageExtraDataUpdated.targetSystemId == 0
        assert defaultSystemStockageExtraDataUpdated.targetId == 0
        assert defaultSystemStockageExtraDataUpdated.targetClassUuid == ""
        assert defaultSystemStockageExtraDataUpdated.targetClassName == ""
        assert defaultSystemStockageExtraDataUpdated.targetClassId == 0
        assert defaultSystemStockageExtraDataUpdated.targetClassCode == 0
        assert defaultSystemStockageExtraDataUpdated.eventType == "systemStockageMetadataEvent"
        assert defaultSystemStockageExtraDataUpdated.event == "system stockage extra data updated"
        assert defaultSystemStockageExtraDataUpdated.eventCode == 0
        assert defaultSystemStockageExtraDataUpdated.eventLevel == 0
        assert defaultSystemStockageExtraDataUpdated.classType == "SystemStockageExtraDataUpdated"
        assert defaultSystemStockageExtraDataUpdated.className == "SystemStockageExtraDataUpdated"
        assert defaultSystemStockageExtraDataUpdated.isConform == True

        with self.assertRaises(SystemStockageExtraDataUpdated):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(FolderExtraDataUpdated):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(SystemComponentExtraDataUpdated):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageExtraDataUpdated
        with self.assertRaises(Event):
            raise defaultSystemStockageExtraDataUpdated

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
                SystemStockageExtraDataUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageExtraDataUpdated.to_dict()
        createdSystemStockageExtraDataUpdated = SystemStockageExtraDataUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageExtraDataUpdated, SystemStockageExtraDataUpdated)
        assert createdSystemStockageExtraDataUpdated == self.systemStockageExtraDataUpdated
        assert createdSystemStockageExtraDataUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageExtraDataUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageExtraDataUpdated = SystemStockageExtraDataUpdated.__init_from_json__(self.systemStockageExtraDataUpdated.to_json())
        assert isinstance(createdSystemStockageExtraDataUpdated, SystemStockageExtraDataUpdated)
        assert createdSystemStockageExtraDataUpdated == self.systemStockageExtraDataUpdated

        with self.assertRaises(TypeError):
            SystemStockageExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageExtraDataUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageExtraDataUpdated = SystemStockageExtraDataUpdated.__init_from_bytes__(self.systemStockageExtraDataUpdated.to_bytes())
        assert isinstance(createdSystemStockageExtraDataUpdated, SystemStockageExtraDataUpdated)
        assert createdSystemStockageExtraDataUpdated == self.systemStockageExtraDataUpdated

        with self.assertRaises(TypeError):
            SystemStockageExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageExtraDataUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageExtraDataUpdated, attributeName, newValue)
            assert getattr(self.systemStockageExtraDataUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageExtraDataUpdated, attributeName, badValue)
            assert getattr(self.systemStockageExtraDataUpdated, attributeName) == newValue

            self.systemStockageExtraDataUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageExtraDataUpdated, attributeName, newValue)
            self.systemStockageExtraDataUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageExtraDataUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageExtraDataUpdated, attributeName)
            setattr(self.systemStockageExtraDataUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageExtraDataUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageExtraDataUpdated.check_attributes_conformity() == False
            assert self.systemStockageExtraDataUpdated.isConform == False
            assert str(self.systemStockageExtraDataUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemStockageExtraDataUpdated, f"_{attributeName}", value)
            assert getattr(self.systemStockageExtraDataUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageExtraDataUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageExtraDataUpdated.set_target_from_instance(source) == True
        assert self.systemStockageExtraDataUpdated.targetId == 55
        assert self.systemStockageExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemStockageExtraDataUpdated.targetClassName == source.className
        assert self.systemStockageExtraDataUpdated.targetClassId == 12
        assert self.systemStockageExtraDataUpdated.targetClassCode == 0x120
        assert self.systemStockageExtraDataUpdated.targetComponentName == source.componentName
        assert self.systemStockageExtraDataUpdated.targetComponentType == source.componentType
        assert self.systemStockageExtraDataUpdated.targetSystemId == source.systemId
        assert self.systemStockageExtraDataUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageExtraDataUpdated.targetFolderName == source.folderName
        assert self.systemStockageExtraDataUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageExtraDataUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExtraDataUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExtraDataUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExtraDataUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExtraDataUpdated.set_target_from_instance(badSource) == False
        assert self.systemStockageExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageExtraDataUpdated.set_target_from_instance(source) == False

        self.systemStockageExtraDataUpdated.lock()
        assert self.systemStockageExtraDataUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageExtraDataUpdated.set_target_from_component(source) == True
        assert self.systemStockageExtraDataUpdated.targetId == 55
        assert self.systemStockageExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemStockageExtraDataUpdated.targetClassName == source.className
        assert self.systemStockageExtraDataUpdated.targetClassId == 12
        assert self.systemStockageExtraDataUpdated.targetClassCode == 0x120
        assert self.systemStockageExtraDataUpdated.targetComponentName == source.componentName
        assert self.systemStockageExtraDataUpdated.targetComponentType == source.componentType
        assert self.systemStockageExtraDataUpdated.targetSystemId == source.systemId
        assert self.systemStockageExtraDataUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageExtraDataUpdated.targetFolderName == source.folderName
        assert self.systemStockageExtraDataUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageExtraDataUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExtraDataUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExtraDataUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExtraDataUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExtraDataUpdated.set_target_from_component(badSource) == False
        assert self.systemStockageExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageExtraDataUpdated.set_target_from_component(source) == False

        self.systemStockageExtraDataUpdated.lock()
        assert self.systemStockageExtraDataUpdated.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageExtraDataUpdated.set_target_from_folder(source) == True
        assert self.systemStockageExtraDataUpdated.targetId == 55
        assert self.systemStockageExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemStockageExtraDataUpdated.targetClassName == source.className
        assert self.systemStockageExtraDataUpdated.targetClassId == 12
        assert self.systemStockageExtraDataUpdated.targetClassCode == 0x120
        assert self.systemStockageExtraDataUpdated.targetComponentName == source.componentName
        assert self.systemStockageExtraDataUpdated.targetComponentType == source.componentType
        assert self.systemStockageExtraDataUpdated.targetSystemId == source.systemId
        assert self.systemStockageExtraDataUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageExtraDataUpdated.targetFolderName == source.folderName
        assert self.systemStockageExtraDataUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageExtraDataUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExtraDataUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExtraDataUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExtraDataUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExtraDataUpdated.set_target_from_folder(badSource) == False
        assert self.systemStockageExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.systemStockageExtraDataUpdated.set_target_from_folder(source) == False

        self.systemStockageExtraDataUpdated.lock()
        assert self.systemStockageExtraDataUpdated.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageExtraDataUpdated.update({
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
        assert self.systemStockageExtraDataUpdated.modifiedKeys == ["tags"]
        assert self.systemStockageExtraDataUpdated.metadataField == "tags"
        assert self.systemStockageExtraDataUpdated.targetFolderPath == "data/new"
        assert self.systemStockageExtraDataUpdated.targetFolderName == "new"
        assert self.systemStockageExtraDataUpdated.targetFolderSize == 200
        assert self.systemStockageExtraDataUpdated.targetFolderFileCount == 13
        assert self.systemStockageExtraDataUpdated.targetStockageTotalMemory == 2000
        assert self.systemStockageExtraDataUpdated.targetStockageAvailableMemory == 100
        assert self.systemStockageExtraDataUpdated.targetStockageUsagePercentage == 95.5
        assert self.systemStockageExtraDataUpdated.targetComponentName == "new component"
        assert self.systemStockageExtraDataUpdated.targetComponentType == "soundCard"
        assert self.systemStockageExtraDataUpdated.targetSystemId == 8
        assert self.systemStockageExtraDataUpdated.targetId == 43
        assert self.systemStockageExtraDataUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemStockageExtraDataUpdated.targetClassName == "NewTarget"
        assert self.systemStockageExtraDataUpdated.targetClassId == 11
        assert self.systemStockageExtraDataUpdated.targetClassCode == 257
        assert self.systemStockageExtraDataUpdated.description == "updated"

        assert self.systemStockageExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.systemStockageExtraDataUpdated.update("not_a_dict") == False
        assert self.systemStockageExtraDataUpdated.update({"readOnly": True}) == True
        assert self.systemStockageExtraDataUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageExtraDataUpdated.to_dict()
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
        assert data["checksum"] == self.systemStockageExtraDataUpdated.checksum
        assert "checksum" not in self.systemStockageExtraDataUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageExtraDataUpdated(readOnly=False)
        assert target.from_dict(self.systemStockageExtraDataUpdated.to_dict()) == True
        assert target == self.systemStockageExtraDataUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageExtraDataUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageExtraDataUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageExtraDataUpdated)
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
        assert self.systemStockageExtraDataUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageExtraDataUpdated.uuid == "restored-uuid"
        assert self.systemStockageExtraDataUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageExtraDataUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageExtraDataUpdated.checksum
        assert self.systemStockageExtraDataUpdated.restore_identity({}) == False
        assert self.systemStockageExtraDataUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageExtraDataUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageExtraDataUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageExtraDataUpdated.clone()
            assert clone.uuid != self.systemStockageExtraDataUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageExtraDataUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageExtraDataUpdated = self.build_systemStockageExtraDataUpdated(readOnly=True)
        assert lockedSystemStockageExtraDataUpdated.unlock() == True
        assert lockedSystemStockageExtraDataUpdated.instanceVersion == 2
        assert lockedSystemStockageExtraDataUpdated.unlock() == False
        assert lockedSystemStockageExtraDataUpdated.instanceVersion == 2
