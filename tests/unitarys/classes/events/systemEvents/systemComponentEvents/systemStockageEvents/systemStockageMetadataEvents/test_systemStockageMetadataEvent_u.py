"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageMetadataEvent import *

class Test_systemStockageMetadataEvent_u(unittest.TestCase):
    """
        testing class of the SystemStockageMetadataEvent

            attribute:
                systemStockageMetadataEvent: class to test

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

    def build_systemStockageMetadataEvent(self, readOnly: bool = False):
        return SystemStockageMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="systemStockageMetadataEvent",
            event="system stockage metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageMetadataEvent",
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
            self.systemStockageMetadataEvent = self.build_systemStockageMetadataEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageMetadataEvent, SystemStockageMetadataEvent)
        assert isinstance(self.systemStockageMetadataEvent, SystemStockageEvent)
        assert isinstance(self.systemStockageMetadataEvent, FolderMetadataEvent)
        assert isinstance(self.systemStockageMetadataEvent, FolderEvent)
        assert isinstance(self.systemStockageMetadataEvent, SystemComponentMetadataEvent)
        assert isinstance(self.systemStockageMetadataEvent, SystemComponentEvent)
        assert isinstance(self.systemStockageMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.systemStockageMetadataEvent, ClassEvent)
        assert isinstance(self.systemStockageMetadataEvent, Event)
        assert isinstance(self.systemStockageMetadataEvent, MainClass)
        assert isinstance(self.systemStockageMetadataEvent, Exception)

        assert self.systemStockageMetadataEvent.id == 1
        assert self.systemStockageMetadataEvent.metadataField == "description"
        assert self.systemStockageMetadataEvent.modifiedKeys == ["description"]
        assert self.systemStockageMetadataEvent.targetFolderPath == "data/disk"
        assert self.systemStockageMetadataEvent.targetFolderName == "disk"
        assert self.systemStockageMetadataEvent.targetFolderSize == 100
        assert self.systemStockageMetadataEvent.targetFolderFileCount == 12
        assert self.systemStockageMetadataEvent.targetStockageTotalMemory == 1000
        assert self.systemStockageMetadataEvent.targetStockageAvailableMemory == 750
        assert self.systemStockageMetadataEvent.targetStockageUsagePercentage == 25.0
        assert self.systemStockageMetadataEvent.targetComponentName == "test component"
        assert self.systemStockageMetadataEvent.targetComponentType == "graphicCard"
        assert self.systemStockageMetadataEvent.targetSystemId == 7
        assert self.systemStockageMetadataEvent.targetId == 42
        assert self.systemStockageMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageMetadataEvent.targetClassName == "TestTarget"
        assert self.systemStockageMetadataEvent.targetClassId == 10
        assert self.systemStockageMetadataEvent.targetClassCode == 256
        assert self.systemStockageMetadataEvent.eventType == "systemStockageMetadataEvent"
        assert self.systemStockageMetadataEvent.event == "system stockage metadata event"
        assert self.systemStockageMetadataEvent.classType == "SystemStockageMetadataEvent"
        assert self.systemStockageMetadataEvent.className == "SystemStockageMetadataEvent"
        assert self.systemStockageMetadataEvent.isConform == True

    def test_creation(self):
        defaultSystemStockageMetadataEvent = SystemStockageMetadataEvent()
        assert defaultSystemStockageMetadataEvent.id == 0
        assert defaultSystemStockageMetadataEvent.readOnly == True
        assert defaultSystemStockageMetadataEvent.metadataField == ""
        assert defaultSystemStockageMetadataEvent.modifiedKeys == []
        assert defaultSystemStockageMetadataEvent.targetFolderPath == ""
        assert defaultSystemStockageMetadataEvent.targetFolderName == ""
        assert defaultSystemStockageMetadataEvent.targetFolderSize == -1
        assert defaultSystemStockageMetadataEvent.targetFolderFileCount == -1
        assert defaultSystemStockageMetadataEvent.targetStockageTotalMemory == -1
        assert defaultSystemStockageMetadataEvent.targetStockageAvailableMemory == -1
        assert defaultSystemStockageMetadataEvent.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageMetadataEvent.targetComponentName == ""
        assert defaultSystemStockageMetadataEvent.targetComponentType == ""
        assert defaultSystemStockageMetadataEvent.targetSystemId == 0
        assert defaultSystemStockageMetadataEvent.targetId == 0
        assert defaultSystemStockageMetadataEvent.targetClassUuid == ""
        assert defaultSystemStockageMetadataEvent.targetClassName == ""
        assert defaultSystemStockageMetadataEvent.targetClassId == 0
        assert defaultSystemStockageMetadataEvent.targetClassCode == 0
        assert defaultSystemStockageMetadataEvent.eventType == "systemStockageMetadataEvent"
        assert defaultSystemStockageMetadataEvent.event == "system stockage metadata event"
        assert defaultSystemStockageMetadataEvent.eventCode == 0
        assert defaultSystemStockageMetadataEvent.eventLevel == 0
        assert defaultSystemStockageMetadataEvent.classType == "SystemStockageMetadataEvent"
        assert defaultSystemStockageMetadataEvent.className == "SystemStockageMetadataEvent"
        assert defaultSystemStockageMetadataEvent.isConform == True

        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultSystemStockageMetadataEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageMetadataEvent
        with self.assertRaises(FolderMetadataEvent):
            raise defaultSystemStockageMetadataEvent
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageMetadataEvent
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemStockageMetadataEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemStockageMetadataEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageMetadataEvent
        with self.assertRaises(Event):
            raise defaultSystemStockageMetadataEvent

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                SystemStockageMetadataEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageMetadataEvent.to_dict()
        createdSystemStockageMetadataEvent = SystemStockageMetadataEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageMetadataEvent, SystemStockageMetadataEvent)
        assert createdSystemStockageMetadataEvent == self.systemStockageMetadataEvent
        assert createdSystemStockageMetadataEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageMetadataEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageMetadataEvent = SystemStockageMetadataEvent.__init_from_json__(self.systemStockageMetadataEvent.to_json())
        assert isinstance(createdSystemStockageMetadataEvent, SystemStockageMetadataEvent)
        assert createdSystemStockageMetadataEvent == self.systemStockageMetadataEvent

        with self.assertRaises(TypeError):
            SystemStockageMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageMetadataEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageMetadataEvent = SystemStockageMetadataEvent.__init_from_bytes__(self.systemStockageMetadataEvent.to_bytes())
        assert isinstance(createdSystemStockageMetadataEvent, SystemStockageMetadataEvent)
        assert createdSystemStockageMetadataEvent == self.systemStockageMetadataEvent

        with self.assertRaises(TypeError):
            SystemStockageMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageMetadataEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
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
            setattr(self.systemStockageMetadataEvent, attributeName, newValue)
            assert getattr(self.systemStockageMetadataEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageMetadataEvent, attributeName, badValue)
            assert getattr(self.systemStockageMetadataEvent, attributeName) == newValue

            self.systemStockageMetadataEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageMetadataEvent, attributeName, newValue)
            self.systemStockageMetadataEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageMetadataEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
            value = getattr(self.systemStockageMetadataEvent, attributeName)
            setattr(self.systemStockageMetadataEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageMetadataEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageMetadataEvent.check_attributes_conformity() == False
            assert self.systemStockageMetadataEvent.isConform == False
            assert str(self.systemStockageMetadataEvent) == NOT_CONFORM_TEXT

            setattr(self.systemStockageMetadataEvent, f"_{attributeName}", value)
            assert getattr(self.systemStockageMetadataEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageMetadataEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageMetadataEvent.set_target_from_instance(source) == True
        assert self.systemStockageMetadataEvent.targetId == 55
        assert self.systemStockageMetadataEvent.targetClassUuid == source.uuid
        assert self.systemStockageMetadataEvent.targetClassName == source.className
        assert self.systemStockageMetadataEvent.targetClassId == 12
        assert self.systemStockageMetadataEvent.targetClassCode == 0x120
        assert self.systemStockageMetadataEvent.targetComponentName == source.componentName
        assert self.systemStockageMetadataEvent.targetComponentType == source.componentType
        assert self.systemStockageMetadataEvent.targetSystemId == source.systemId
        assert self.systemStockageMetadataEvent.targetFolderPath == source.folderPath
        assert self.systemStockageMetadataEvent.targetFolderName == source.folderName
        assert self.systemStockageMetadataEvent.targetFolderSize == source.folderSize
        assert self.systemStockageMetadataEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageMetadataEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageMetadataEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageMetadataEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageMetadataEvent.set_target_from_instance(badSource) == False
        assert self.systemStockageMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageMetadataEvent.set_target_from_instance(source) == False

        self.systemStockageMetadataEvent.lock()
        assert self.systemStockageMetadataEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageMetadataEvent.set_target_from_component(source) == True
        assert self.systemStockageMetadataEvent.targetId == 55
        assert self.systemStockageMetadataEvent.targetClassUuid == source.uuid
        assert self.systemStockageMetadataEvent.targetClassName == source.className
        assert self.systemStockageMetadataEvent.targetClassId == 12
        assert self.systemStockageMetadataEvent.targetClassCode == 0x120
        assert self.systemStockageMetadataEvent.targetComponentName == source.componentName
        assert self.systemStockageMetadataEvent.targetComponentType == source.componentType
        assert self.systemStockageMetadataEvent.targetSystemId == source.systemId
        assert self.systemStockageMetadataEvent.targetFolderPath == source.folderPath
        assert self.systemStockageMetadataEvent.targetFolderName == source.folderName
        assert self.systemStockageMetadataEvent.targetFolderSize == source.folderSize
        assert self.systemStockageMetadataEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageMetadataEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageMetadataEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageMetadataEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageMetadataEvent.set_target_from_component(badSource) == False
        assert self.systemStockageMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageMetadataEvent.set_target_from_component(source) == False

        self.systemStockageMetadataEvent.lock()
        assert self.systemStockageMetadataEvent.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageMetadataEvent.set_target_from_folder(source) == True
        assert self.systemStockageMetadataEvent.targetId == 55
        assert self.systemStockageMetadataEvent.targetClassUuid == source.uuid
        assert self.systemStockageMetadataEvent.targetClassName == source.className
        assert self.systemStockageMetadataEvent.targetClassId == 12
        assert self.systemStockageMetadataEvent.targetClassCode == 0x120
        assert self.systemStockageMetadataEvent.targetComponentName == source.componentName
        assert self.systemStockageMetadataEvent.targetComponentType == source.componentType
        assert self.systemStockageMetadataEvent.targetSystemId == source.systemId
        assert self.systemStockageMetadataEvent.targetFolderPath == source.folderPath
        assert self.systemStockageMetadataEvent.targetFolderName == source.folderName
        assert self.systemStockageMetadataEvent.targetFolderSize == source.folderSize
        assert self.systemStockageMetadataEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageMetadataEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageMetadataEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageMetadataEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageMetadataEvent.set_target_from_folder(badSource) == False
        assert self.systemStockageMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageMetadataEvent.set_target_from_folder(source) == False

        self.systemStockageMetadataEvent.lock()
        assert self.systemStockageMetadataEvent.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageMetadataEvent.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.systemStockageMetadataEvent.metadataField == "tags"
        assert self.systemStockageMetadataEvent.modifiedKeys == ["tags"]
        assert self.systemStockageMetadataEvent.targetFolderPath == "data/new"
        assert self.systemStockageMetadataEvent.targetFolderName == "new"
        assert self.systemStockageMetadataEvent.targetFolderSize == 200
        assert self.systemStockageMetadataEvent.targetFolderFileCount == 13
        assert self.systemStockageMetadataEvent.targetStockageTotalMemory == 2000
        assert self.systemStockageMetadataEvent.targetStockageAvailableMemory == 100
        assert self.systemStockageMetadataEvent.targetStockageUsagePercentage == 95.5
        assert self.systemStockageMetadataEvent.targetComponentName == "new component"
        assert self.systemStockageMetadataEvent.targetComponentType == "soundCard"
        assert self.systemStockageMetadataEvent.targetSystemId == 8
        assert self.systemStockageMetadataEvent.targetId == 43
        assert self.systemStockageMetadataEvent.targetClassUuid == "new-target-uuid"
        assert self.systemStockageMetadataEvent.targetClassName == "NewTarget"
        assert self.systemStockageMetadataEvent.targetClassId == 11
        assert self.systemStockageMetadataEvent.targetClassCode == 257
        assert self.systemStockageMetadataEvent.description == "updated"

        assert self.systemStockageMetadataEvent.update({"unknownKey": 1}) == False
        assert self.systemStockageMetadataEvent.update("not_a_dict") == False
        assert self.systemStockageMetadataEvent.update({"readOnly": True}) == True
        assert self.systemStockageMetadataEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageMetadataEvent.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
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
        assert data["checksum"] == self.systemStockageMetadataEvent.checksum
        assert "checksum" not in self.systemStockageMetadataEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageMetadataEvent(readOnly=False)
        assert target.from_dict(self.systemStockageMetadataEvent.to_dict()) == True
        assert target == self.systemStockageMetadataEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageMetadataEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageMetadataEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageMetadataEvent)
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
        assert self.systemStockageMetadataEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageMetadataEvent.uuid == "restored-uuid"
        assert self.systemStockageMetadataEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageMetadataEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageMetadataEvent.checksum
        assert self.systemStockageMetadataEvent.restore_identity({}) == False
        assert self.systemStockageMetadataEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageMetadataEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageMetadataEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageMetadataEvent.clone()
            assert clone.uuid != self.systemStockageMetadataEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageMetadataEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageMetadataEvent = self.build_systemStockageMetadataEvent(readOnly=True)
        assert lockedSystemStockageMetadataEvent.unlock() == True
        assert lockedSystemStockageMetadataEvent.instanceVersion == 2
        assert lockedSystemStockageMetadataEvent.unlock() == False
        assert lockedSystemStockageMetadataEvent.instanceVersion == 2
