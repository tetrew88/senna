"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageComparisonEvent import *

class Test_systemStockageComparisonEvent_u(unittest.TestCase):
    """
        testing class of the SystemStockageComparisonEvent

            attribute:
                systemStockageComparisonEvent: class to test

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

    def build_systemStockageComparisonEvent(self, readOnly: bool = False):
        return SystemStockageComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="systemStockageComparisonEvent",
            event="system stockage comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageComparisonEvent",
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
            self.systemStockageComparisonEvent = self.build_systemStockageComparisonEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageComparisonEvent, SystemStockageComparisonEvent)
        assert isinstance(self.systemStockageComparisonEvent, SystemStockageEvent)
        assert isinstance(self.systemStockageComparisonEvent, FolderComparisonEvent)
        assert isinstance(self.systemStockageComparisonEvent, FolderEvent)
        assert isinstance(self.systemStockageComparisonEvent, SystemComponentComparisonEvent)
        assert isinstance(self.systemStockageComparisonEvent, SystemComponentEvent)
        assert isinstance(self.systemStockageComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.systemStockageComparisonEvent, ClassEvent)
        assert isinstance(self.systemStockageComparisonEvent, Event)
        assert isinstance(self.systemStockageComparisonEvent, MainClass)
        assert isinstance(self.systemStockageComparisonEvent, Exception)

        assert self.systemStockageComparisonEvent.id == 1
        assert self.systemStockageComparisonEvent.comparedId == 50
        assert self.systemStockageComparisonEvent.comparedClassUuid == "test-compared-uuid"
        assert self.systemStockageComparisonEvent.comparedClassName == "TestCompared"
        assert self.systemStockageComparisonEvent.comparedClassId == 14
        assert self.systemStockageComparisonEvent.comparedClassCode == 320
        assert self.systemStockageComparisonEvent.targetFolderPath == "data/disk"
        assert self.systemStockageComparisonEvent.targetFolderName == "disk"
        assert self.systemStockageComparisonEvent.targetFolderSize == 100
        assert self.systemStockageComparisonEvent.targetFolderFileCount == 12
        assert self.systemStockageComparisonEvent.targetStockageTotalMemory == 1000
        assert self.systemStockageComparisonEvent.targetStockageAvailableMemory == 750
        assert self.systemStockageComparisonEvent.targetStockageUsagePercentage == 25.0
        assert self.systemStockageComparisonEvent.targetComponentName == "test component"
        assert self.systemStockageComparisonEvent.targetComponentType == "graphicCard"
        assert self.systemStockageComparisonEvent.targetSystemId == 7
        assert self.systemStockageComparisonEvent.targetId == 42
        assert self.systemStockageComparisonEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageComparisonEvent.targetClassName == "TestTarget"
        assert self.systemStockageComparisonEvent.targetClassId == 10
        assert self.systemStockageComparisonEvent.targetClassCode == 256
        assert self.systemStockageComparisonEvent.eventType == "systemStockageComparisonEvent"
        assert self.systemStockageComparisonEvent.event == "system stockage comparison event"
        assert self.systemStockageComparisonEvent.classType == "SystemStockageComparisonEvent"
        assert self.systemStockageComparisonEvent.className == "SystemStockageComparisonEvent"
        assert self.systemStockageComparisonEvent.isConform == True

    def test_creation(self):
        defaultSystemStockageComparisonEvent = SystemStockageComparisonEvent()
        assert defaultSystemStockageComparisonEvent.id == 0
        assert defaultSystemStockageComparisonEvent.readOnly == True
        assert defaultSystemStockageComparisonEvent.comparedId == 0
        assert defaultSystemStockageComparisonEvent.comparedClassUuid == ""
        assert defaultSystemStockageComparisonEvent.comparedClassName == ""
        assert defaultSystemStockageComparisonEvent.comparedClassId == 0
        assert defaultSystemStockageComparisonEvent.comparedClassCode == 0
        assert defaultSystemStockageComparisonEvent.targetFolderPath == ""
        assert defaultSystemStockageComparisonEvent.targetFolderName == ""
        assert defaultSystemStockageComparisonEvent.targetFolderSize == -1
        assert defaultSystemStockageComparisonEvent.targetFolderFileCount == -1
        assert defaultSystemStockageComparisonEvent.targetStockageTotalMemory == -1
        assert defaultSystemStockageComparisonEvent.targetStockageAvailableMemory == -1
        assert defaultSystemStockageComparisonEvent.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageComparisonEvent.targetComponentName == ""
        assert defaultSystemStockageComparisonEvent.targetComponentType == ""
        assert defaultSystemStockageComparisonEvent.targetSystemId == 0
        assert defaultSystemStockageComparisonEvent.targetId == 0
        assert defaultSystemStockageComparisonEvent.targetClassUuid == ""
        assert defaultSystemStockageComparisonEvent.targetClassName == ""
        assert defaultSystemStockageComparisonEvent.targetClassId == 0
        assert defaultSystemStockageComparisonEvent.targetClassCode == 0
        assert defaultSystemStockageComparisonEvent.eventType == "systemStockageComparisonEvent"
        assert defaultSystemStockageComparisonEvent.event == "system stockage comparison event"
        assert defaultSystemStockageComparisonEvent.eventCode == 0
        assert defaultSystemStockageComparisonEvent.eventLevel == 0
        assert defaultSystemStockageComparisonEvent.classType == "SystemStockageComparisonEvent"
        assert defaultSystemStockageComparisonEvent.className == "SystemStockageComparisonEvent"
        assert defaultSystemStockageComparisonEvent.isConform == True

        with self.assertRaises(SystemStockageComparisonEvent):
            raise defaultSystemStockageComparisonEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageComparisonEvent
        with self.assertRaises(FolderComparisonEvent):
            raise defaultSystemStockageComparisonEvent
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageComparisonEvent
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultSystemStockageComparisonEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemStockageComparisonEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageComparisonEvent
        with self.assertRaises(Event):
            raise defaultSystemStockageComparisonEvent

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                SystemStockageComparisonEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageComparisonEvent.to_dict()
        createdSystemStockageComparisonEvent = SystemStockageComparisonEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageComparisonEvent, SystemStockageComparisonEvent)
        assert createdSystemStockageComparisonEvent == self.systemStockageComparisonEvent
        assert createdSystemStockageComparisonEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageComparisonEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageComparisonEvent = SystemStockageComparisonEvent.__init_from_json__(self.systemStockageComparisonEvent.to_json())
        assert isinstance(createdSystemStockageComparisonEvent, SystemStockageComparisonEvent)
        assert createdSystemStockageComparisonEvent == self.systemStockageComparisonEvent

        with self.assertRaises(TypeError):
            SystemStockageComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageComparisonEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageComparisonEvent = SystemStockageComparisonEvent.__init_from_bytes__(self.systemStockageComparisonEvent.to_bytes())
        assert isinstance(createdSystemStockageComparisonEvent, SystemStockageComparisonEvent)
        assert createdSystemStockageComparisonEvent == self.systemStockageComparisonEvent

        with self.assertRaises(TypeError):
            SystemStockageComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageComparisonEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.systemStockageComparisonEvent, attributeName, newValue)
            assert getattr(self.systemStockageComparisonEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageComparisonEvent, attributeName, badValue)
            assert getattr(self.systemStockageComparisonEvent, attributeName) == newValue

            self.systemStockageComparisonEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageComparisonEvent, attributeName, newValue)
            self.systemStockageComparisonEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageComparisonEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.systemStockageComparisonEvent, attributeName)
            setattr(self.systemStockageComparisonEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageComparisonEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageComparisonEvent.check_attributes_conformity() == False
            assert self.systemStockageComparisonEvent.isConform == False
            assert str(self.systemStockageComparisonEvent) == NOT_CONFORM_TEXT

            setattr(self.systemStockageComparisonEvent, f"_{attributeName}", value)
            assert getattr(self.systemStockageComparisonEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageComparisonEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageComparisonEvent.set_target_from_instance(source) == True
        assert self.systemStockageComparisonEvent.targetId == 55
        assert self.systemStockageComparisonEvent.targetClassUuid == source.uuid
        assert self.systemStockageComparisonEvent.targetClassName == source.className
        assert self.systemStockageComparisonEvent.targetClassId == 12
        assert self.systemStockageComparisonEvent.targetClassCode == 0x120
        assert self.systemStockageComparisonEvent.targetComponentName == source.componentName
        assert self.systemStockageComparisonEvent.targetComponentType == source.componentType
        assert self.systemStockageComparisonEvent.targetSystemId == source.systemId
        assert self.systemStockageComparisonEvent.targetFolderPath == source.folderPath
        assert self.systemStockageComparisonEvent.targetFolderName == source.folderName
        assert self.systemStockageComparisonEvent.targetFolderSize == source.folderSize
        assert self.systemStockageComparisonEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageComparisonEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageComparisonEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageComparisonEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageComparisonEvent.set_target_from_instance(badSource) == False
        assert self.systemStockageComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageComparisonEvent.set_target_from_instance(source) == False

        self.systemStockageComparisonEvent.lock()
        assert self.systemStockageComparisonEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageComparisonEvent.set_target_from_component(source) == True
        assert self.systemStockageComparisonEvent.targetId == 55
        assert self.systemStockageComparisonEvent.targetClassUuid == source.uuid
        assert self.systemStockageComparisonEvent.targetClassName == source.className
        assert self.systemStockageComparisonEvent.targetClassId == 12
        assert self.systemStockageComparisonEvent.targetClassCode == 0x120
        assert self.systemStockageComparisonEvent.targetComponentName == source.componentName
        assert self.systemStockageComparisonEvent.targetComponentType == source.componentType
        assert self.systemStockageComparisonEvent.targetSystemId == source.systemId
        assert self.systemStockageComparisonEvent.targetFolderPath == source.folderPath
        assert self.systemStockageComparisonEvent.targetFolderName == source.folderName
        assert self.systemStockageComparisonEvent.targetFolderSize == source.folderSize
        assert self.systemStockageComparisonEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageComparisonEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageComparisonEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageComparisonEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageComparisonEvent.set_target_from_component(badSource) == False
        assert self.systemStockageComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageComparisonEvent.set_target_from_component(source) == False

        self.systemStockageComparisonEvent.lock()
        assert self.systemStockageComparisonEvent.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageComparisonEvent.set_target_from_folder(source) == True
        assert self.systemStockageComparisonEvent.targetId == 55
        assert self.systemStockageComparisonEvent.targetClassUuid == source.uuid
        assert self.systemStockageComparisonEvent.targetClassName == source.className
        assert self.systemStockageComparisonEvent.targetClassId == 12
        assert self.systemStockageComparisonEvent.targetClassCode == 0x120
        assert self.systemStockageComparisonEvent.targetComponentName == source.componentName
        assert self.systemStockageComparisonEvent.targetComponentType == source.componentType
        assert self.systemStockageComparisonEvent.targetSystemId == source.systemId
        assert self.systemStockageComparisonEvent.targetFolderPath == source.folderPath
        assert self.systemStockageComparisonEvent.targetFolderName == source.folderName
        assert self.systemStockageComparisonEvent.targetFolderSize == source.folderSize
        assert self.systemStockageComparisonEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageComparisonEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageComparisonEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageComparisonEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageComparisonEvent.set_target_from_folder(badSource) == False
        assert self.systemStockageComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.systemStockageComparisonEvent.set_target_from_folder(source) == False

        self.systemStockageComparisonEvent.lock()
        assert self.systemStockageComparisonEvent.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageComparisonEvent.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.systemStockageComparisonEvent.comparedId == 51
        assert self.systemStockageComparisonEvent.comparedClassUuid == "new-compared-uuid"
        assert self.systemStockageComparisonEvent.comparedClassName == "NewCompared"
        assert self.systemStockageComparisonEvent.comparedClassId == 15
        assert self.systemStockageComparisonEvent.comparedClassCode == 321
        assert self.systemStockageComparisonEvent.targetFolderPath == "data/new"
        assert self.systemStockageComparisonEvent.targetFolderName == "new"
        assert self.systemStockageComparisonEvent.targetFolderSize == 200
        assert self.systemStockageComparisonEvent.targetFolderFileCount == 13
        assert self.systemStockageComparisonEvent.targetStockageTotalMemory == 2000
        assert self.systemStockageComparisonEvent.targetStockageAvailableMemory == 100
        assert self.systemStockageComparisonEvent.targetStockageUsagePercentage == 95.5
        assert self.systemStockageComparisonEvent.targetComponentName == "new component"
        assert self.systemStockageComparisonEvent.targetComponentType == "soundCard"
        assert self.systemStockageComparisonEvent.targetSystemId == 8
        assert self.systemStockageComparisonEvent.targetId == 43
        assert self.systemStockageComparisonEvent.targetClassUuid == "new-target-uuid"
        assert self.systemStockageComparisonEvent.targetClassName == "NewTarget"
        assert self.systemStockageComparisonEvent.targetClassId == 11
        assert self.systemStockageComparisonEvent.targetClassCode == 257
        assert self.systemStockageComparisonEvent.description == "updated"

        assert self.systemStockageComparisonEvent.update({"unknownKey": 1}) == False
        assert self.systemStockageComparisonEvent.update("not_a_dict") == False
        assert self.systemStockageComparisonEvent.update({"readOnly": True}) == True
        assert self.systemStockageComparisonEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageComparisonEvent.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.systemStockageComparisonEvent.checksum
        assert "checksum" not in self.systemStockageComparisonEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageComparisonEvent(readOnly=False)
        assert target.from_dict(self.systemStockageComparisonEvent.to_dict()) == True
        assert target == self.systemStockageComparisonEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageComparisonEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageComparisonEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageComparisonEvent)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.systemStockageComparisonEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageComparisonEvent.uuid == "restored-uuid"
        assert self.systemStockageComparisonEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageComparisonEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageComparisonEvent.checksum
        assert self.systemStockageComparisonEvent.restore_identity({}) == False
        assert self.systemStockageComparisonEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageComparisonEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageComparisonEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageComparisonEvent.clone()
            assert clone.uuid != self.systemStockageComparisonEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageComparisonEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageComparisonEvent = self.build_systemStockageComparisonEvent(readOnly=True)
        assert lockedSystemStockageComparisonEvent.unlock() == True
        assert lockedSystemStockageComparisonEvent.instanceVersion == 2
        assert lockedSystemStockageComparisonEvent.unlock() == False
        assert lockedSystemStockageComparisonEvent.instanceVersion == 2
