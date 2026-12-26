"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerialized import *

class Test_systemStockageSerialized_u(unittest.TestCase):
    """
        testing class of the SystemStockageSerialized

            attribute:
                systemStockageSerialized: class to test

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

    def build_systemStockageSerialized(self, readOnly: bool = False):
        return SystemStockageSerialized(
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
            eventType="systemStockageSerialized",
            event="system stockage serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageSerialized",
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
            self.systemStockageSerialized = self.build_systemStockageSerialized()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageSerialized, SystemStockageSerialized)
        assert isinstance(self.systemStockageSerialized, SystemStockageSerializationEvent)
        assert isinstance(self.systemStockageSerialized, SystemStockageEvent)
        assert isinstance(self.systemStockageSerialized, FolderSerialized)
        assert isinstance(self.systemStockageSerialized, FolderSerializationEvent)
        assert isinstance(self.systemStockageSerialized, FolderEvent)
        assert isinstance(self.systemStockageSerialized, SystemComponentSerialized)
        assert isinstance(self.systemStockageSerialized, SystemComponentSerializationEvent)
        assert isinstance(self.systemStockageSerialized, SystemComponentEvent)
        assert isinstance(self.systemStockageSerialized, ClassSerializationEvent)
        assert isinstance(self.systemStockageSerialized, ClassEvent)
        assert isinstance(self.systemStockageSerialized, Event)
        assert isinstance(self.systemStockageSerialized, MainClass)
        assert isinstance(self.systemStockageSerialized, Exception)

        assert self.systemStockageSerialized.id == 1
        assert self.systemStockageSerialized.serializationFormat == "json"
        assert self.systemStockageSerialized.targetFolderPath == "data/disk"
        assert self.systemStockageSerialized.targetFolderName == "disk"
        assert self.systemStockageSerialized.targetFolderSize == 100
        assert self.systemStockageSerialized.targetFolderFileCount == 12
        assert self.systemStockageSerialized.targetStockageTotalMemory == 1000
        assert self.systemStockageSerialized.targetStockageAvailableMemory == 750
        assert self.systemStockageSerialized.targetStockageUsagePercentage == 25.0
        assert self.systemStockageSerialized.targetComponentName == "test component"
        assert self.systemStockageSerialized.targetComponentType == "graphicCard"
        assert self.systemStockageSerialized.targetSystemId == 7
        assert self.systemStockageSerialized.targetId == 42
        assert self.systemStockageSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageSerialized.targetClassName == "TestTarget"
        assert self.systemStockageSerialized.targetClassId == 10
        assert self.systemStockageSerialized.targetClassCode == 256
        assert self.systemStockageSerialized.eventType == "systemStockageSerialized"
        assert self.systemStockageSerialized.event == "system stockage serialized"
        assert self.systemStockageSerialized.classType == "SystemStockageSerialized"
        assert self.systemStockageSerialized.className == "SystemStockageSerialized"
        assert self.systemStockageSerialized.isConform == True

    def test_creation(self):
        defaultSystemStockageSerialized = SystemStockageSerialized()
        assert defaultSystemStockageSerialized.id == 0
        assert defaultSystemStockageSerialized.readOnly == True
        assert defaultSystemStockageSerialized.serializationFormat == "json"
        assert defaultSystemStockageSerialized.targetFolderPath == ""
        assert defaultSystemStockageSerialized.targetFolderName == ""
        assert defaultSystemStockageSerialized.targetFolderSize == -1
        assert defaultSystemStockageSerialized.targetFolderFileCount == -1
        assert defaultSystemStockageSerialized.targetStockageTotalMemory == -1
        assert defaultSystemStockageSerialized.targetStockageAvailableMemory == -1
        assert defaultSystemStockageSerialized.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageSerialized.targetComponentName == ""
        assert defaultSystemStockageSerialized.targetComponentType == ""
        assert defaultSystemStockageSerialized.targetSystemId == 0
        assert defaultSystemStockageSerialized.targetId == 0
        assert defaultSystemStockageSerialized.targetClassUuid == ""
        assert defaultSystemStockageSerialized.targetClassName == ""
        assert defaultSystemStockageSerialized.targetClassId == 0
        assert defaultSystemStockageSerialized.targetClassCode == 0
        assert defaultSystemStockageSerialized.eventType == "systemStockageSerializationEvent"
        assert defaultSystemStockageSerialized.event == "system stockage serialized"
        assert defaultSystemStockageSerialized.eventCode == 0
        assert defaultSystemStockageSerialized.eventLevel == 0
        assert defaultSystemStockageSerialized.classType == "SystemStockageSerialized"
        assert defaultSystemStockageSerialized.className == "SystemStockageSerialized"
        assert defaultSystemStockageSerialized.isConform == True

        with self.assertRaises(SystemStockageSerialized):
            raise defaultSystemStockageSerialized
        with self.assertRaises(SystemStockageSerializationEvent):
            raise defaultSystemStockageSerialized
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageSerialized
        with self.assertRaises(FolderSerialized):
            raise defaultSystemStockageSerialized
        with self.assertRaises(FolderSerializationEvent):
            raise defaultSystemStockageSerialized
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageSerialized
        with self.assertRaises(SystemComponentSerialized):
            raise defaultSystemStockageSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultSystemStockageSerialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemStockageSerialized
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageSerialized
        with self.assertRaises(Event):
            raise defaultSystemStockageSerialized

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
                SystemStockageSerialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageSerialized.to_dict()
        createdSystemStockageSerialized = SystemStockageSerialized.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageSerialized, SystemStockageSerialized)
        assert createdSystemStockageSerialized == self.systemStockageSerialized
        assert createdSystemStockageSerialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageSerialized = SystemStockageSerialized.__init_from_json__(self.systemStockageSerialized.to_json())
        assert isinstance(createdSystemStockageSerialized, SystemStockageSerialized)
        assert createdSystemStockageSerialized == self.systemStockageSerialized

        with self.assertRaises(TypeError):
            SystemStockageSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageSerialized = SystemStockageSerialized.__init_from_bytes__(self.systemStockageSerialized.to_bytes())
        assert isinstance(createdSystemStockageSerialized, SystemStockageSerialized)
        assert createdSystemStockageSerialized == self.systemStockageSerialized

        with self.assertRaises(TypeError):
            SystemStockageSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageSerialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageSerialized, attributeName, newValue)
            assert getattr(self.systemStockageSerialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageSerialized, attributeName, badValue)
            assert getattr(self.systemStockageSerialized, attributeName) == newValue

            self.systemStockageSerialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageSerialized, attributeName, newValue)
            self.systemStockageSerialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageSerialized.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageSerialized, attributeName)
            setattr(self.systemStockageSerialized, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageSerialized, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageSerialized.check_attributes_conformity() == False
            assert self.systemStockageSerialized.isConform == False
            assert str(self.systemStockageSerialized) == NOT_CONFORM_TEXT

            setattr(self.systemStockageSerialized, f"_{attributeName}", value)
            assert getattr(self.systemStockageSerialized, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageSerialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageSerialized.set_target_from_instance(source) == True
        assert self.systemStockageSerialized.targetId == 55
        assert self.systemStockageSerialized.targetClassUuid == source.uuid
        assert self.systemStockageSerialized.targetClassName == source.className
        assert self.systemStockageSerialized.targetClassId == 12
        assert self.systemStockageSerialized.targetClassCode == 0x120
        assert self.systemStockageSerialized.targetComponentName == source.componentName
        assert self.systemStockageSerialized.targetComponentType == source.componentType
        assert self.systemStockageSerialized.targetSystemId == source.systemId
        assert self.systemStockageSerialized.targetFolderPath == source.folderPath
        assert self.systemStockageSerialized.targetFolderName == source.folderName
        assert self.systemStockageSerialized.targetFolderSize == source.folderSize
        assert self.systemStockageSerialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerialized.set_target_from_instance(badSource) == False
        assert self.systemStockageSerialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerialized.set_target_from_instance(source) == False

        self.systemStockageSerialized.lock()
        assert self.systemStockageSerialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageSerialized.set_target_from_component(source) == True
        assert self.systemStockageSerialized.targetId == 55
        assert self.systemStockageSerialized.targetClassUuid == source.uuid
        assert self.systemStockageSerialized.targetClassName == source.className
        assert self.systemStockageSerialized.targetClassId == 12
        assert self.systemStockageSerialized.targetClassCode == 0x120
        assert self.systemStockageSerialized.targetComponentName == source.componentName
        assert self.systemStockageSerialized.targetComponentType == source.componentType
        assert self.systemStockageSerialized.targetSystemId == source.systemId
        assert self.systemStockageSerialized.targetFolderPath == source.folderPath
        assert self.systemStockageSerialized.targetFolderName == source.folderName
        assert self.systemStockageSerialized.targetFolderSize == source.folderSize
        assert self.systemStockageSerialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerialized.set_target_from_component(badSource) == False
        assert self.systemStockageSerialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerialized.set_target_from_component(source) == False

        self.systemStockageSerialized.lock()
        assert self.systemStockageSerialized.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageSerialized.set_target_from_folder(source) == True
        assert self.systemStockageSerialized.targetId == 55
        assert self.systemStockageSerialized.targetClassUuid == source.uuid
        assert self.systemStockageSerialized.targetClassName == source.className
        assert self.systemStockageSerialized.targetClassId == 12
        assert self.systemStockageSerialized.targetClassCode == 0x120
        assert self.systemStockageSerialized.targetComponentName == source.componentName
        assert self.systemStockageSerialized.targetComponentType == source.componentType
        assert self.systemStockageSerialized.targetSystemId == source.systemId
        assert self.systemStockageSerialized.targetFolderPath == source.folderPath
        assert self.systemStockageSerialized.targetFolderName == source.folderName
        assert self.systemStockageSerialized.targetFolderSize == source.folderSize
        assert self.systemStockageSerialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSerialized.set_target_from_folder(badSource) == False
        assert self.systemStockageSerialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageSerialized.set_target_from_folder(source) == False

        self.systemStockageSerialized.lock()
        assert self.systemStockageSerialized.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageSerialized.update({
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
        assert self.systemStockageSerialized.serializationFormat == "bytes"
        assert self.systemStockageSerialized.targetFolderPath == "data/new"
        assert self.systemStockageSerialized.targetFolderName == "new"
        assert self.systemStockageSerialized.targetFolderSize == 200
        assert self.systemStockageSerialized.targetFolderFileCount == 13
        assert self.systemStockageSerialized.targetStockageTotalMemory == 2000
        assert self.systemStockageSerialized.targetStockageAvailableMemory == 100
        assert self.systemStockageSerialized.targetStockageUsagePercentage == 95.5
        assert self.systemStockageSerialized.targetComponentName == "new component"
        assert self.systemStockageSerialized.targetComponentType == "soundCard"
        assert self.systemStockageSerialized.targetSystemId == 8
        assert self.systemStockageSerialized.targetId == 43
        assert self.systemStockageSerialized.targetClassUuid == "new-target-uuid"
        assert self.systemStockageSerialized.targetClassName == "NewTarget"
        assert self.systemStockageSerialized.targetClassId == 11
        assert self.systemStockageSerialized.targetClassCode == 257
        assert self.systemStockageSerialized.description == "updated"

        assert self.systemStockageSerialized.update({"unknownKey": 1}) == False
        assert self.systemStockageSerialized.update("not_a_dict") == False
        assert self.systemStockageSerialized.update({"readOnly": True}) == True
        assert self.systemStockageSerialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageSerialized.to_dict()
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
        assert data["checksum"] == self.systemStockageSerialized.checksum
        assert "checksum" not in self.systemStockageSerialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageSerialized(readOnly=False)
        assert target.from_dict(self.systemStockageSerialized.to_dict()) == True
        assert target == self.systemStockageSerialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageSerialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageSerialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageSerialized)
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
        assert self.systemStockageSerialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageSerialized.uuid == "restored-uuid"
        assert self.systemStockageSerialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageSerialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageSerialized.checksum
        assert self.systemStockageSerialized.restore_identity({}) == False
        assert self.systemStockageSerialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageSerialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageSerialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageSerialized.clone()
            assert clone.uuid != self.systemStockageSerialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageSerialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageSerialized = self.build_systemStockageSerialized(readOnly=True)
        assert lockedSystemStockageSerialized.unlock() == True
        assert lockedSystemStockageSerialized.instanceVersion == 2
        assert lockedSystemStockageSerialized.unlock() == False
        assert lockedSystemStockageSerialized.instanceVersion == 2
