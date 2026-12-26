"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageDisabled import *

class Test_systemStockageDisabled_u(unittest.TestCase):
    """
        testing class of the SystemStockageDisabled

            attribute:
                systemStockageDisabled: class to test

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

    def build_systemStockageDisabled(self, readOnly: bool = False):
        return SystemStockageDisabled(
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
            eventType="systemStockageDisabled",
            event="system stockage disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageDisabled",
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
            self.systemStockageDisabled = self.build_systemStockageDisabled()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageDisabled, SystemStockageDisabled)
        assert isinstance(self.systemStockageDisabled, SystemStockageStateChanged)
        assert isinstance(self.systemStockageDisabled, SystemStockageStateEvent)
        assert isinstance(self.systemStockageDisabled, SystemStockageEvent)
        assert isinstance(self.systemStockageDisabled, FolderDisabled)
        assert isinstance(self.systemStockageDisabled, FolderStateChanged)
        assert isinstance(self.systemStockageDisabled, FolderStateEvent)
        assert isinstance(self.systemStockageDisabled, FolderEvent)
        assert isinstance(self.systemStockageDisabled, SystemComponentDisabled)
        assert isinstance(self.systemStockageDisabled, SystemComponentStateChanged)
        assert isinstance(self.systemStockageDisabled, SystemComponentStateEvent)
        assert isinstance(self.systemStockageDisabled, SystemComponentEvent)
        assert isinstance(self.systemStockageDisabled, ClassStateEvent)
        assert isinstance(self.systemStockageDisabled, ClassEvent)
        assert isinstance(self.systemStockageDisabled, Event)
        assert isinstance(self.systemStockageDisabled, MainClass)
        assert isinstance(self.systemStockageDisabled, Exception)

        assert self.systemStockageDisabled.id == 1
        assert self.systemStockageDisabled.stateName == "readOnly"
        assert self.systemStockageDisabled.oldState == "False"
        assert self.systemStockageDisabled.newState == "True"
        assert self.systemStockageDisabled.targetFolderPath == "data/disk"
        assert self.systemStockageDisabled.targetFolderName == "disk"
        assert self.systemStockageDisabled.targetFolderSize == 100
        assert self.systemStockageDisabled.targetFolderFileCount == 12
        assert self.systemStockageDisabled.targetStockageTotalMemory == 1000
        assert self.systemStockageDisabled.targetStockageAvailableMemory == 750
        assert self.systemStockageDisabled.targetStockageUsagePercentage == 25.0
        assert self.systemStockageDisabled.targetComponentName == "test component"
        assert self.systemStockageDisabled.targetComponentType == "graphicCard"
        assert self.systemStockageDisabled.targetSystemId == 7
        assert self.systemStockageDisabled.targetId == 42
        assert self.systemStockageDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageDisabled.targetClassName == "TestTarget"
        assert self.systemStockageDisabled.targetClassId == 10
        assert self.systemStockageDisabled.targetClassCode == 256
        assert self.systemStockageDisabled.eventType == "systemStockageDisabled"
        assert self.systemStockageDisabled.event == "system stockage disabled"
        assert self.systemStockageDisabled.classType == "SystemStockageDisabled"
        assert self.systemStockageDisabled.className == "SystemStockageDisabled"
        assert self.systemStockageDisabled.isConform == True

    def test_creation(self):
        defaultSystemStockageDisabled = SystemStockageDisabled()
        assert defaultSystemStockageDisabled.id == 0
        assert defaultSystemStockageDisabled.readOnly == True
        assert defaultSystemStockageDisabled.stateName == "isActive"
        assert defaultSystemStockageDisabled.oldState == "True"
        assert defaultSystemStockageDisabled.newState == "False"
        assert defaultSystemStockageDisabled.targetFolderPath == ""
        assert defaultSystemStockageDisabled.targetFolderName == ""
        assert defaultSystemStockageDisabled.targetFolderSize == -1
        assert defaultSystemStockageDisabled.targetFolderFileCount == -1
        assert defaultSystemStockageDisabled.targetStockageTotalMemory == -1
        assert defaultSystemStockageDisabled.targetStockageAvailableMemory == -1
        assert defaultSystemStockageDisabled.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageDisabled.targetComponentName == ""
        assert defaultSystemStockageDisabled.targetComponentType == ""
        assert defaultSystemStockageDisabled.targetSystemId == 0
        assert defaultSystemStockageDisabled.targetId == 0
        assert defaultSystemStockageDisabled.targetClassUuid == ""
        assert defaultSystemStockageDisabled.targetClassName == ""
        assert defaultSystemStockageDisabled.targetClassId == 0
        assert defaultSystemStockageDisabled.targetClassCode == 0
        assert defaultSystemStockageDisabled.eventType == "systemStockageStateEvent"
        assert defaultSystemStockageDisabled.event == "system stockage disabled"
        assert defaultSystemStockageDisabled.eventCode == 0
        assert defaultSystemStockageDisabled.eventLevel == 0
        assert defaultSystemStockageDisabled.classType == "SystemStockageDisabled"
        assert defaultSystemStockageDisabled.className == "SystemStockageDisabled"
        assert defaultSystemStockageDisabled.isConform == True

        with self.assertRaises(SystemStockageDisabled):
            raise defaultSystemStockageDisabled
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultSystemStockageDisabled
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultSystemStockageDisabled
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageDisabled
        with self.assertRaises(FolderDisabled):
            raise defaultSystemStockageDisabled
        with self.assertRaises(FolderStateChanged):
            raise defaultSystemStockageDisabled
        with self.assertRaises(FolderStateEvent):
            raise defaultSystemStockageDisabled
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageDisabled
        with self.assertRaises(SystemComponentDisabled):
            raise defaultSystemStockageDisabled
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemStockageDisabled
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemStockageDisabled
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageDisabled
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageDisabled
        with self.assertRaises(Event):
            raise defaultSystemStockageDisabled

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
                SystemStockageDisabled(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageDisabled.to_dict()
        createdSystemStockageDisabled = SystemStockageDisabled.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageDisabled, SystemStockageDisabled)
        assert createdSystemStockageDisabled == self.systemStockageDisabled
        assert createdSystemStockageDisabled.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageDisabled.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageDisabled = SystemStockageDisabled.__init_from_json__(self.systemStockageDisabled.to_json())
        assert isinstance(createdSystemStockageDisabled, SystemStockageDisabled)
        assert createdSystemStockageDisabled == self.systemStockageDisabled

        with self.assertRaises(TypeError):
            SystemStockageDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageDisabled.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageDisabled = SystemStockageDisabled.__init_from_bytes__(self.systemStockageDisabled.to_bytes())
        assert isinstance(createdSystemStockageDisabled, SystemStockageDisabled)
        assert createdSystemStockageDisabled == self.systemStockageDisabled

        with self.assertRaises(TypeError):
            SystemStockageDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageDisabled.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageDisabled, attributeName, newValue)
            assert getattr(self.systemStockageDisabled, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageDisabled, attributeName, badValue)
            assert getattr(self.systemStockageDisabled, attributeName) == newValue

            self.systemStockageDisabled.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageDisabled, attributeName, newValue)
            self.systemStockageDisabled.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageDisabled.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageDisabled, attributeName)
            setattr(self.systemStockageDisabled, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageDisabled, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageDisabled.check_attributes_conformity() == False
            assert self.systemStockageDisabled.isConform == False
            assert str(self.systemStockageDisabled) == NOT_CONFORM_TEXT

            setattr(self.systemStockageDisabled, f"_{attributeName}", value)
            assert getattr(self.systemStockageDisabled, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageDisabled.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageDisabled.set_target_from_instance(source) == True
        assert self.systemStockageDisabled.targetId == 55
        assert self.systemStockageDisabled.targetClassUuid == source.uuid
        assert self.systemStockageDisabled.targetClassName == source.className
        assert self.systemStockageDisabled.targetClassId == 12
        assert self.systemStockageDisabled.targetClassCode == 0x120
        assert self.systemStockageDisabled.targetComponentName == source.componentName
        assert self.systemStockageDisabled.targetComponentType == source.componentType
        assert self.systemStockageDisabled.targetSystemId == source.systemId
        assert self.systemStockageDisabled.targetFolderPath == source.folderPath
        assert self.systemStockageDisabled.targetFolderName == source.folderName
        assert self.systemStockageDisabled.targetFolderSize == source.folderSize
        assert self.systemStockageDisabled.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDisabled.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDisabled.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDisabled.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDisabled.set_target_from_instance(badSource) == False
        assert self.systemStockageDisabled.targetId == 55

        source._componentName = 123
        assert self.systemStockageDisabled.set_target_from_instance(source) == False

        self.systemStockageDisabled.lock()
        assert self.systemStockageDisabled.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageDisabled.set_target_from_component(source) == True
        assert self.systemStockageDisabled.targetId == 55
        assert self.systemStockageDisabled.targetClassUuid == source.uuid
        assert self.systemStockageDisabled.targetClassName == source.className
        assert self.systemStockageDisabled.targetClassId == 12
        assert self.systemStockageDisabled.targetClassCode == 0x120
        assert self.systemStockageDisabled.targetComponentName == source.componentName
        assert self.systemStockageDisabled.targetComponentType == source.componentType
        assert self.systemStockageDisabled.targetSystemId == source.systemId
        assert self.systemStockageDisabled.targetFolderPath == source.folderPath
        assert self.systemStockageDisabled.targetFolderName == source.folderName
        assert self.systemStockageDisabled.targetFolderSize == source.folderSize
        assert self.systemStockageDisabled.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDisabled.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDisabled.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDisabled.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDisabled.set_target_from_component(badSource) == False
        assert self.systemStockageDisabled.targetId == 55

        source._componentName = 123
        assert self.systemStockageDisabled.set_target_from_component(source) == False

        self.systemStockageDisabled.lock()
        assert self.systemStockageDisabled.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageDisabled.set_target_from_folder(source) == True
        assert self.systemStockageDisabled.targetId == 55
        assert self.systemStockageDisabled.targetClassUuid == source.uuid
        assert self.systemStockageDisabled.targetClassName == source.className
        assert self.systemStockageDisabled.targetClassId == 12
        assert self.systemStockageDisabled.targetClassCode == 0x120
        assert self.systemStockageDisabled.targetComponentName == source.componentName
        assert self.systemStockageDisabled.targetComponentType == source.componentType
        assert self.systemStockageDisabled.targetSystemId == source.systemId
        assert self.systemStockageDisabled.targetFolderPath == source.folderPath
        assert self.systemStockageDisabled.targetFolderName == source.folderName
        assert self.systemStockageDisabled.targetFolderSize == source.folderSize
        assert self.systemStockageDisabled.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDisabled.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDisabled.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDisabled.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDisabled.set_target_from_folder(badSource) == False
        assert self.systemStockageDisabled.targetId == 55

        source._componentName = 123
        assert self.systemStockageDisabled.set_target_from_folder(source) == False

        self.systemStockageDisabled.lock()
        assert self.systemStockageDisabled.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageDisabled.update({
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
        assert self.systemStockageDisabled.stateName == "isActive"
        assert self.systemStockageDisabled.oldState == "old"
        assert self.systemStockageDisabled.newState == "new"
        assert self.systemStockageDisabled.targetFolderPath == "data/new"
        assert self.systemStockageDisabled.targetFolderName == "new"
        assert self.systemStockageDisabled.targetFolderSize == 200
        assert self.systemStockageDisabled.targetFolderFileCount == 13
        assert self.systemStockageDisabled.targetStockageTotalMemory == 2000
        assert self.systemStockageDisabled.targetStockageAvailableMemory == 100
        assert self.systemStockageDisabled.targetStockageUsagePercentage == 95.5
        assert self.systemStockageDisabled.targetComponentName == "new component"
        assert self.systemStockageDisabled.targetComponentType == "soundCard"
        assert self.systemStockageDisabled.targetSystemId == 8
        assert self.systemStockageDisabled.targetId == 43
        assert self.systemStockageDisabled.targetClassUuid == "new-target-uuid"
        assert self.systemStockageDisabled.targetClassName == "NewTarget"
        assert self.systemStockageDisabled.targetClassId == 11
        assert self.systemStockageDisabled.targetClassCode == 257
        assert self.systemStockageDisabled.description == "updated"

        assert self.systemStockageDisabled.update({"unknownKey": 1}) == False
        assert self.systemStockageDisabled.update("not_a_dict") == False
        assert self.systemStockageDisabled.update({"readOnly": True}) == True
        assert self.systemStockageDisabled.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageDisabled.to_dict()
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
        assert data["checksum"] == self.systemStockageDisabled.checksum
        assert "checksum" not in self.systemStockageDisabled.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageDisabled(readOnly=False)
        assert target.from_dict(self.systemStockageDisabled.to_dict()) == True
        assert target == self.systemStockageDisabled

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageDisabled.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageDisabled.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageDisabled)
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
        assert self.systemStockageDisabled.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageDisabled.uuid == "restored-uuid"
        assert self.systemStockageDisabled.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageDisabled.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageDisabled.checksum
        assert self.systemStockageDisabled.restore_identity({}) == False
        assert self.systemStockageDisabled.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageDisabled.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageDisabled.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageDisabled.clone()
            assert clone.uuid != self.systemStockageDisabled.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageDisabled.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageDisabled = self.build_systemStockageDisabled(readOnly=True)
        assert lockedSystemStockageDisabled.unlock() == True
        assert lockedSystemStockageDisabled.instanceVersion == 2
        assert lockedSystemStockageDisabled.unlock() == False
        assert lockedSystemStockageDisabled.instanceVersion == 2
