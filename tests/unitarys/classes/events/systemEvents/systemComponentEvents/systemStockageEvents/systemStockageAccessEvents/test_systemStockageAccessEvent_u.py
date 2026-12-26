"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageAccessEvent import *

class Test_systemStockageAccessEvent_u(unittest.TestCase):
    """
        testing class of the SystemStockageAccessEvent

            attribute:
                systemStockageAccessEvent: class to test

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

    def build_systemStockageAccessEvent(self, readOnly: bool = False):
        return SystemStockageAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="systemStockageAccessEvent",
            event="system stockage access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAccessEvent",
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
            self.systemStockageAccessEvent = self.build_systemStockageAccessEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageAccessEvent, SystemStockageAccessEvent)
        assert isinstance(self.systemStockageAccessEvent, SystemStockageEvent)
        assert isinstance(self.systemStockageAccessEvent, FolderAccessEvent)
        assert isinstance(self.systemStockageAccessEvent, FolderEvent)
        assert isinstance(self.systemStockageAccessEvent, SystemComponentAccessEvent)
        assert isinstance(self.systemStockageAccessEvent, SystemComponentEvent)
        assert isinstance(self.systemStockageAccessEvent, ClassAccessEvent)
        assert isinstance(self.systemStockageAccessEvent, ClassEvent)
        assert isinstance(self.systemStockageAccessEvent, Event)
        assert isinstance(self.systemStockageAccessEvent, MainClass)
        assert isinstance(self.systemStockageAccessEvent, Exception)

        assert self.systemStockageAccessEvent.id == 1
        assert self.systemStockageAccessEvent.accessorName == "test user"
        assert self.systemStockageAccessEvent.accessType == "read"
        assert self.systemStockageAccessEvent.targetFolderPath == "data/disk"
        assert self.systemStockageAccessEvent.targetFolderName == "disk"
        assert self.systemStockageAccessEvent.targetFolderSize == 100
        assert self.systemStockageAccessEvent.targetFolderFileCount == 12
        assert self.systemStockageAccessEvent.targetStockageTotalMemory == 1000
        assert self.systemStockageAccessEvent.targetStockageAvailableMemory == 750
        assert self.systemStockageAccessEvent.targetStockageUsagePercentage == 25.0
        assert self.systemStockageAccessEvent.targetComponentName == "test component"
        assert self.systemStockageAccessEvent.targetComponentType == "graphicCard"
        assert self.systemStockageAccessEvent.targetSystemId == 7
        assert self.systemStockageAccessEvent.targetId == 42
        assert self.systemStockageAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageAccessEvent.targetClassName == "TestTarget"
        assert self.systemStockageAccessEvent.targetClassId == 10
        assert self.systemStockageAccessEvent.targetClassCode == 256
        assert self.systemStockageAccessEvent.eventType == "systemStockageAccessEvent"
        assert self.systemStockageAccessEvent.event == "system stockage access event"
        assert self.systemStockageAccessEvent.classType == "SystemStockageAccessEvent"
        assert self.systemStockageAccessEvent.className == "SystemStockageAccessEvent"
        assert self.systemStockageAccessEvent.isConform == True

    def test_creation(self):
        defaultSystemStockageAccessEvent = SystemStockageAccessEvent()
        assert defaultSystemStockageAccessEvent.id == 0
        assert defaultSystemStockageAccessEvent.readOnly == True
        assert defaultSystemStockageAccessEvent.accessorName == ""
        assert defaultSystemStockageAccessEvent.accessType == "read"
        assert defaultSystemStockageAccessEvent.targetFolderPath == ""
        assert defaultSystemStockageAccessEvent.targetFolderName == ""
        assert defaultSystemStockageAccessEvent.targetFolderSize == -1
        assert defaultSystemStockageAccessEvent.targetFolderFileCount == -1
        assert defaultSystemStockageAccessEvent.targetStockageTotalMemory == -1
        assert defaultSystemStockageAccessEvent.targetStockageAvailableMemory == -1
        assert defaultSystemStockageAccessEvent.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageAccessEvent.targetComponentName == ""
        assert defaultSystemStockageAccessEvent.targetComponentType == ""
        assert defaultSystemStockageAccessEvent.targetSystemId == 0
        assert defaultSystemStockageAccessEvent.targetId == 0
        assert defaultSystemStockageAccessEvent.targetClassUuid == ""
        assert defaultSystemStockageAccessEvent.targetClassName == ""
        assert defaultSystemStockageAccessEvent.targetClassId == 0
        assert defaultSystemStockageAccessEvent.targetClassCode == 0
        assert defaultSystemStockageAccessEvent.eventType == "systemStockageAccessEvent"
        assert defaultSystemStockageAccessEvent.event == "system stockage access event"
        assert defaultSystemStockageAccessEvent.eventCode == 0
        assert defaultSystemStockageAccessEvent.eventLevel == 0
        assert defaultSystemStockageAccessEvent.classType == "SystemStockageAccessEvent"
        assert defaultSystemStockageAccessEvent.className == "SystemStockageAccessEvent"
        assert defaultSystemStockageAccessEvent.isConform == True

        with self.assertRaises(SystemStockageAccessEvent):
            raise defaultSystemStockageAccessEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageAccessEvent
        with self.assertRaises(FolderAccessEvent):
            raise defaultSystemStockageAccessEvent
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageAccessEvent
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultSystemStockageAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemStockageAccessEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageAccessEvent
        with self.assertRaises(Event):
            raise defaultSystemStockageAccessEvent

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                SystemStockageAccessEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageAccessEvent.to_dict()
        createdSystemStockageAccessEvent = SystemStockageAccessEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageAccessEvent, SystemStockageAccessEvent)
        assert createdSystemStockageAccessEvent == self.systemStockageAccessEvent
        assert createdSystemStockageAccessEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageAccessEvent = SystemStockageAccessEvent.__init_from_json__(self.systemStockageAccessEvent.to_json())
        assert isinstance(createdSystemStockageAccessEvent, SystemStockageAccessEvent)
        assert createdSystemStockageAccessEvent == self.systemStockageAccessEvent

        with self.assertRaises(TypeError):
            SystemStockageAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageAccessEvent = SystemStockageAccessEvent.__init_from_bytes__(self.systemStockageAccessEvent.to_bytes())
        assert isinstance(createdSystemStockageAccessEvent, SystemStockageAccessEvent)
        assert createdSystemStockageAccessEvent == self.systemStockageAccessEvent

        with self.assertRaises(TypeError):
            SystemStockageAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageAccessEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.systemStockageAccessEvent, attributeName, newValue)
            assert getattr(self.systemStockageAccessEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageAccessEvent, attributeName, badValue)
            assert getattr(self.systemStockageAccessEvent, attributeName) == newValue

            self.systemStockageAccessEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageAccessEvent, attributeName, newValue)
            self.systemStockageAccessEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageAccessEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.systemStockageAccessEvent, attributeName)
            setattr(self.systemStockageAccessEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageAccessEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageAccessEvent.check_attributes_conformity() == False
            assert self.systemStockageAccessEvent.isConform == False
            assert str(self.systemStockageAccessEvent) == NOT_CONFORM_TEXT

            setattr(self.systemStockageAccessEvent, f"_{attributeName}", value)
            assert getattr(self.systemStockageAccessEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageAccessEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageAccessEvent.set_target_from_instance(source) == True
        assert self.systemStockageAccessEvent.targetId == 55
        assert self.systemStockageAccessEvent.targetClassUuid == source.uuid
        assert self.systemStockageAccessEvent.targetClassName == source.className
        assert self.systemStockageAccessEvent.targetClassId == 12
        assert self.systemStockageAccessEvent.targetClassCode == 0x120
        assert self.systemStockageAccessEvent.targetComponentName == source.componentName
        assert self.systemStockageAccessEvent.targetComponentType == source.componentType
        assert self.systemStockageAccessEvent.targetSystemId == source.systemId
        assert self.systemStockageAccessEvent.targetFolderPath == source.folderPath
        assert self.systemStockageAccessEvent.targetFolderName == source.folderName
        assert self.systemStockageAccessEvent.targetFolderSize == source.folderSize
        assert self.systemStockageAccessEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessEvent.set_target_from_instance(badSource) == False
        assert self.systemStockageAccessEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessEvent.set_target_from_instance(source) == False

        self.systemStockageAccessEvent.lock()
        assert self.systemStockageAccessEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageAccessEvent.set_target_from_component(source) == True
        assert self.systemStockageAccessEvent.targetId == 55
        assert self.systemStockageAccessEvent.targetClassUuid == source.uuid
        assert self.systemStockageAccessEvent.targetClassName == source.className
        assert self.systemStockageAccessEvent.targetClassId == 12
        assert self.systemStockageAccessEvent.targetClassCode == 0x120
        assert self.systemStockageAccessEvent.targetComponentName == source.componentName
        assert self.systemStockageAccessEvent.targetComponentType == source.componentType
        assert self.systemStockageAccessEvent.targetSystemId == source.systemId
        assert self.systemStockageAccessEvent.targetFolderPath == source.folderPath
        assert self.systemStockageAccessEvent.targetFolderName == source.folderName
        assert self.systemStockageAccessEvent.targetFolderSize == source.folderSize
        assert self.systemStockageAccessEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessEvent.set_target_from_component(badSource) == False
        assert self.systemStockageAccessEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessEvent.set_target_from_component(source) == False

        self.systemStockageAccessEvent.lock()
        assert self.systemStockageAccessEvent.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageAccessEvent.set_target_from_folder(source) == True
        assert self.systemStockageAccessEvent.targetId == 55
        assert self.systemStockageAccessEvent.targetClassUuid == source.uuid
        assert self.systemStockageAccessEvent.targetClassName == source.className
        assert self.systemStockageAccessEvent.targetClassId == 12
        assert self.systemStockageAccessEvent.targetClassCode == 0x120
        assert self.systemStockageAccessEvent.targetComponentName == source.componentName
        assert self.systemStockageAccessEvent.targetComponentType == source.componentType
        assert self.systemStockageAccessEvent.targetSystemId == source.systemId
        assert self.systemStockageAccessEvent.targetFolderPath == source.folderPath
        assert self.systemStockageAccessEvent.targetFolderName == source.folderName
        assert self.systemStockageAccessEvent.targetFolderSize == source.folderSize
        assert self.systemStockageAccessEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAccessEvent.set_target_from_folder(badSource) == False
        assert self.systemStockageAccessEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageAccessEvent.set_target_from_folder(source) == False

        self.systemStockageAccessEvent.lock()
        assert self.systemStockageAccessEvent.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageAccessEvent.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.systemStockageAccessEvent.accessorName == "new user"
        assert self.systemStockageAccessEvent.accessType == "write"
        assert self.systemStockageAccessEvent.targetFolderPath == "data/new"
        assert self.systemStockageAccessEvent.targetFolderName == "new"
        assert self.systemStockageAccessEvent.targetFolderSize == 200
        assert self.systemStockageAccessEvent.targetFolderFileCount == 13
        assert self.systemStockageAccessEvent.targetStockageTotalMemory == 2000
        assert self.systemStockageAccessEvent.targetStockageAvailableMemory == 100
        assert self.systemStockageAccessEvent.targetStockageUsagePercentage == 95.5
        assert self.systemStockageAccessEvent.targetComponentName == "new component"
        assert self.systemStockageAccessEvent.targetComponentType == "soundCard"
        assert self.systemStockageAccessEvent.targetSystemId == 8
        assert self.systemStockageAccessEvent.targetId == 43
        assert self.systemStockageAccessEvent.targetClassUuid == "new-target-uuid"
        assert self.systemStockageAccessEvent.targetClassName == "NewTarget"
        assert self.systemStockageAccessEvent.targetClassId == 11
        assert self.systemStockageAccessEvent.targetClassCode == 257
        assert self.systemStockageAccessEvent.description == "updated"

        assert self.systemStockageAccessEvent.update({"unknownKey": 1}) == False
        assert self.systemStockageAccessEvent.update("not_a_dict") == False
        assert self.systemStockageAccessEvent.update({"readOnly": True}) == True
        assert self.systemStockageAccessEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageAccessEvent.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.systemStockageAccessEvent.checksum
        assert "checksum" not in self.systemStockageAccessEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageAccessEvent(readOnly=False)
        assert target.from_dict(self.systemStockageAccessEvent.to_dict()) == True
        assert target == self.systemStockageAccessEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageAccessEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageAccessEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageAccessEvent)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.systemStockageAccessEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageAccessEvent.uuid == "restored-uuid"
        assert self.systemStockageAccessEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageAccessEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageAccessEvent.checksum
        assert self.systemStockageAccessEvent.restore_identity({}) == False
        assert self.systemStockageAccessEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageAccessEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageAccessEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageAccessEvent.clone()
            assert clone.uuid != self.systemStockageAccessEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageAccessEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageAccessEvent = self.build_systemStockageAccessEvent(readOnly=True)
        assert lockedSystemStockageAccessEvent.unlock() == True
        assert lockedSystemStockageAccessEvent.instanceVersion == 2
        assert lockedSystemStockageAccessEvent.unlock() == False
        assert lockedSystemStockageAccessEvent.instanceVersion == 2
