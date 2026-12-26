"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageEvent import *

class Test_systemStockageEvent_u(unittest.TestCase):
    """
        testing class of the SystemStockageEvent

            attribute:
                systemStockageEvent: class to test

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

    def build_systemStockageEvent(self, readOnly: bool = False):
        return SystemStockageEvent(
            id=1,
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
            eventType="systemStockageEvent",
            event="system stockage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageEvent",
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
            self.systemStockageEvent = self.build_systemStockageEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageEvent, SystemStockageEvent)
        assert isinstance(self.systemStockageEvent, FolderEvent)
        assert isinstance(self.systemStockageEvent, SystemComponentEvent)
        assert isinstance(self.systemStockageEvent, ClassEvent)
        assert isinstance(self.systemStockageEvent, Event)
        assert isinstance(self.systemStockageEvent, MainClass)
        assert isinstance(self.systemStockageEvent, Exception)

        assert self.systemStockageEvent.id == 1
        assert self.systemStockageEvent.targetFolderPath == "data/disk"
        assert self.systemStockageEvent.targetFolderName == "disk"
        assert self.systemStockageEvent.targetFolderSize == 100
        assert self.systemStockageEvent.targetFolderFileCount == 12
        assert self.systemStockageEvent.targetStockageTotalMemory == 1000
        assert self.systemStockageEvent.targetStockageAvailableMemory == 750
        assert self.systemStockageEvent.targetStockageUsagePercentage == 25.0
        assert self.systemStockageEvent.targetComponentName == "test component"
        assert self.systemStockageEvent.targetComponentType == "graphicCard"
        assert self.systemStockageEvent.targetSystemId == 7
        assert self.systemStockageEvent.targetId == 42
        assert self.systemStockageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageEvent.targetClassName == "TestTarget"
        assert self.systemStockageEvent.targetClassId == 10
        assert self.systemStockageEvent.targetClassCode == 256
        assert self.systemStockageEvent.eventType == "systemStockageEvent"
        assert self.systemStockageEvent.event == "system stockage event"
        assert self.systemStockageEvent.classType == "SystemStockageEvent"
        assert self.systemStockageEvent.className == "SystemStockageEvent"
        assert self.systemStockageEvent.isConform == True

    def test_creation(self):
        defaultSystemStockageEvent = SystemStockageEvent()
        assert defaultSystemStockageEvent.id == 0
        assert defaultSystemStockageEvent.readOnly == True
        assert defaultSystemStockageEvent.targetFolderPath == ""
        assert defaultSystemStockageEvent.targetFolderName == ""
        assert defaultSystemStockageEvent.targetFolderSize == -1
        assert defaultSystemStockageEvent.targetFolderFileCount == -1
        assert defaultSystemStockageEvent.targetStockageTotalMemory == -1
        assert defaultSystemStockageEvent.targetStockageAvailableMemory == -1
        assert defaultSystemStockageEvent.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageEvent.targetComponentName == ""
        assert defaultSystemStockageEvent.targetComponentType == ""
        assert defaultSystemStockageEvent.targetSystemId == 0
        assert defaultSystemStockageEvent.targetId == 0
        assert defaultSystemStockageEvent.targetClassUuid == ""
        assert defaultSystemStockageEvent.targetClassName == ""
        assert defaultSystemStockageEvent.targetClassId == 0
        assert defaultSystemStockageEvent.targetClassCode == 0
        assert defaultSystemStockageEvent.eventType == "systemStockageEvent"
        assert defaultSystemStockageEvent.event == "system stockage event"
        assert defaultSystemStockageEvent.eventCode == 0
        assert defaultSystemStockageEvent.eventLevel == 0
        assert defaultSystemStockageEvent.classType == "SystemStockageEvent"
        assert defaultSystemStockageEvent.className == "SystemStockageEvent"
        assert defaultSystemStockageEvent.isConform == True

        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageEvent
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageEvent
        with self.assertRaises(Event):
            raise defaultSystemStockageEvent

        for attributeName, badValue in [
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
                SystemStockageEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageEvent.to_dict()
        createdSystemStockageEvent = SystemStockageEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageEvent, SystemStockageEvent)
        assert createdSystemStockageEvent == self.systemStockageEvent
        assert createdSystemStockageEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageEvent = SystemStockageEvent.__init_from_json__(self.systemStockageEvent.to_json())
        assert isinstance(createdSystemStockageEvent, SystemStockageEvent)
        assert createdSystemStockageEvent == self.systemStockageEvent

        with self.assertRaises(TypeError):
            SystemStockageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageEvent = SystemStockageEvent.__init_from_bytes__(self.systemStockageEvent.to_bytes())
        assert isinstance(createdSystemStockageEvent, SystemStockageEvent)
        assert createdSystemStockageEvent == self.systemStockageEvent

        with self.assertRaises(TypeError):
            SystemStockageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.systemStockageEvent, attributeName, newValue)
            assert getattr(self.systemStockageEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageEvent, attributeName, badValue)
            assert getattr(self.systemStockageEvent, attributeName) == newValue

            self.systemStockageEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageEvent, attributeName, newValue)
            self.systemStockageEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.systemStockageEvent, attributeName)
            setattr(self.systemStockageEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageEvent.check_attributes_conformity() == False
            assert self.systemStockageEvent.isConform == False
            assert str(self.systemStockageEvent) == NOT_CONFORM_TEXT

            setattr(self.systemStockageEvent, f"_{attributeName}", value)
            assert getattr(self.systemStockageEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageEvent.set_target_from_instance(source) == True
        assert self.systemStockageEvent.targetId == 55
        assert self.systemStockageEvent.targetClassUuid == source.uuid
        assert self.systemStockageEvent.targetClassName == source.className
        assert self.systemStockageEvent.targetClassId == 12
        assert self.systemStockageEvent.targetClassCode == 0x120
        assert self.systemStockageEvent.targetComponentName == source.componentName
        assert self.systemStockageEvent.targetComponentType == source.componentType
        assert self.systemStockageEvent.targetSystemId == source.systemId
        assert self.systemStockageEvent.targetFolderPath == source.folderPath
        assert self.systemStockageEvent.targetFolderName == source.folderName
        assert self.systemStockageEvent.targetFolderSize == source.folderSize
        assert self.systemStockageEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageEvent.set_target_from_instance(badSource) == False
        assert self.systemStockageEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageEvent.set_target_from_instance(source) == False

        self.systemStockageEvent.lock()
        assert self.systemStockageEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageEvent.set_target_from_component(source) == True
        assert self.systemStockageEvent.targetId == 55
        assert self.systemStockageEvent.targetClassUuid == source.uuid
        assert self.systemStockageEvent.targetClassName == source.className
        assert self.systemStockageEvent.targetClassId == 12
        assert self.systemStockageEvent.targetClassCode == 0x120
        assert self.systemStockageEvent.targetComponentName == source.componentName
        assert self.systemStockageEvent.targetComponentType == source.componentType
        assert self.systemStockageEvent.targetSystemId == source.systemId
        assert self.systemStockageEvent.targetFolderPath == source.folderPath
        assert self.systemStockageEvent.targetFolderName == source.folderName
        assert self.systemStockageEvent.targetFolderSize == source.folderSize
        assert self.systemStockageEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageEvent.set_target_from_component(badSource) == False
        assert self.systemStockageEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageEvent.set_target_from_component(source) == False

        self.systemStockageEvent.lock()
        assert self.systemStockageEvent.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageEvent.set_target_from_folder(source) == True
        assert self.systemStockageEvent.targetId == 55
        assert self.systemStockageEvent.targetClassUuid == source.uuid
        assert self.systemStockageEvent.targetClassName == source.className
        assert self.systemStockageEvent.targetClassId == 12
        assert self.systemStockageEvent.targetClassCode == 0x120
        assert self.systemStockageEvent.targetComponentName == source.componentName
        assert self.systemStockageEvent.targetComponentType == source.componentType
        assert self.systemStockageEvent.targetSystemId == source.systemId
        assert self.systemStockageEvent.targetFolderPath == source.folderPath
        assert self.systemStockageEvent.targetFolderName == source.folderName
        assert self.systemStockageEvent.targetFolderSize == source.folderSize
        assert self.systemStockageEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageEvent.set_target_from_folder(badSource) == False
        assert self.systemStockageEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageEvent.set_target_from_folder(source) == False

        self.systemStockageEvent.lock()
        assert self.systemStockageEvent.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageEvent.update({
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
        assert self.systemStockageEvent.targetFolderPath == "data/new"
        assert self.systemStockageEvent.targetFolderName == "new"
        assert self.systemStockageEvent.targetFolderSize == 200
        assert self.systemStockageEvent.targetFolderFileCount == 13
        assert self.systemStockageEvent.targetStockageTotalMemory == 2000
        assert self.systemStockageEvent.targetStockageAvailableMemory == 100
        assert self.systemStockageEvent.targetStockageUsagePercentage == 95.5
        assert self.systemStockageEvent.targetComponentName == "new component"
        assert self.systemStockageEvent.targetComponentType == "soundCard"
        assert self.systemStockageEvent.targetSystemId == 8
        assert self.systemStockageEvent.targetId == 43
        assert self.systemStockageEvent.targetClassUuid == "new-target-uuid"
        assert self.systemStockageEvent.targetClassName == "NewTarget"
        assert self.systemStockageEvent.targetClassId == 11
        assert self.systemStockageEvent.targetClassCode == 257
        assert self.systemStockageEvent.description == "updated"

        assert self.systemStockageEvent.update({"unknownKey": 1}) == False
        assert self.systemStockageEvent.update("not_a_dict") == False
        assert self.systemStockageEvent.update({"readOnly": True}) == True
        assert self.systemStockageEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageEvent.to_dict()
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
        assert data["checksum"] == self.systemStockageEvent.checksum
        assert "checksum" not in self.systemStockageEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageEvent(readOnly=False)
        assert target.from_dict(self.systemStockageEvent.to_dict()) == True
        assert target == self.systemStockageEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageEvent)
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
        assert self.systemStockageEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageEvent.uuid == "restored-uuid"
        assert self.systemStockageEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageEvent.checksum
        assert self.systemStockageEvent.restore_identity({}) == False
        assert self.systemStockageEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageEvent.clone()
            assert clone.uuid != self.systemStockageEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageEvent = self.build_systemStockageEvent(readOnly=True)
        assert lockedSystemStockageEvent.unlock() == True
        assert lockedSystemStockageEvent.instanceVersion == 2
        assert lockedSystemStockageEvent.unlock() == False
        assert lockedSystemStockageEvent.instanceVersion == 2
