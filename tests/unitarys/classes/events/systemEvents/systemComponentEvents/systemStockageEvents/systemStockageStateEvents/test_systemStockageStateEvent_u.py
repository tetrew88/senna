"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageStateEvent import *

class Test_systemStockageStateEvent_u(unittest.TestCase):
    """
        testing class of the SystemStockageStateEvent

            attribute:
                systemStockageStateEvent: class to test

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

    def build_systemStockageStateEvent(self, readOnly: bool = False):
        return SystemStockageStateEvent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="systemStockageStateEvent",
            event="system stockage state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageStateEvent",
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
            self.systemStockageStateEvent = self.build_systemStockageStateEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageStateEvent, SystemStockageStateEvent)
        assert isinstance(self.systemStockageStateEvent, SystemStockageEvent)
        assert isinstance(self.systemStockageStateEvent, FolderStateEvent)
        assert isinstance(self.systemStockageStateEvent, FolderEvent)
        assert isinstance(self.systemStockageStateEvent, SystemComponentStateEvent)
        assert isinstance(self.systemStockageStateEvent, SystemComponentEvent)
        assert isinstance(self.systemStockageStateEvent, ClassStateEvent)
        assert isinstance(self.systemStockageStateEvent, ClassEvent)
        assert isinstance(self.systemStockageStateEvent, Event)
        assert isinstance(self.systemStockageStateEvent, MainClass)
        assert isinstance(self.systemStockageStateEvent, Exception)

        assert self.systemStockageStateEvent.id == 1
        assert self.systemStockageStateEvent.stateName == "readOnly"
        assert self.systemStockageStateEvent.oldState == "False"
        assert self.systemStockageStateEvent.newState == "True"
        assert self.systemStockageStateEvent.targetFolderPath == "data/disk"
        assert self.systemStockageStateEvent.targetFolderName == "disk"
        assert self.systemStockageStateEvent.targetFolderSize == 100
        assert self.systemStockageStateEvent.targetFolderFileCount == 12
        assert self.systemStockageStateEvent.targetStockageTotalMemory == 1000
        assert self.systemStockageStateEvent.targetStockageAvailableMemory == 750
        assert self.systemStockageStateEvent.targetStockageUsagePercentage == 25.0
        assert self.systemStockageStateEvent.targetComponentName == "test component"
        assert self.systemStockageStateEvent.targetComponentType == "graphicCard"
        assert self.systemStockageStateEvent.targetSystemId == 7
        assert self.systemStockageStateEvent.targetId == 42
        assert self.systemStockageStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageStateEvent.targetClassName == "TestTarget"
        assert self.systemStockageStateEvent.targetClassId == 10
        assert self.systemStockageStateEvent.targetClassCode == 256
        assert self.systemStockageStateEvent.eventType == "systemStockageStateEvent"
        assert self.systemStockageStateEvent.event == "system stockage state event"
        assert self.systemStockageStateEvent.classType == "SystemStockageStateEvent"
        assert self.systemStockageStateEvent.className == "SystemStockageStateEvent"
        assert self.systemStockageStateEvent.isConform == True

    def test_creation(self):
        defaultSystemStockageStateEvent = SystemStockageStateEvent()
        assert defaultSystemStockageStateEvent.id == 0
        assert defaultSystemStockageStateEvent.readOnly == True
        assert defaultSystemStockageStateEvent.stateName == ""
        assert defaultSystemStockageStateEvent.oldState == ""
        assert defaultSystemStockageStateEvent.newState == ""
        assert defaultSystemStockageStateEvent.targetFolderPath == ""
        assert defaultSystemStockageStateEvent.targetFolderName == ""
        assert defaultSystemStockageStateEvent.targetFolderSize == -1
        assert defaultSystemStockageStateEvent.targetFolderFileCount == -1
        assert defaultSystemStockageStateEvent.targetStockageTotalMemory == -1
        assert defaultSystemStockageStateEvent.targetStockageAvailableMemory == -1
        assert defaultSystemStockageStateEvent.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageStateEvent.targetComponentName == ""
        assert defaultSystemStockageStateEvent.targetComponentType == ""
        assert defaultSystemStockageStateEvent.targetSystemId == 0
        assert defaultSystemStockageStateEvent.targetId == 0
        assert defaultSystemStockageStateEvent.targetClassUuid == ""
        assert defaultSystemStockageStateEvent.targetClassName == ""
        assert defaultSystemStockageStateEvent.targetClassId == 0
        assert defaultSystemStockageStateEvent.targetClassCode == 0
        assert defaultSystemStockageStateEvent.eventType == "systemStockageStateEvent"
        assert defaultSystemStockageStateEvent.event == "system stockage state event"
        assert defaultSystemStockageStateEvent.eventCode == 0
        assert defaultSystemStockageStateEvent.eventLevel == 0
        assert defaultSystemStockageStateEvent.classType == "SystemStockageStateEvent"
        assert defaultSystemStockageStateEvent.className == "SystemStockageStateEvent"
        assert defaultSystemStockageStateEvent.isConform == True

        with self.assertRaises(SystemStockageStateEvent):
            raise defaultSystemStockageStateEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageStateEvent
        with self.assertRaises(FolderStateEvent):
            raise defaultSystemStockageStateEvent
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageStateEvent
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemStockageStateEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageStateEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageStateEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageStateEvent
        with self.assertRaises(Event):
            raise defaultSystemStockageStateEvent

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                SystemStockageStateEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageStateEvent.to_dict()
        createdSystemStockageStateEvent = SystemStockageStateEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageStateEvent, SystemStockageStateEvent)
        assert createdSystemStockageStateEvent == self.systemStockageStateEvent
        assert createdSystemStockageStateEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageStateEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageStateEvent = SystemStockageStateEvent.__init_from_json__(self.systemStockageStateEvent.to_json())
        assert isinstance(createdSystemStockageStateEvent, SystemStockageStateEvent)
        assert createdSystemStockageStateEvent == self.systemStockageStateEvent

        with self.assertRaises(TypeError):
            SystemStockageStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageStateEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageStateEvent = SystemStockageStateEvent.__init_from_bytes__(self.systemStockageStateEvent.to_bytes())
        assert isinstance(createdSystemStockageStateEvent, SystemStockageStateEvent)
        assert createdSystemStockageStateEvent == self.systemStockageStateEvent

        with self.assertRaises(TypeError):
            SystemStockageStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageStateEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.systemStockageStateEvent, attributeName, newValue)
            assert getattr(self.systemStockageStateEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageStateEvent, attributeName, badValue)
            assert getattr(self.systemStockageStateEvent, attributeName) == newValue

            self.systemStockageStateEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageStateEvent, attributeName, newValue)
            self.systemStockageStateEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageStateEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.systemStockageStateEvent, attributeName)
            setattr(self.systemStockageStateEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageStateEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageStateEvent.check_attributes_conformity() == False
            assert self.systemStockageStateEvent.isConform == False
            assert str(self.systemStockageStateEvent) == NOT_CONFORM_TEXT

            setattr(self.systemStockageStateEvent, f"_{attributeName}", value)
            assert getattr(self.systemStockageStateEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageStateEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageStateEvent.set_target_from_instance(source) == True
        assert self.systemStockageStateEvent.targetId == 55
        assert self.systemStockageStateEvent.targetClassUuid == source.uuid
        assert self.systemStockageStateEvent.targetClassName == source.className
        assert self.systemStockageStateEvent.targetClassId == 12
        assert self.systemStockageStateEvent.targetClassCode == 0x120
        assert self.systemStockageStateEvent.targetComponentName == source.componentName
        assert self.systemStockageStateEvent.targetComponentType == source.componentType
        assert self.systemStockageStateEvent.targetSystemId == source.systemId
        assert self.systemStockageStateEvent.targetFolderPath == source.folderPath
        assert self.systemStockageStateEvent.targetFolderName == source.folderName
        assert self.systemStockageStateEvent.targetFolderSize == source.folderSize
        assert self.systemStockageStateEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageStateEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageStateEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageStateEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageStateEvent.set_target_from_instance(badSource) == False
        assert self.systemStockageStateEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageStateEvent.set_target_from_instance(source) == False

        self.systemStockageStateEvent.lock()
        assert self.systemStockageStateEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageStateEvent.set_target_from_component(source) == True
        assert self.systemStockageStateEvent.targetId == 55
        assert self.systemStockageStateEvent.targetClassUuid == source.uuid
        assert self.systemStockageStateEvent.targetClassName == source.className
        assert self.systemStockageStateEvent.targetClassId == 12
        assert self.systemStockageStateEvent.targetClassCode == 0x120
        assert self.systemStockageStateEvent.targetComponentName == source.componentName
        assert self.systemStockageStateEvent.targetComponentType == source.componentType
        assert self.systemStockageStateEvent.targetSystemId == source.systemId
        assert self.systemStockageStateEvent.targetFolderPath == source.folderPath
        assert self.systemStockageStateEvent.targetFolderName == source.folderName
        assert self.systemStockageStateEvent.targetFolderSize == source.folderSize
        assert self.systemStockageStateEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageStateEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageStateEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageStateEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageStateEvent.set_target_from_component(badSource) == False
        assert self.systemStockageStateEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageStateEvent.set_target_from_component(source) == False

        self.systemStockageStateEvent.lock()
        assert self.systemStockageStateEvent.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageStateEvent.set_target_from_folder(source) == True
        assert self.systemStockageStateEvent.targetId == 55
        assert self.systemStockageStateEvent.targetClassUuid == source.uuid
        assert self.systemStockageStateEvent.targetClassName == source.className
        assert self.systemStockageStateEvent.targetClassId == 12
        assert self.systemStockageStateEvent.targetClassCode == 0x120
        assert self.systemStockageStateEvent.targetComponentName == source.componentName
        assert self.systemStockageStateEvent.targetComponentType == source.componentType
        assert self.systemStockageStateEvent.targetSystemId == source.systemId
        assert self.systemStockageStateEvent.targetFolderPath == source.folderPath
        assert self.systemStockageStateEvent.targetFolderName == source.folderName
        assert self.systemStockageStateEvent.targetFolderSize == source.folderSize
        assert self.systemStockageStateEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageStateEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageStateEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageStateEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageStateEvent.set_target_from_folder(badSource) == False
        assert self.systemStockageStateEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageStateEvent.set_target_from_folder(source) == False

        self.systemStockageStateEvent.lock()
        assert self.systemStockageStateEvent.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageStateEvent.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.systemStockageStateEvent.stateName == "isActive"
        assert self.systemStockageStateEvent.oldState == "old"
        assert self.systemStockageStateEvent.newState == "new"
        assert self.systemStockageStateEvent.targetFolderPath == "data/new"
        assert self.systemStockageStateEvent.targetFolderName == "new"
        assert self.systemStockageStateEvent.targetFolderSize == 200
        assert self.systemStockageStateEvent.targetFolderFileCount == 13
        assert self.systemStockageStateEvent.targetStockageTotalMemory == 2000
        assert self.systemStockageStateEvent.targetStockageAvailableMemory == 100
        assert self.systemStockageStateEvent.targetStockageUsagePercentage == 95.5
        assert self.systemStockageStateEvent.targetComponentName == "new component"
        assert self.systemStockageStateEvent.targetComponentType == "soundCard"
        assert self.systemStockageStateEvent.targetSystemId == 8
        assert self.systemStockageStateEvent.targetId == 43
        assert self.systemStockageStateEvent.targetClassUuid == "new-target-uuid"
        assert self.systemStockageStateEvent.targetClassName == "NewTarget"
        assert self.systemStockageStateEvent.targetClassId == 11
        assert self.systemStockageStateEvent.targetClassCode == 257
        assert self.systemStockageStateEvent.description == "updated"

        assert self.systemStockageStateEvent.update({"unknownKey": 1}) == False
        assert self.systemStockageStateEvent.update("not_a_dict") == False
        assert self.systemStockageStateEvent.update({"readOnly": True}) == True
        assert self.systemStockageStateEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageStateEvent.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.systemStockageStateEvent.checksum
        assert "checksum" not in self.systemStockageStateEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageStateEvent(readOnly=False)
        assert target.from_dict(self.systemStockageStateEvent.to_dict()) == True
        assert target == self.systemStockageStateEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageStateEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageStateEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageStateEvent)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.systemStockageStateEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageStateEvent.uuid == "restored-uuid"
        assert self.systemStockageStateEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageStateEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageStateEvent.checksum
        assert self.systemStockageStateEvent.restore_identity({}) == False
        assert self.systemStockageStateEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageStateEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageStateEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageStateEvent.clone()
            assert clone.uuid != self.systemStockageStateEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageStateEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageStateEvent = self.build_systemStockageStateEvent(readOnly=True)
        assert lockedSystemStockageStateEvent.unlock() == True
        assert lockedSystemStockageStateEvent.instanceVersion == 2
        assert lockedSystemStockageStateEvent.unlock() == False
        assert lockedSystemStockageStateEvent.instanceVersion == 2
