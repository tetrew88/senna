"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageDeserialized import *

class Test_systemStockageDeserialized_u(unittest.TestCase):
    """
        testing class of the SystemStockageDeserialized

            attribute:
                systemStockageDeserialized: class to test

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

    def build_systemStockageDeserialized(self, readOnly: bool = False):
        return SystemStockageDeserialized(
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
            eventType="systemStockageDeserialized",
            event="system stockage deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageDeserialized",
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
            self.systemStockageDeserialized = self.build_systemStockageDeserialized()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageDeserialized, SystemStockageDeserialized)
        assert isinstance(self.systemStockageDeserialized, SystemStockageSerializationEvent)
        assert isinstance(self.systemStockageDeserialized, SystemStockageEvent)
        assert isinstance(self.systemStockageDeserialized, FolderDeserialized)
        assert isinstance(self.systemStockageDeserialized, FolderSerializationEvent)
        assert isinstance(self.systemStockageDeserialized, FolderEvent)
        assert isinstance(self.systemStockageDeserialized, SystemComponentDeserialized)
        assert isinstance(self.systemStockageDeserialized, SystemComponentSerializationEvent)
        assert isinstance(self.systemStockageDeserialized, SystemComponentEvent)
        assert isinstance(self.systemStockageDeserialized, ClassSerializationEvent)
        assert isinstance(self.systemStockageDeserialized, ClassEvent)
        assert isinstance(self.systemStockageDeserialized, Event)
        assert isinstance(self.systemStockageDeserialized, MainClass)
        assert isinstance(self.systemStockageDeserialized, Exception)

        assert self.systemStockageDeserialized.id == 1
        assert self.systemStockageDeserialized.serializationFormat == "json"
        assert self.systemStockageDeserialized.targetFolderPath == "data/disk"
        assert self.systemStockageDeserialized.targetFolderName == "disk"
        assert self.systemStockageDeserialized.targetFolderSize == 100
        assert self.systemStockageDeserialized.targetFolderFileCount == 12
        assert self.systemStockageDeserialized.targetStockageTotalMemory == 1000
        assert self.systemStockageDeserialized.targetStockageAvailableMemory == 750
        assert self.systemStockageDeserialized.targetStockageUsagePercentage == 25.0
        assert self.systemStockageDeserialized.targetComponentName == "test component"
        assert self.systemStockageDeserialized.targetComponentType == "graphicCard"
        assert self.systemStockageDeserialized.targetSystemId == 7
        assert self.systemStockageDeserialized.targetId == 42
        assert self.systemStockageDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageDeserialized.targetClassName == "TestTarget"
        assert self.systemStockageDeserialized.targetClassId == 10
        assert self.systemStockageDeserialized.targetClassCode == 256
        assert self.systemStockageDeserialized.eventType == "systemStockageDeserialized"
        assert self.systemStockageDeserialized.event == "system stockage deserialized"
        assert self.systemStockageDeserialized.classType == "SystemStockageDeserialized"
        assert self.systemStockageDeserialized.className == "SystemStockageDeserialized"
        assert self.systemStockageDeserialized.isConform == True

    def test_creation(self):
        defaultSystemStockageDeserialized = SystemStockageDeserialized()
        assert defaultSystemStockageDeserialized.id == 0
        assert defaultSystemStockageDeserialized.readOnly == True
        assert defaultSystemStockageDeserialized.serializationFormat == "json"
        assert defaultSystemStockageDeserialized.targetFolderPath == ""
        assert defaultSystemStockageDeserialized.targetFolderName == ""
        assert defaultSystemStockageDeserialized.targetFolderSize == -1
        assert defaultSystemStockageDeserialized.targetFolderFileCount == -1
        assert defaultSystemStockageDeserialized.targetStockageTotalMemory == -1
        assert defaultSystemStockageDeserialized.targetStockageAvailableMemory == -1
        assert defaultSystemStockageDeserialized.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageDeserialized.targetComponentName == ""
        assert defaultSystemStockageDeserialized.targetComponentType == ""
        assert defaultSystemStockageDeserialized.targetSystemId == 0
        assert defaultSystemStockageDeserialized.targetId == 0
        assert defaultSystemStockageDeserialized.targetClassUuid == ""
        assert defaultSystemStockageDeserialized.targetClassName == ""
        assert defaultSystemStockageDeserialized.targetClassId == 0
        assert defaultSystemStockageDeserialized.targetClassCode == 0
        assert defaultSystemStockageDeserialized.eventType == "systemStockageSerializationEvent"
        assert defaultSystemStockageDeserialized.event == "system stockage deserialized"
        assert defaultSystemStockageDeserialized.eventCode == 0
        assert defaultSystemStockageDeserialized.eventLevel == 0
        assert defaultSystemStockageDeserialized.classType == "SystemStockageDeserialized"
        assert defaultSystemStockageDeserialized.className == "SystemStockageDeserialized"
        assert defaultSystemStockageDeserialized.isConform == True

        with self.assertRaises(SystemStockageDeserialized):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(SystemStockageSerializationEvent):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(FolderDeserialized):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(FolderSerializationEvent):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(SystemComponentDeserialized):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageDeserialized
        with self.assertRaises(Event):
            raise defaultSystemStockageDeserialized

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
                SystemStockageDeserialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageDeserialized.to_dict()
        createdSystemStockageDeserialized = SystemStockageDeserialized.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageDeserialized, SystemStockageDeserialized)
        assert createdSystemStockageDeserialized == self.systemStockageDeserialized
        assert createdSystemStockageDeserialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageDeserialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageDeserialized = SystemStockageDeserialized.__init_from_json__(self.systemStockageDeserialized.to_json())
        assert isinstance(createdSystemStockageDeserialized, SystemStockageDeserialized)
        assert createdSystemStockageDeserialized == self.systemStockageDeserialized

        with self.assertRaises(TypeError):
            SystemStockageDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageDeserialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageDeserialized = SystemStockageDeserialized.__init_from_bytes__(self.systemStockageDeserialized.to_bytes())
        assert isinstance(createdSystemStockageDeserialized, SystemStockageDeserialized)
        assert createdSystemStockageDeserialized == self.systemStockageDeserialized

        with self.assertRaises(TypeError):
            SystemStockageDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageDeserialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageDeserialized, attributeName, newValue)
            assert getattr(self.systemStockageDeserialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageDeserialized, attributeName, badValue)
            assert getattr(self.systemStockageDeserialized, attributeName) == newValue

            self.systemStockageDeserialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageDeserialized, attributeName, newValue)
            self.systemStockageDeserialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageDeserialized.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageDeserialized, attributeName)
            setattr(self.systemStockageDeserialized, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageDeserialized, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageDeserialized.check_attributes_conformity() == False
            assert self.systemStockageDeserialized.isConform == False
            assert str(self.systemStockageDeserialized) == NOT_CONFORM_TEXT

            setattr(self.systemStockageDeserialized, f"_{attributeName}", value)
            assert getattr(self.systemStockageDeserialized, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageDeserialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageDeserialized.set_target_from_instance(source) == True
        assert self.systemStockageDeserialized.targetId == 55
        assert self.systemStockageDeserialized.targetClassUuid == source.uuid
        assert self.systemStockageDeserialized.targetClassName == source.className
        assert self.systemStockageDeserialized.targetClassId == 12
        assert self.systemStockageDeserialized.targetClassCode == 0x120
        assert self.systemStockageDeserialized.targetComponentName == source.componentName
        assert self.systemStockageDeserialized.targetComponentType == source.componentType
        assert self.systemStockageDeserialized.targetSystemId == source.systemId
        assert self.systemStockageDeserialized.targetFolderPath == source.folderPath
        assert self.systemStockageDeserialized.targetFolderName == source.folderName
        assert self.systemStockageDeserialized.targetFolderSize == source.folderSize
        assert self.systemStockageDeserialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDeserialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDeserialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDeserialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDeserialized.set_target_from_instance(badSource) == False
        assert self.systemStockageDeserialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageDeserialized.set_target_from_instance(source) == False

        self.systemStockageDeserialized.lock()
        assert self.systemStockageDeserialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageDeserialized.set_target_from_component(source) == True
        assert self.systemStockageDeserialized.targetId == 55
        assert self.systemStockageDeserialized.targetClassUuid == source.uuid
        assert self.systemStockageDeserialized.targetClassName == source.className
        assert self.systemStockageDeserialized.targetClassId == 12
        assert self.systemStockageDeserialized.targetClassCode == 0x120
        assert self.systemStockageDeserialized.targetComponentName == source.componentName
        assert self.systemStockageDeserialized.targetComponentType == source.componentType
        assert self.systemStockageDeserialized.targetSystemId == source.systemId
        assert self.systemStockageDeserialized.targetFolderPath == source.folderPath
        assert self.systemStockageDeserialized.targetFolderName == source.folderName
        assert self.systemStockageDeserialized.targetFolderSize == source.folderSize
        assert self.systemStockageDeserialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDeserialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDeserialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDeserialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDeserialized.set_target_from_component(badSource) == False
        assert self.systemStockageDeserialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageDeserialized.set_target_from_component(source) == False

        self.systemStockageDeserialized.lock()
        assert self.systemStockageDeserialized.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageDeserialized.set_target_from_folder(source) == True
        assert self.systemStockageDeserialized.targetId == 55
        assert self.systemStockageDeserialized.targetClassUuid == source.uuid
        assert self.systemStockageDeserialized.targetClassName == source.className
        assert self.systemStockageDeserialized.targetClassId == 12
        assert self.systemStockageDeserialized.targetClassCode == 0x120
        assert self.systemStockageDeserialized.targetComponentName == source.componentName
        assert self.systemStockageDeserialized.targetComponentType == source.componentType
        assert self.systemStockageDeserialized.targetSystemId == source.systemId
        assert self.systemStockageDeserialized.targetFolderPath == source.folderPath
        assert self.systemStockageDeserialized.targetFolderName == source.folderName
        assert self.systemStockageDeserialized.targetFolderSize == source.folderSize
        assert self.systemStockageDeserialized.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDeserialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDeserialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDeserialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDeserialized.set_target_from_folder(badSource) == False
        assert self.systemStockageDeserialized.targetId == 55

        source._componentName = 123
        assert self.systemStockageDeserialized.set_target_from_folder(source) == False

        self.systemStockageDeserialized.lock()
        assert self.systemStockageDeserialized.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageDeserialized.update({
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
        assert self.systemStockageDeserialized.serializationFormat == "bytes"
        assert self.systemStockageDeserialized.targetFolderPath == "data/new"
        assert self.systemStockageDeserialized.targetFolderName == "new"
        assert self.systemStockageDeserialized.targetFolderSize == 200
        assert self.systemStockageDeserialized.targetFolderFileCount == 13
        assert self.systemStockageDeserialized.targetStockageTotalMemory == 2000
        assert self.systemStockageDeserialized.targetStockageAvailableMemory == 100
        assert self.systemStockageDeserialized.targetStockageUsagePercentage == 95.5
        assert self.systemStockageDeserialized.targetComponentName == "new component"
        assert self.systemStockageDeserialized.targetComponentType == "soundCard"
        assert self.systemStockageDeserialized.targetSystemId == 8
        assert self.systemStockageDeserialized.targetId == 43
        assert self.systemStockageDeserialized.targetClassUuid == "new-target-uuid"
        assert self.systemStockageDeserialized.targetClassName == "NewTarget"
        assert self.systemStockageDeserialized.targetClassId == 11
        assert self.systemStockageDeserialized.targetClassCode == 257
        assert self.systemStockageDeserialized.description == "updated"

        assert self.systemStockageDeserialized.update({"unknownKey": 1}) == False
        assert self.systemStockageDeserialized.update("not_a_dict") == False
        assert self.systemStockageDeserialized.update({"readOnly": True}) == True
        assert self.systemStockageDeserialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageDeserialized.to_dict()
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
        assert data["checksum"] == self.systemStockageDeserialized.checksum
        assert "checksum" not in self.systemStockageDeserialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageDeserialized(readOnly=False)
        assert target.from_dict(self.systemStockageDeserialized.to_dict()) == True
        assert target == self.systemStockageDeserialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageDeserialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageDeserialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageDeserialized)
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
        assert self.systemStockageDeserialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageDeserialized.uuid == "restored-uuid"
        assert self.systemStockageDeserialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageDeserialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageDeserialized.checksum
        assert self.systemStockageDeserialized.restore_identity({}) == False
        assert self.systemStockageDeserialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageDeserialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageDeserialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageDeserialized.clone()
            assert clone.uuid != self.systemStockageDeserialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageDeserialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageDeserialized = self.build_systemStockageDeserialized(readOnly=True)
        assert lockedSystemStockageDeserialized.unlock() == True
        assert lockedSystemStockageDeserialized.instanceVersion == 2
        assert lockedSystemStockageDeserialized.unlock() == False
        assert lockedSystemStockageDeserialized.instanceVersion == 2
