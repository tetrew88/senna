"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsEvent import *

class Test_systemStockageTagsEvent_u(unittest.TestCase):
    """
        testing class of the SystemStockageTagsEvent

            attribute:
                systemStockageTagsEvent: class to test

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

    def build_systemStockageTagsEvent(self, readOnly: bool = False):
        return SystemStockageTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="systemStockageTagsEvent",
            event="system stockage tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagsEvent",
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
            self.systemStockageTagsEvent = self.build_systemStockageTagsEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageTagsEvent, SystemStockageTagsEvent)
        assert isinstance(self.systemStockageTagsEvent, SystemStockageEvent)
        assert isinstance(self.systemStockageTagsEvent, FolderTagsEvent)
        assert isinstance(self.systemStockageTagsEvent, FolderEvent)
        assert isinstance(self.systemStockageTagsEvent, SystemComponentTagsEvent)
        assert isinstance(self.systemStockageTagsEvent, SystemComponentEvent)
        assert isinstance(self.systemStockageTagsEvent, ClassTagsEvent)
        assert isinstance(self.systemStockageTagsEvent, ClassEvent)
        assert isinstance(self.systemStockageTagsEvent, Event)
        assert isinstance(self.systemStockageTagsEvent, MainClass)
        assert isinstance(self.systemStockageTagsEvent, Exception)

        assert self.systemStockageTagsEvent.id == 1
        assert self.systemStockageTagsEvent.tagAction == "added"
        assert self.systemStockageTagsEvent.targetTag == "office"
        assert self.systemStockageTagsEvent.targetFolderPath == "data/disk"
        assert self.systemStockageTagsEvent.targetFolderName == "disk"
        assert self.systemStockageTagsEvent.targetFolderSize == 100
        assert self.systemStockageTagsEvent.targetFolderFileCount == 12
        assert self.systemStockageTagsEvent.targetStockageTotalMemory == 1000
        assert self.systemStockageTagsEvent.targetStockageAvailableMemory == 750
        assert self.systemStockageTagsEvent.targetStockageUsagePercentage == 25.0
        assert self.systemStockageTagsEvent.targetComponentName == "test component"
        assert self.systemStockageTagsEvent.targetComponentType == "graphicCard"
        assert self.systemStockageTagsEvent.targetSystemId == 7
        assert self.systemStockageTagsEvent.targetId == 42
        assert self.systemStockageTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageTagsEvent.targetClassName == "TestTarget"
        assert self.systemStockageTagsEvent.targetClassId == 10
        assert self.systemStockageTagsEvent.targetClassCode == 256
        assert self.systemStockageTagsEvent.eventType == "systemStockageTagsEvent"
        assert self.systemStockageTagsEvent.event == "system stockage tags event"
        assert self.systemStockageTagsEvent.classType == "SystemStockageTagsEvent"
        assert self.systemStockageTagsEvent.className == "SystemStockageTagsEvent"
        assert self.systemStockageTagsEvent.isConform == True

    def test_creation(self):
        defaultSystemStockageTagsEvent = SystemStockageTagsEvent()
        assert defaultSystemStockageTagsEvent.id == 0
        assert defaultSystemStockageTagsEvent.readOnly == True
        assert defaultSystemStockageTagsEvent.tagAction == ""
        assert defaultSystemStockageTagsEvent.targetTag == ""
        assert defaultSystemStockageTagsEvent.targetFolderPath == ""
        assert defaultSystemStockageTagsEvent.targetFolderName == ""
        assert defaultSystemStockageTagsEvent.targetFolderSize == -1
        assert defaultSystemStockageTagsEvent.targetFolderFileCount == -1
        assert defaultSystemStockageTagsEvent.targetStockageTotalMemory == -1
        assert defaultSystemStockageTagsEvent.targetStockageAvailableMemory == -1
        assert defaultSystemStockageTagsEvent.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageTagsEvent.targetComponentName == ""
        assert defaultSystemStockageTagsEvent.targetComponentType == ""
        assert defaultSystemStockageTagsEvent.targetSystemId == 0
        assert defaultSystemStockageTagsEvent.targetId == 0
        assert defaultSystemStockageTagsEvent.targetClassUuid == ""
        assert defaultSystemStockageTagsEvent.targetClassName == ""
        assert defaultSystemStockageTagsEvent.targetClassId == 0
        assert defaultSystemStockageTagsEvent.targetClassCode == 0
        assert defaultSystemStockageTagsEvent.eventType == "systemStockageTagsEvent"
        assert defaultSystemStockageTagsEvent.event == "system stockage tags event"
        assert defaultSystemStockageTagsEvent.eventCode == 0
        assert defaultSystemStockageTagsEvent.eventLevel == 0
        assert defaultSystemStockageTagsEvent.classType == "SystemStockageTagsEvent"
        assert defaultSystemStockageTagsEvent.className == "SystemStockageTagsEvent"
        assert defaultSystemStockageTagsEvent.isConform == True

        with self.assertRaises(SystemStockageTagsEvent):
            raise defaultSystemStockageTagsEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageTagsEvent
        with self.assertRaises(FolderTagsEvent):
            raise defaultSystemStockageTagsEvent
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageTagsEvent
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultSystemStockageTagsEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemStockageTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageTagsEvent
        with self.assertRaises(Event):
            raise defaultSystemStockageTagsEvent

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                SystemStockageTagsEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageTagsEvent.to_dict()
        createdSystemStockageTagsEvent = SystemStockageTagsEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageTagsEvent, SystemStockageTagsEvent)
        assert createdSystemStockageTagsEvent == self.systemStockageTagsEvent
        assert createdSystemStockageTagsEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageTagsEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageTagsEvent = SystemStockageTagsEvent.__init_from_json__(self.systemStockageTagsEvent.to_json())
        assert isinstance(createdSystemStockageTagsEvent, SystemStockageTagsEvent)
        assert createdSystemStockageTagsEvent == self.systemStockageTagsEvent

        with self.assertRaises(TypeError):
            SystemStockageTagsEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageTagsEvent = SystemStockageTagsEvent.__init_from_bytes__(self.systemStockageTagsEvent.to_bytes())
        assert isinstance(createdSystemStockageTagsEvent, SystemStockageTagsEvent)
        assert createdSystemStockageTagsEvent == self.systemStockageTagsEvent

        with self.assertRaises(TypeError):
            SystemStockageTagsEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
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
            setattr(self.systemStockageTagsEvent, attributeName, newValue)
            assert getattr(self.systemStockageTagsEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageTagsEvent, attributeName, badValue)
            assert getattr(self.systemStockageTagsEvent, attributeName) == newValue

            self.systemStockageTagsEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageTagsEvent, attributeName, newValue)
            self.systemStockageTagsEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageTagsEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
            value = getattr(self.systemStockageTagsEvent, attributeName)
            setattr(self.systemStockageTagsEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageTagsEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageTagsEvent.check_attributes_conformity() == False
            assert self.systemStockageTagsEvent.isConform == False
            assert str(self.systemStockageTagsEvent) == NOT_CONFORM_TEXT

            setattr(self.systemStockageTagsEvent, f"_{attributeName}", value)
            assert getattr(self.systemStockageTagsEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageTagsEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageTagsEvent.set_target_from_instance(source) == True
        assert self.systemStockageTagsEvent.targetId == 55
        assert self.systemStockageTagsEvent.targetClassUuid == source.uuid
        assert self.systemStockageTagsEvent.targetClassName == source.className
        assert self.systemStockageTagsEvent.targetClassId == 12
        assert self.systemStockageTagsEvent.targetClassCode == 0x120
        assert self.systemStockageTagsEvent.targetComponentName == source.componentName
        assert self.systemStockageTagsEvent.targetComponentType == source.componentType
        assert self.systemStockageTagsEvent.targetSystemId == source.systemId
        assert self.systemStockageTagsEvent.targetFolderPath == source.folderPath
        assert self.systemStockageTagsEvent.targetFolderName == source.folderName
        assert self.systemStockageTagsEvent.targetFolderSize == source.folderSize
        assert self.systemStockageTagsEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsEvent.set_target_from_instance(badSource) == False
        assert self.systemStockageTagsEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsEvent.set_target_from_instance(source) == False

        self.systemStockageTagsEvent.lock()
        assert self.systemStockageTagsEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageTagsEvent.set_target_from_component(source) == True
        assert self.systemStockageTagsEvent.targetId == 55
        assert self.systemStockageTagsEvent.targetClassUuid == source.uuid
        assert self.systemStockageTagsEvent.targetClassName == source.className
        assert self.systemStockageTagsEvent.targetClassId == 12
        assert self.systemStockageTagsEvent.targetClassCode == 0x120
        assert self.systemStockageTagsEvent.targetComponentName == source.componentName
        assert self.systemStockageTagsEvent.targetComponentType == source.componentType
        assert self.systemStockageTagsEvent.targetSystemId == source.systemId
        assert self.systemStockageTagsEvent.targetFolderPath == source.folderPath
        assert self.systemStockageTagsEvent.targetFolderName == source.folderName
        assert self.systemStockageTagsEvent.targetFolderSize == source.folderSize
        assert self.systemStockageTagsEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsEvent.set_target_from_component(badSource) == False
        assert self.systemStockageTagsEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsEvent.set_target_from_component(source) == False

        self.systemStockageTagsEvent.lock()
        assert self.systemStockageTagsEvent.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageTagsEvent.set_target_from_folder(source) == True
        assert self.systemStockageTagsEvent.targetId == 55
        assert self.systemStockageTagsEvent.targetClassUuid == source.uuid
        assert self.systemStockageTagsEvent.targetClassName == source.className
        assert self.systemStockageTagsEvent.targetClassId == 12
        assert self.systemStockageTagsEvent.targetClassCode == 0x120
        assert self.systemStockageTagsEvent.targetComponentName == source.componentName
        assert self.systemStockageTagsEvent.targetComponentType == source.componentType
        assert self.systemStockageTagsEvent.targetSystemId == source.systemId
        assert self.systemStockageTagsEvent.targetFolderPath == source.folderPath
        assert self.systemStockageTagsEvent.targetFolderName == source.folderName
        assert self.systemStockageTagsEvent.targetFolderSize == source.folderSize
        assert self.systemStockageTagsEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsEvent.set_target_from_folder(badSource) == False
        assert self.systemStockageTagsEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsEvent.set_target_from_folder(source) == False

        self.systemStockageTagsEvent.lock()
        assert self.systemStockageTagsEvent.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.systemStockageTagsEvent.tagAction == "removed"
        assert self.systemStockageTagsEvent.targetTag == "home"
        assert self.systemStockageTagsEvent.targetFolderPath == "data/new"
        assert self.systemStockageTagsEvent.targetFolderName == "new"
        assert self.systemStockageTagsEvent.targetFolderSize == 200
        assert self.systemStockageTagsEvent.targetFolderFileCount == 13
        assert self.systemStockageTagsEvent.targetStockageTotalMemory == 2000
        assert self.systemStockageTagsEvent.targetStockageAvailableMemory == 100
        assert self.systemStockageTagsEvent.targetStockageUsagePercentage == 95.5
        assert self.systemStockageTagsEvent.targetComponentName == "new component"
        assert self.systemStockageTagsEvent.targetComponentType == "soundCard"
        assert self.systemStockageTagsEvent.targetSystemId == 8
        assert self.systemStockageTagsEvent.targetId == 43
        assert self.systemStockageTagsEvent.targetClassUuid == "new-target-uuid"
        assert self.systemStockageTagsEvent.targetClassName == "NewTarget"
        assert self.systemStockageTagsEvent.targetClassId == 11
        assert self.systemStockageTagsEvent.targetClassCode == 257
        assert self.systemStockageTagsEvent.description == "updated"

        assert self.systemStockageTagsEvent.update({"unknownKey": 1}) == False
        assert self.systemStockageTagsEvent.update("not_a_dict") == False
        assert self.systemStockageTagsEvent.update({"readOnly": True}) == True
        assert self.systemStockageTagsEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageTagsEvent.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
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
        assert data["checksum"] == self.systemStockageTagsEvent.checksum
        assert "checksum" not in self.systemStockageTagsEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageTagsEvent(readOnly=False)
        assert target.from_dict(self.systemStockageTagsEvent.to_dict()) == True
        assert target == self.systemStockageTagsEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageTagsEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageTagsEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageTagsEvent)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.systemStockageTagsEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageTagsEvent.uuid == "restored-uuid"
        assert self.systemStockageTagsEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageTagsEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageTagsEvent.checksum
        assert self.systemStockageTagsEvent.restore_identity({}) == False
        assert self.systemStockageTagsEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageTagsEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageTagsEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageTagsEvent.clone()
            assert clone.uuid != self.systemStockageTagsEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageTagsEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageTagsEvent = self.build_systemStockageTagsEvent(readOnly=True)
        assert lockedSystemStockageTagsEvent.unlock() == True
        assert lockedSystemStockageTagsEvent.instanceVersion == 2
        assert lockedSystemStockageTagsEvent.unlock() == False
        assert lockedSystemStockageTagsEvent.instanceVersion == 2
