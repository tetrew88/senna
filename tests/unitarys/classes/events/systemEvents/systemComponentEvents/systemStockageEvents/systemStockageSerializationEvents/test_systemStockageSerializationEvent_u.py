"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerializationEvent import *

class Test_systemStockageSerializationEvent_u(unittest.TestCase):
    """
        testing class of the SystemStockageSerializationEvent

            attribute:
                systemStockageSerializationEvent: class to test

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

    def build_systemStockageSerializationEvent(self, readOnly: bool = False):
        return SystemStockageSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="systemStockageSerializationEvent",
            event="system stockage serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageSerializationEvent",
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
            self.systemStockageSerializationEvent = self.build_systemStockageSerializationEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageSerializationEvent, SystemStockageSerializationEvent)
        assert isinstance(self.systemStockageSerializationEvent, SystemStockageEvent)
        assert isinstance(self.systemStockageSerializationEvent, FolderSerializationEvent)
        assert isinstance(self.systemStockageSerializationEvent, FolderEvent)
        assert isinstance(self.systemStockageSerializationEvent, SystemComponentSerializationEvent)
        assert isinstance(self.systemStockageSerializationEvent, SystemComponentEvent)
        assert isinstance(self.systemStockageSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.systemStockageSerializationEvent, ClassEvent)
        assert isinstance(self.systemStockageSerializationEvent, Event)
        assert isinstance(self.systemStockageSerializationEvent, MainClass)
        assert isinstance(self.systemStockageSerializationEvent, Exception)

        assert self.systemStockageSerializationEvent.id == 1
        assert self.systemStockageSerializationEvent.serializationFormat == "json"
        assert self.systemStockageSerializationEvent.targetFolderPath == "data/disk"
        assert self.systemStockageSerializationEvent.targetFolderName == "disk"
        assert self.systemStockageSerializationEvent.targetFolderSize == 100
        assert self.systemStockageSerializationEvent.targetFolderFileCount == 12
        assert self.systemStockageSerializationEvent.targetStockageTotalMemory == 1000
        assert self.systemStockageSerializationEvent.targetStockageAvailableMemory == 750
        assert self.systemStockageSerializationEvent.targetStockageUsagePercentage == 25.0
        assert self.systemStockageSerializationEvent.targetComponentName == "test component"
        assert self.systemStockageSerializationEvent.targetComponentType == "graphicCard"
        assert self.systemStockageSerializationEvent.targetSystemId == 7
        assert self.systemStockageSerializationEvent.targetId == 42
        assert self.systemStockageSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageSerializationEvent.targetClassName == "TestTarget"
        assert self.systemStockageSerializationEvent.targetClassId == 10
        assert self.systemStockageSerializationEvent.targetClassCode == 256
        assert self.systemStockageSerializationEvent.eventType == "systemStockageSerializationEvent"
        assert self.systemStockageSerializationEvent.event == "system stockage serialization event"
        assert self.systemStockageSerializationEvent.classType == "SystemStockageSerializationEvent"
        assert self.systemStockageSerializationEvent.className == "SystemStockageSerializationEvent"
        assert self.systemStockageSerializationEvent.isConform == True

    def test_creation(self):
        defaultSystemStockageSerializationEvent = SystemStockageSerializationEvent()
        assert defaultSystemStockageSerializationEvent.id == 0
        assert defaultSystemStockageSerializationEvent.readOnly == True
        assert defaultSystemStockageSerializationEvent.serializationFormat == "json"
        assert defaultSystemStockageSerializationEvent.targetFolderPath == ""
        assert defaultSystemStockageSerializationEvent.targetFolderName == ""
        assert defaultSystemStockageSerializationEvent.targetFolderSize == -1
        assert defaultSystemStockageSerializationEvent.targetFolderFileCount == -1
        assert defaultSystemStockageSerializationEvent.targetStockageTotalMemory == -1
        assert defaultSystemStockageSerializationEvent.targetStockageAvailableMemory == -1
        assert defaultSystemStockageSerializationEvent.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageSerializationEvent.targetComponentName == ""
        assert defaultSystemStockageSerializationEvent.targetComponentType == ""
        assert defaultSystemStockageSerializationEvent.targetSystemId == 0
        assert defaultSystemStockageSerializationEvent.targetId == 0
        assert defaultSystemStockageSerializationEvent.targetClassUuid == ""
        assert defaultSystemStockageSerializationEvent.targetClassName == ""
        assert defaultSystemStockageSerializationEvent.targetClassId == 0
        assert defaultSystemStockageSerializationEvent.targetClassCode == 0
        assert defaultSystemStockageSerializationEvent.eventType == "systemStockageSerializationEvent"
        assert defaultSystemStockageSerializationEvent.event == "system stockage serialization event"
        assert defaultSystemStockageSerializationEvent.eventCode == 0
        assert defaultSystemStockageSerializationEvent.eventLevel == 0
        assert defaultSystemStockageSerializationEvent.classType == "SystemStockageSerializationEvent"
        assert defaultSystemStockageSerializationEvent.className == "SystemStockageSerializationEvent"
        assert defaultSystemStockageSerializationEvent.isConform == True

        with self.assertRaises(SystemStockageSerializationEvent):
            raise defaultSystemStockageSerializationEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageSerializationEvent
        with self.assertRaises(FolderSerializationEvent):
            raise defaultSystemStockageSerializationEvent
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageSerializationEvent
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultSystemStockageSerializationEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemStockageSerializationEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageSerializationEvent
        with self.assertRaises(Event):
            raise defaultSystemStockageSerializationEvent

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                SystemStockageSerializationEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageSerializationEvent.to_dict()
        createdSystemStockageSerializationEvent = SystemStockageSerializationEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageSerializationEvent, SystemStockageSerializationEvent)
        assert createdSystemStockageSerializationEvent == self.systemStockageSerializationEvent
        assert createdSystemStockageSerializationEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerializationEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageSerializationEvent = SystemStockageSerializationEvent.__init_from_json__(self.systemStockageSerializationEvent.to_json())
        assert isinstance(createdSystemStockageSerializationEvent, SystemStockageSerializationEvent)
        assert createdSystemStockageSerializationEvent == self.systemStockageSerializationEvent

        with self.assertRaises(TypeError):
            SystemStockageSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerializationEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageSerializationEvent = SystemStockageSerializationEvent.__init_from_bytes__(self.systemStockageSerializationEvent.to_bytes())
        assert isinstance(createdSystemStockageSerializationEvent, SystemStockageSerializationEvent)
        assert createdSystemStockageSerializationEvent == self.systemStockageSerializationEvent

        with self.assertRaises(TypeError):
            SystemStockageSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerializationEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.systemStockageSerializationEvent, attributeName, newValue)
            assert getattr(self.systemStockageSerializationEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageSerializationEvent, attributeName, badValue)
            assert getattr(self.systemStockageSerializationEvent, attributeName) == newValue

            self.systemStockageSerializationEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageSerializationEvent, attributeName, newValue)
            self.systemStockageSerializationEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageSerializationEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.systemStockageSerializationEvent, attributeName)
            setattr(self.systemStockageSerializationEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageSerializationEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageSerializationEvent.check_attributes_conformity() == False
            assert self.systemStockageSerializationEvent.isConform == False
            assert str(self.systemStockageSerializationEvent) == NOT_CONFORM_TEXT

            setattr(self.systemStockageSerializationEvent, f"_{attributeName}", value)
            assert getattr(self.systemStockageSerializationEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageSerializationEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageSerializationEvent.set_target_from_instance(source) == True
        assert self.systemStockageSerializationEvent.targetId == 55
        assert self.systemStockageSerializationEvent.targetClassUuid == source.uuid
        assert self.systemStockageSerializationEvent.targetClassName == source.className
        assert self.systemStockageSerializationEvent.targetClassId == 12
        assert self.systemStockageSerializationEvent.targetClassCode == 0x120
        assert self.systemStockageSerializationEvent.targetComponentName == source.componentName
        assert self.systemStockageSerializationEvent.targetComponentType == source.componentType
        assert self.systemStockageSerializationEvent.targetSystemId == source.systemId
        assert self.systemStockageSerializationEvent.targetFolderPath == source.folderPath
        assert self.systemStockageSerializationEvent.targetFolderName == source.folderName
        assert self.systemStockageSerializationEvent.targetFolderSize == source.folderSize
        assert self.systemStockageSerializationEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerializationEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerializationEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerializationEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerializationEvent.set_target_from_instance(badSource) == False
        assert self.systemStockageSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerializationEvent.set_target_from_instance(source) == False

        self.systemStockageSerializationEvent.lock()
        assert self.systemStockageSerializationEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageSerializationEvent.set_target_from_component(source) == True
        assert self.systemStockageSerializationEvent.targetId == 55
        assert self.systemStockageSerializationEvent.targetClassUuid == source.uuid
        assert self.systemStockageSerializationEvent.targetClassName == source.className
        assert self.systemStockageSerializationEvent.targetClassId == 12
        assert self.systemStockageSerializationEvent.targetClassCode == 0x120
        assert self.systemStockageSerializationEvent.targetComponentName == source.componentName
        assert self.systemStockageSerializationEvent.targetComponentType == source.componentType
        assert self.systemStockageSerializationEvent.targetSystemId == source.systemId
        assert self.systemStockageSerializationEvent.targetFolderPath == source.folderPath
        assert self.systemStockageSerializationEvent.targetFolderName == source.folderName
        assert self.systemStockageSerializationEvent.targetFolderSize == source.folderSize
        assert self.systemStockageSerializationEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerializationEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerializationEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerializationEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerializationEvent.set_target_from_component(badSource) == False
        assert self.systemStockageSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerializationEvent.set_target_from_component(source) == False

        self.systemStockageSerializationEvent.lock()
        assert self.systemStockageSerializationEvent.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageSerializationEvent.set_target_from_folder(source) == True
        assert self.systemStockageSerializationEvent.targetId == 55
        assert self.systemStockageSerializationEvent.targetClassUuid == source.uuid
        assert self.systemStockageSerializationEvent.targetClassName == source.className
        assert self.systemStockageSerializationEvent.targetClassId == 12
        assert self.systemStockageSerializationEvent.targetClassCode == 0x120
        assert self.systemStockageSerializationEvent.targetComponentName == source.componentName
        assert self.systemStockageSerializationEvent.targetComponentType == source.componentType
        assert self.systemStockageSerializationEvent.targetSystemId == source.systemId
        assert self.systemStockageSerializationEvent.targetFolderPath == source.folderPath
        assert self.systemStockageSerializationEvent.targetFolderName == source.folderName
        assert self.systemStockageSerializationEvent.targetFolderSize == source.folderSize
        assert self.systemStockageSerializationEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerializationEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerializationEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerializationEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerializationEvent.set_target_from_folder(badSource) == False
        assert self.systemStockageSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerializationEvent.set_target_from_folder(source) == False

        self.systemStockageSerializationEvent.lock()
        assert self.systemStockageSerializationEvent.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageSerializationEvent.update({
            "serializationFormat": "bytes",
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
        assert self.systemStockageSerializationEvent.serializationFormat == "bytes"
        assert self.systemStockageSerializationEvent.targetFolderPath == "data/new"
        assert self.systemStockageSerializationEvent.targetFolderName == "new"
        assert self.systemStockageSerializationEvent.targetFolderSize == 200
        assert self.systemStockageSerializationEvent.targetFolderFileCount == 13
        assert self.systemStockageSerializationEvent.targetStockageTotalMemory == 2000
        assert self.systemStockageSerializationEvent.targetStockageAvailableMemory == 100
        assert self.systemStockageSerializationEvent.targetStockageUsagePercentage == 95.5
        assert self.systemStockageSerializationEvent.targetComponentName == "new component"
        assert self.systemStockageSerializationEvent.targetComponentType == "soundCard"
        assert self.systemStockageSerializationEvent.targetSystemId == 8
        assert self.systemStockageSerializationEvent.targetId == 43
        assert self.systemStockageSerializationEvent.targetClassUuid == "new-target-uuid"
        assert self.systemStockageSerializationEvent.targetClassName == "NewTarget"
        assert self.systemStockageSerializationEvent.targetClassId == 11
        assert self.systemStockageSerializationEvent.targetClassCode == 257
        assert self.systemStockageSerializationEvent.description == "updated"

        assert self.systemStockageSerializationEvent.update({"unknownKey": 1}) == False
        assert self.systemStockageSerializationEvent.update("not_a_dict") == False
        assert self.systemStockageSerializationEvent.update({"readOnly": True}) == True
        assert self.systemStockageSerializationEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageSerializationEvent.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.systemStockageSerializationEvent.checksum
        assert "checksum" not in self.systemStockageSerializationEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageSerializationEvent(readOnly=False)
        assert target.from_dict(self.systemStockageSerializationEvent.to_dict()) == True
        assert target == self.systemStockageSerializationEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageSerializationEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageSerializationEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageSerializationEvent)
        assert "serializationFormat: json" in text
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
        assert self.systemStockageSerializationEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageSerializationEvent.uuid == "restored-uuid"
        assert self.systemStockageSerializationEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageSerializationEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageSerializationEvent.checksum
        assert self.systemStockageSerializationEvent.restore_identity({}) == False
        assert self.systemStockageSerializationEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageSerializationEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageSerializationEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageSerializationEvent.clone()
            assert clone.uuid != self.systemStockageSerializationEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageSerializationEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageSerializationEvent = self.build_systemStockageSerializationEvent(readOnly=True)
        assert lockedSystemStockageSerializationEvent.unlock() == True
        assert lockedSystemStockageSerializationEvent.instanceVersion == 2
        assert lockedSystemStockageSerializationEvent.unlock() == False
        assert lockedSystemStockageSerializationEvent.instanceVersion == 2
