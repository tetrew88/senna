"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageExpired import *

class Test_systemStockageExpired_u(unittest.TestCase):
    """
        testing class of the SystemStockageExpired

            attribute:
                systemStockageExpired: class to test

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

    def build_systemStockageExpired(self, readOnly: bool = False):
        return SystemStockageExpired(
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
            eventType="systemStockageExpired",
            event="system stockage expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageExpired",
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
            self.systemStockageExpired = self.build_systemStockageExpired()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageExpired, SystemStockageExpired)
        assert isinstance(self.systemStockageExpired, SystemStockageLifeCycleEvent)
        assert isinstance(self.systemStockageExpired, SystemStockageEvent)
        assert isinstance(self.systemStockageExpired, FolderExpired)
        assert isinstance(self.systemStockageExpired, FolderLifeCycleEvent)
        assert isinstance(self.systemStockageExpired, FolderEvent)
        assert isinstance(self.systemStockageExpired, SystemComponentExpired)
        assert isinstance(self.systemStockageExpired, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemStockageExpired, SystemComponentEvent)
        assert isinstance(self.systemStockageExpired, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageExpired, ClassEvent)
        assert isinstance(self.systemStockageExpired, Event)
        assert isinstance(self.systemStockageExpired, MainClass)
        assert isinstance(self.systemStockageExpired, Exception)

        assert self.systemStockageExpired.id == 1
        assert self.systemStockageExpired.targetFolderPath == "data/disk"
        assert self.systemStockageExpired.targetFolderName == "disk"
        assert self.systemStockageExpired.targetFolderSize == 100
        assert self.systemStockageExpired.targetFolderFileCount == 12
        assert self.systemStockageExpired.targetStockageTotalMemory == 1000
        assert self.systemStockageExpired.targetStockageAvailableMemory == 750
        assert self.systemStockageExpired.targetStockageUsagePercentage == 25.0
        assert self.systemStockageExpired.targetComponentName == "test component"
        assert self.systemStockageExpired.targetComponentType == "graphicCard"
        assert self.systemStockageExpired.targetSystemId == 7
        assert self.systemStockageExpired.targetId == 42
        assert self.systemStockageExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageExpired.targetClassName == "TestTarget"
        assert self.systemStockageExpired.targetClassId == 10
        assert self.systemStockageExpired.targetClassCode == 256
        assert self.systemStockageExpired.eventType == "systemStockageExpired"
        assert self.systemStockageExpired.event == "system stockage expired"
        assert self.systemStockageExpired.classType == "SystemStockageExpired"
        assert self.systemStockageExpired.className == "SystemStockageExpired"
        assert self.systemStockageExpired.isConform == True

    def test_creation(self):
        defaultSystemStockageExpired = SystemStockageExpired()
        assert defaultSystemStockageExpired.id == 0
        assert defaultSystemStockageExpired.readOnly == True
        assert defaultSystemStockageExpired.targetFolderPath == ""
        assert defaultSystemStockageExpired.targetFolderName == ""
        assert defaultSystemStockageExpired.targetFolderSize == -1
        assert defaultSystemStockageExpired.targetFolderFileCount == -1
        assert defaultSystemStockageExpired.targetStockageTotalMemory == -1
        assert defaultSystemStockageExpired.targetStockageAvailableMemory == -1
        assert defaultSystemStockageExpired.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageExpired.targetComponentName == ""
        assert defaultSystemStockageExpired.targetComponentType == ""
        assert defaultSystemStockageExpired.targetSystemId == 0
        assert defaultSystemStockageExpired.targetId == 0
        assert defaultSystemStockageExpired.targetClassUuid == ""
        assert defaultSystemStockageExpired.targetClassName == ""
        assert defaultSystemStockageExpired.targetClassId == 0
        assert defaultSystemStockageExpired.targetClassCode == 0
        assert defaultSystemStockageExpired.eventType == "systemStockageLifeCycleEvent"
        assert defaultSystemStockageExpired.event == "system stockage expired"
        assert defaultSystemStockageExpired.eventCode == 0
        assert defaultSystemStockageExpired.eventLevel == 0
        assert defaultSystemStockageExpired.classType == "SystemStockageExpired"
        assert defaultSystemStockageExpired.className == "SystemStockageExpired"
        assert defaultSystemStockageExpired.isConform == True

        with self.assertRaises(SystemStockageExpired):
            raise defaultSystemStockageExpired
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultSystemStockageExpired
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageExpired
        with self.assertRaises(FolderExpired):
            raise defaultSystemStockageExpired
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultSystemStockageExpired
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageExpired
        with self.assertRaises(SystemComponentExpired):
            raise defaultSystemStockageExpired
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemStockageExpired
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageExpired
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageExpired
        with self.assertRaises(Event):
            raise defaultSystemStockageExpired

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
                SystemStockageExpired(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageExpired.to_dict()
        createdSystemStockageExpired = SystemStockageExpired.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageExpired, SystemStockageExpired)
        assert createdSystemStockageExpired == self.systemStockageExpired
        assert createdSystemStockageExpired.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageExpired.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageExpired = SystemStockageExpired.__init_from_json__(self.systemStockageExpired.to_json())
        assert isinstance(createdSystemStockageExpired, SystemStockageExpired)
        assert createdSystemStockageExpired == self.systemStockageExpired

        with self.assertRaises(TypeError):
            SystemStockageExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageExpired.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageExpired = SystemStockageExpired.__init_from_bytes__(self.systemStockageExpired.to_bytes())
        assert isinstance(createdSystemStockageExpired, SystemStockageExpired)
        assert createdSystemStockageExpired == self.systemStockageExpired

        with self.assertRaises(TypeError):
            SystemStockageExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageExpired.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageExpired, attributeName, newValue)
            assert getattr(self.systemStockageExpired, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageExpired, attributeName, badValue)
            assert getattr(self.systemStockageExpired, attributeName) == newValue

            self.systemStockageExpired.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageExpired, attributeName, newValue)
            self.systemStockageExpired.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageExpired.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageExpired, attributeName)
            setattr(self.systemStockageExpired, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageExpired, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageExpired.check_attributes_conformity() == False
            assert self.systemStockageExpired.isConform == False
            assert str(self.systemStockageExpired) == NOT_CONFORM_TEXT

            setattr(self.systemStockageExpired, f"_{attributeName}", value)
            assert getattr(self.systemStockageExpired, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageExpired.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageExpired.set_target_from_instance(source) == True
        assert self.systemStockageExpired.targetId == 55
        assert self.systemStockageExpired.targetClassUuid == source.uuid
        assert self.systemStockageExpired.targetClassName == source.className
        assert self.systemStockageExpired.targetClassId == 12
        assert self.systemStockageExpired.targetClassCode == 0x120
        assert self.systemStockageExpired.targetComponentName == source.componentName
        assert self.systemStockageExpired.targetComponentType == source.componentType
        assert self.systemStockageExpired.targetSystemId == source.systemId
        assert self.systemStockageExpired.targetFolderPath == source.folderPath
        assert self.systemStockageExpired.targetFolderName == source.folderName
        assert self.systemStockageExpired.targetFolderSize == source.folderSize
        assert self.systemStockageExpired.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExpired.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExpired.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExpired.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExpired.set_target_from_instance(badSource) == False
        assert self.systemStockageExpired.targetId == 55

        source._componentName = 123
        assert self.systemStockageExpired.set_target_from_instance(source) == False

        self.systemStockageExpired.lock()
        assert self.systemStockageExpired.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageExpired.set_target_from_component(source) == True
        assert self.systemStockageExpired.targetId == 55
        assert self.systemStockageExpired.targetClassUuid == source.uuid
        assert self.systemStockageExpired.targetClassName == source.className
        assert self.systemStockageExpired.targetClassId == 12
        assert self.systemStockageExpired.targetClassCode == 0x120
        assert self.systemStockageExpired.targetComponentName == source.componentName
        assert self.systemStockageExpired.targetComponentType == source.componentType
        assert self.systemStockageExpired.targetSystemId == source.systemId
        assert self.systemStockageExpired.targetFolderPath == source.folderPath
        assert self.systemStockageExpired.targetFolderName == source.folderName
        assert self.systemStockageExpired.targetFolderSize == source.folderSize
        assert self.systemStockageExpired.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExpired.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExpired.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExpired.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExpired.set_target_from_component(badSource) == False
        assert self.systemStockageExpired.targetId == 55

        source._componentName = 123
        assert self.systemStockageExpired.set_target_from_component(source) == False

        self.systemStockageExpired.lock()
        assert self.systemStockageExpired.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageExpired.set_target_from_folder(source) == True
        assert self.systemStockageExpired.targetId == 55
        assert self.systemStockageExpired.targetClassUuid == source.uuid
        assert self.systemStockageExpired.targetClassName == source.className
        assert self.systemStockageExpired.targetClassId == 12
        assert self.systemStockageExpired.targetClassCode == 0x120
        assert self.systemStockageExpired.targetComponentName == source.componentName
        assert self.systemStockageExpired.targetComponentType == source.componentType
        assert self.systemStockageExpired.targetSystemId == source.systemId
        assert self.systemStockageExpired.targetFolderPath == source.folderPath
        assert self.systemStockageExpired.targetFolderName == source.folderName
        assert self.systemStockageExpired.targetFolderSize == source.folderSize
        assert self.systemStockageExpired.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExpired.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExpired.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExpired.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageExpired.set_target_from_folder(badSource) == False
        assert self.systemStockageExpired.targetId == 55

        source._componentName = 123
        assert self.systemStockageExpired.set_target_from_folder(source) == False

        self.systemStockageExpired.lock()
        assert self.systemStockageExpired.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageExpired.update({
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
        assert self.systemStockageExpired.targetFolderPath == "data/new"
        assert self.systemStockageExpired.targetFolderName == "new"
        assert self.systemStockageExpired.targetFolderSize == 200
        assert self.systemStockageExpired.targetFolderFileCount == 13
        assert self.systemStockageExpired.targetStockageTotalMemory == 2000
        assert self.systemStockageExpired.targetStockageAvailableMemory == 100
        assert self.systemStockageExpired.targetStockageUsagePercentage == 95.5
        assert self.systemStockageExpired.targetComponentName == "new component"
        assert self.systemStockageExpired.targetComponentType == "soundCard"
        assert self.systemStockageExpired.targetSystemId == 8
        assert self.systemStockageExpired.targetId == 43
        assert self.systemStockageExpired.targetClassUuid == "new-target-uuid"
        assert self.systemStockageExpired.targetClassName == "NewTarget"
        assert self.systemStockageExpired.targetClassId == 11
        assert self.systemStockageExpired.targetClassCode == 257
        assert self.systemStockageExpired.description == "updated"

        assert self.systemStockageExpired.update({"unknownKey": 1}) == False
        assert self.systemStockageExpired.update("not_a_dict") == False
        assert self.systemStockageExpired.update({"readOnly": True}) == True
        assert self.systemStockageExpired.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageExpired.to_dict()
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
        assert data["checksum"] == self.systemStockageExpired.checksum
        assert "checksum" not in self.systemStockageExpired.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageExpired(readOnly=False)
        assert target.from_dict(self.systemStockageExpired.to_dict()) == True
        assert target == self.systemStockageExpired

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageExpired.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageExpired.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageExpired)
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
        assert self.systemStockageExpired.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageExpired.uuid == "restored-uuid"
        assert self.systemStockageExpired.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageExpired.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageExpired.checksum
        assert self.systemStockageExpired.restore_identity({}) == False
        assert self.systemStockageExpired.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageExpired.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageExpired.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageExpired.clone()
            assert clone.uuid != self.systemStockageExpired.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageExpired.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageExpired = self.build_systemStockageExpired(readOnly=True)
        assert lockedSystemStockageExpired.unlock() == True
        assert lockedSystemStockageExpired.instanceVersion == 2
        assert lockedSystemStockageExpired.unlock() == False
        assert lockedSystemStockageExpired.instanceVersion == 2
