"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageCloned import *

class Test_systemStockageCloned_u(unittest.TestCase):
    """
        testing class of the SystemStockageCloned

            attribute:
                systemStockageCloned: class to test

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
                set_clone_from_instance
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemStockageCloned(self, readOnly: bool = False):
        return SystemStockageCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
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
            eventType="systemStockageCloned",
            event="system stockage cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageCloned",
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
            self.systemStockageCloned = self.build_systemStockageCloned()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageCloned, SystemStockageCloned)
        assert isinstance(self.systemStockageCloned, SystemStockageLifeCycleEvent)
        assert isinstance(self.systemStockageCloned, SystemStockageEvent)
        assert isinstance(self.systemStockageCloned, FolderCloned)
        assert isinstance(self.systemStockageCloned, FolderLifeCycleEvent)
        assert isinstance(self.systemStockageCloned, FolderEvent)
        assert isinstance(self.systemStockageCloned, SystemComponentCloned)
        assert isinstance(self.systemStockageCloned, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemStockageCloned, SystemComponentEvent)
        assert isinstance(self.systemStockageCloned, ClassLifeCycleEvent)
        assert isinstance(self.systemStockageCloned, ClassEvent)
        assert isinstance(self.systemStockageCloned, Event)
        assert isinstance(self.systemStockageCloned, MainClass)
        assert isinstance(self.systemStockageCloned, Exception)

        assert self.systemStockageCloned.id == 1
        assert self.systemStockageCloned.cloneId == 60
        assert self.systemStockageCloned.cloneUuid == "test-clone-uuid"
        assert self.systemStockageCloned.targetFolderPath == "data/disk"
        assert self.systemStockageCloned.targetFolderName == "disk"
        assert self.systemStockageCloned.targetFolderSize == 100
        assert self.systemStockageCloned.targetFolderFileCount == 12
        assert self.systemStockageCloned.targetStockageTotalMemory == 1000
        assert self.systemStockageCloned.targetStockageAvailableMemory == 750
        assert self.systemStockageCloned.targetStockageUsagePercentage == 25.0
        assert self.systemStockageCloned.targetComponentName == "test component"
        assert self.systemStockageCloned.targetComponentType == "graphicCard"
        assert self.systemStockageCloned.targetSystemId == 7
        assert self.systemStockageCloned.targetId == 42
        assert self.systemStockageCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageCloned.targetClassName == "TestTarget"
        assert self.systemStockageCloned.targetClassId == 10
        assert self.systemStockageCloned.targetClassCode == 256
        assert self.systemStockageCloned.eventType == "systemStockageCloned"
        assert self.systemStockageCloned.event == "system stockage cloned"
        assert self.systemStockageCloned.classType == "SystemStockageCloned"
        assert self.systemStockageCloned.className == "SystemStockageCloned"
        assert self.systemStockageCloned.isConform == True

    def test_creation(self):
        defaultSystemStockageCloned = SystemStockageCloned()
        assert defaultSystemStockageCloned.id == 0
        assert defaultSystemStockageCloned.readOnly == True
        assert defaultSystemStockageCloned.cloneId == 0
        assert defaultSystemStockageCloned.cloneUuid == ""
        assert defaultSystemStockageCloned.targetFolderPath == ""
        assert defaultSystemStockageCloned.targetFolderName == ""
        assert defaultSystemStockageCloned.targetFolderSize == -1
        assert defaultSystemStockageCloned.targetFolderFileCount == -1
        assert defaultSystemStockageCloned.targetStockageTotalMemory == -1
        assert defaultSystemStockageCloned.targetStockageAvailableMemory == -1
        assert defaultSystemStockageCloned.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageCloned.targetComponentName == ""
        assert defaultSystemStockageCloned.targetComponentType == ""
        assert defaultSystemStockageCloned.targetSystemId == 0
        assert defaultSystemStockageCloned.targetId == 0
        assert defaultSystemStockageCloned.targetClassUuid == ""
        assert defaultSystemStockageCloned.targetClassName == ""
        assert defaultSystemStockageCloned.targetClassId == 0
        assert defaultSystemStockageCloned.targetClassCode == 0
        assert defaultSystemStockageCloned.eventType == "systemStockageLifeCycleEvent"
        assert defaultSystemStockageCloned.event == "system stockage cloned"
        assert defaultSystemStockageCloned.eventCode == 0
        assert defaultSystemStockageCloned.eventLevel == 0
        assert defaultSystemStockageCloned.classType == "SystemStockageCloned"
        assert defaultSystemStockageCloned.className == "SystemStockageCloned"
        assert defaultSystemStockageCloned.isConform == True

        with self.assertRaises(SystemStockageCloned):
            raise defaultSystemStockageCloned
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultSystemStockageCloned
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageCloned
        with self.assertRaises(FolderCloned):
            raise defaultSystemStockageCloned
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultSystemStockageCloned
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageCloned
        with self.assertRaises(SystemComponentCloned):
            raise defaultSystemStockageCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemStockageCloned
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemStockageCloned
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageCloned
        with self.assertRaises(Event):
            raise defaultSystemStockageCloned

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
                SystemStockageCloned(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageCloned.to_dict()
        createdSystemStockageCloned = SystemStockageCloned.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageCloned, SystemStockageCloned)
        assert createdSystemStockageCloned == self.systemStockageCloned
        assert createdSystemStockageCloned.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageCloned.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageCloned = SystemStockageCloned.__init_from_json__(self.systemStockageCloned.to_json())
        assert isinstance(createdSystemStockageCloned, SystemStockageCloned)
        assert createdSystemStockageCloned == self.systemStockageCloned

        with self.assertRaises(TypeError):
            SystemStockageCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageCloned.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageCloned = SystemStockageCloned.__init_from_bytes__(self.systemStockageCloned.to_bytes())
        assert isinstance(createdSystemStockageCloned, SystemStockageCloned)
        assert createdSystemStockageCloned == self.systemStockageCloned

        with self.assertRaises(TypeError):
            SystemStockageCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageCloned.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("cloneId", 61, "bad_int"),
            ("cloneUuid", "new-clone-uuid", 123),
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
            setattr(self.systemStockageCloned, attributeName, newValue)
            assert getattr(self.systemStockageCloned, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageCloned, attributeName, badValue)
            assert getattr(self.systemStockageCloned, attributeName) == newValue

            self.systemStockageCloned.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageCloned, attributeName, newValue)
            self.systemStockageCloned.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageCloned.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
            value = getattr(self.systemStockageCloned, attributeName)
            setattr(self.systemStockageCloned, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageCloned, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageCloned.check_attributes_conformity() == False
            assert self.systemStockageCloned.isConform == False
            assert str(self.systemStockageCloned) == NOT_CONFORM_TEXT

            setattr(self.systemStockageCloned, f"_{attributeName}", value)
            assert getattr(self.systemStockageCloned, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageCloned.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageCloned.set_target_from_instance(source) == True
        assert self.systemStockageCloned.targetId == 55
        assert self.systemStockageCloned.targetClassUuid == source.uuid
        assert self.systemStockageCloned.targetClassName == source.className
        assert self.systemStockageCloned.targetClassId == 12
        assert self.systemStockageCloned.targetClassCode == 0x120
        assert self.systemStockageCloned.targetComponentName == source.componentName
        assert self.systemStockageCloned.targetComponentType == source.componentType
        assert self.systemStockageCloned.targetSystemId == source.systemId
        assert self.systemStockageCloned.targetFolderPath == source.folderPath
        assert self.systemStockageCloned.targetFolderName == source.folderName
        assert self.systemStockageCloned.targetFolderSize == source.folderSize
        assert self.systemStockageCloned.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageCloned.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageCloned.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageCloned.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageCloned.set_target_from_instance(badSource) == False
        assert self.systemStockageCloned.targetId == 55

        source._componentName = 123
        assert self.systemStockageCloned.set_target_from_instance(source) == False

        self.systemStockageCloned.lock()
        assert self.systemStockageCloned.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageCloned.set_target_from_component(source) == True
        assert self.systemStockageCloned.targetId == 55
        assert self.systemStockageCloned.targetClassUuid == source.uuid
        assert self.systemStockageCloned.targetClassName == source.className
        assert self.systemStockageCloned.targetClassId == 12
        assert self.systemStockageCloned.targetClassCode == 0x120
        assert self.systemStockageCloned.targetComponentName == source.componentName
        assert self.systemStockageCloned.targetComponentType == source.componentType
        assert self.systemStockageCloned.targetSystemId == source.systemId
        assert self.systemStockageCloned.targetFolderPath == source.folderPath
        assert self.systemStockageCloned.targetFolderName == source.folderName
        assert self.systemStockageCloned.targetFolderSize == source.folderSize
        assert self.systemStockageCloned.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageCloned.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageCloned.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageCloned.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageCloned.set_target_from_component(badSource) == False
        assert self.systemStockageCloned.targetId == 55

        source._componentName = 123
        assert self.systemStockageCloned.set_target_from_component(source) == False

        self.systemStockageCloned.lock()
        assert self.systemStockageCloned.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageCloned.set_target_from_folder(source) == True
        assert self.systemStockageCloned.targetId == 55
        assert self.systemStockageCloned.targetClassUuid == source.uuid
        assert self.systemStockageCloned.targetClassName == source.className
        assert self.systemStockageCloned.targetClassId == 12
        assert self.systemStockageCloned.targetClassCode == 0x120
        assert self.systemStockageCloned.targetComponentName == source.componentName
        assert self.systemStockageCloned.targetComponentType == source.componentType
        assert self.systemStockageCloned.targetSystemId == source.systemId
        assert self.systemStockageCloned.targetFolderPath == source.folderPath
        assert self.systemStockageCloned.targetFolderName == source.folderName
        assert self.systemStockageCloned.targetFolderSize == source.folderSize
        assert self.systemStockageCloned.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageCloned.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageCloned.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageCloned.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageCloned.set_target_from_folder(badSource) == False
        assert self.systemStockageCloned.targetId == 55

        source._componentName = 123
        assert self.systemStockageCloned.set_target_from_folder(source) == False

        self.systemStockageCloned.lock()
        assert self.systemStockageCloned.set_target_from_folder(self.build_source()) == False

    def test_set_clone_from_instance(self):
        source = self.build_source()
        assert self.systemStockageCloned.set_clone_from_instance(source) == True
        assert self.systemStockageCloned.cloneId == 55
        assert self.systemStockageCloned.cloneUuid == source.uuid
        assert self.systemStockageCloned.set_clone_from_instance(Folder()) == False

        source._componentName = 123
        assert self.systemStockageCloned.set_clone_from_instance(source) == False

        self.systemStockageCloned.lock()
        assert self.systemStockageCloned.set_clone_from_instance(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageCloned.update({
            "cloneId": 61,
            "cloneUuid": "new-clone-uuid",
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
        assert self.systemStockageCloned.cloneId == 61
        assert self.systemStockageCloned.cloneUuid == "new-clone-uuid"
        assert self.systemStockageCloned.targetFolderPath == "data/new"
        assert self.systemStockageCloned.targetFolderName == "new"
        assert self.systemStockageCloned.targetFolderSize == 200
        assert self.systemStockageCloned.targetFolderFileCount == 13
        assert self.systemStockageCloned.targetStockageTotalMemory == 2000
        assert self.systemStockageCloned.targetStockageAvailableMemory == 100
        assert self.systemStockageCloned.targetStockageUsagePercentage == 95.5
        assert self.systemStockageCloned.targetComponentName == "new component"
        assert self.systemStockageCloned.targetComponentType == "soundCard"
        assert self.systemStockageCloned.targetSystemId == 8
        assert self.systemStockageCloned.targetId == 43
        assert self.systemStockageCloned.targetClassUuid == "new-target-uuid"
        assert self.systemStockageCloned.targetClassName == "NewTarget"
        assert self.systemStockageCloned.targetClassId == 11
        assert self.systemStockageCloned.targetClassCode == 257
        assert self.systemStockageCloned.description == "updated"

        assert self.systemStockageCloned.update({"unknownKey": 1}) == False
        assert self.systemStockageCloned.update("not_a_dict") == False
        assert self.systemStockageCloned.update({"readOnly": True}) == True
        assert self.systemStockageCloned.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageCloned.to_dict()
        assert data["cloneId"] == 60
        assert data["cloneUuid"] == "test-clone-uuid"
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
        assert data["checksum"] == self.systemStockageCloned.checksum
        assert "checksum" not in self.systemStockageCloned.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageCloned(readOnly=False)
        assert target.from_dict(self.systemStockageCloned.to_dict()) == True
        assert target == self.systemStockageCloned

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageCloned.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageCloned.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageCloned)
        assert "cloneId: 60" in text
        assert "cloneUuid: test-clone-uuid" in text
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
        assert self.systemStockageCloned.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageCloned.uuid == "restored-uuid"
        assert self.systemStockageCloned.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageCloned.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageCloned.checksum
        assert self.systemStockageCloned.restore_identity({}) == False
        assert self.systemStockageCloned.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageCloned.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageCloned.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageCloned.clone()
            assert clone.uuid != self.systemStockageCloned.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageCloned.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageCloned = self.build_systemStockageCloned(readOnly=True)
        assert lockedSystemStockageCloned.unlock() == True
        assert lockedSystemStockageCloned.instanceVersion == 2
        assert lockedSystemStockageCloned.unlock() == False
        assert lockedSystemStockageCloned.instanceVersion == 2
