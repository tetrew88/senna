"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageActivated import *

class Test_systemStockageActivated_u(unittest.TestCase):
    """
        testing class of the SystemStockageActivated

            attribute:
                systemStockageActivated: class to test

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

    def build_systemStockageActivated(self, readOnly: bool = False):
        return SystemStockageActivated(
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
            eventType="systemStockageActivated",
            event="system stockage activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageActivated",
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
            self.systemStockageActivated = self.build_systemStockageActivated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageActivated, SystemStockageActivated)
        assert isinstance(self.systemStockageActivated, SystemStockageStateChanged)
        assert isinstance(self.systemStockageActivated, SystemStockageStateEvent)
        assert isinstance(self.systemStockageActivated, SystemStockageEvent)
        assert isinstance(self.systemStockageActivated, FolderActivated)
        assert isinstance(self.systemStockageActivated, FolderStateChanged)
        assert isinstance(self.systemStockageActivated, FolderStateEvent)
        assert isinstance(self.systemStockageActivated, FolderEvent)
        assert isinstance(self.systemStockageActivated, SystemComponentActivated)
        assert isinstance(self.systemStockageActivated, SystemComponentStateChanged)
        assert isinstance(self.systemStockageActivated, SystemComponentStateEvent)
        assert isinstance(self.systemStockageActivated, SystemComponentEvent)
        assert isinstance(self.systemStockageActivated, ClassStateEvent)
        assert isinstance(self.systemStockageActivated, ClassEvent)
        assert isinstance(self.systemStockageActivated, Event)
        assert isinstance(self.systemStockageActivated, MainClass)
        assert isinstance(self.systemStockageActivated, Exception)

        assert self.systemStockageActivated.id == 1
        assert self.systemStockageActivated.stateName == "readOnly"
        assert self.systemStockageActivated.oldState == "False"
        assert self.systemStockageActivated.newState == "True"
        assert self.systemStockageActivated.targetFolderPath == "data/disk"
        assert self.systemStockageActivated.targetFolderName == "disk"
        assert self.systemStockageActivated.targetFolderSize == 100
        assert self.systemStockageActivated.targetFolderFileCount == 12
        assert self.systemStockageActivated.targetStockageTotalMemory == 1000
        assert self.systemStockageActivated.targetStockageAvailableMemory == 750
        assert self.systemStockageActivated.targetStockageUsagePercentage == 25.0
        assert self.systemStockageActivated.targetComponentName == "test component"
        assert self.systemStockageActivated.targetComponentType == "graphicCard"
        assert self.systemStockageActivated.targetSystemId == 7
        assert self.systemStockageActivated.targetId == 42
        assert self.systemStockageActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageActivated.targetClassName == "TestTarget"
        assert self.systemStockageActivated.targetClassId == 10
        assert self.systemStockageActivated.targetClassCode == 256
        assert self.systemStockageActivated.eventType == "systemStockageActivated"
        assert self.systemStockageActivated.event == "system stockage activated"
        assert self.systemStockageActivated.classType == "SystemStockageActivated"
        assert self.systemStockageActivated.className == "SystemStockageActivated"
        assert self.systemStockageActivated.isConform == True

    def test_creation(self):
        defaultSystemStockageActivated = SystemStockageActivated()
        assert defaultSystemStockageActivated.id == 0
        assert defaultSystemStockageActivated.readOnly == True
        assert defaultSystemStockageActivated.stateName == "isActive"
        assert defaultSystemStockageActivated.oldState == "False"
        assert defaultSystemStockageActivated.newState == "True"
        assert defaultSystemStockageActivated.targetFolderPath == ""
        assert defaultSystemStockageActivated.targetFolderName == ""
        assert defaultSystemStockageActivated.targetFolderSize == -1
        assert defaultSystemStockageActivated.targetFolderFileCount == -1
        assert defaultSystemStockageActivated.targetStockageTotalMemory == -1
        assert defaultSystemStockageActivated.targetStockageAvailableMemory == -1
        assert defaultSystemStockageActivated.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageActivated.targetComponentName == ""
        assert defaultSystemStockageActivated.targetComponentType == ""
        assert defaultSystemStockageActivated.targetSystemId == 0
        assert defaultSystemStockageActivated.targetId == 0
        assert defaultSystemStockageActivated.targetClassUuid == ""
        assert defaultSystemStockageActivated.targetClassName == ""
        assert defaultSystemStockageActivated.targetClassId == 0
        assert defaultSystemStockageActivated.targetClassCode == 0
        assert defaultSystemStockageActivated.eventType == "systemStockageStateEvent"
        assert defaultSystemStockageActivated.event == "system stockage activated"
        assert defaultSystemStockageActivated.eventCode == 0
        assert defaultSystemStockageActivated.eventLevel == 0
        assert defaultSystemStockageActivated.classType == "SystemStockageActivated"
        assert defaultSystemStockageActivated.className == "SystemStockageActivated"
        assert defaultSystemStockageActivated.isConform == True

        with self.assertRaises(SystemStockageActivated):
            raise defaultSystemStockageActivated
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultSystemStockageActivated
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultSystemStockageActivated
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageActivated
        with self.assertRaises(FolderActivated):
            raise defaultSystemStockageActivated
        with self.assertRaises(FolderStateChanged):
            raise defaultSystemStockageActivated
        with self.assertRaises(FolderStateEvent):
            raise defaultSystemStockageActivated
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageActivated
        with self.assertRaises(SystemComponentActivated):
            raise defaultSystemStockageActivated
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemStockageActivated
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemStockageActivated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageActivated
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageActivated
        with self.assertRaises(Event):
            raise defaultSystemStockageActivated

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
                SystemStockageActivated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageActivated.to_dict()
        createdSystemStockageActivated = SystemStockageActivated.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageActivated, SystemStockageActivated)
        assert createdSystemStockageActivated == self.systemStockageActivated
        assert createdSystemStockageActivated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageActivated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageActivated = SystemStockageActivated.__init_from_json__(self.systemStockageActivated.to_json())
        assert isinstance(createdSystemStockageActivated, SystemStockageActivated)
        assert createdSystemStockageActivated == self.systemStockageActivated

        with self.assertRaises(TypeError):
            SystemStockageActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageActivated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageActivated = SystemStockageActivated.__init_from_bytes__(self.systemStockageActivated.to_bytes())
        assert isinstance(createdSystemStockageActivated, SystemStockageActivated)
        assert createdSystemStockageActivated == self.systemStockageActivated

        with self.assertRaises(TypeError):
            SystemStockageActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageActivated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageActivated, attributeName, newValue)
            assert getattr(self.systemStockageActivated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageActivated, attributeName, badValue)
            assert getattr(self.systemStockageActivated, attributeName) == newValue

            self.systemStockageActivated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageActivated, attributeName, newValue)
            self.systemStockageActivated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageActivated.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageActivated, attributeName)
            setattr(self.systemStockageActivated, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageActivated, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageActivated.check_attributes_conformity() == False
            assert self.systemStockageActivated.isConform == False
            assert str(self.systemStockageActivated) == NOT_CONFORM_TEXT

            setattr(self.systemStockageActivated, f"_{attributeName}", value)
            assert getattr(self.systemStockageActivated, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageActivated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageActivated.set_target_from_instance(source) == True
        assert self.systemStockageActivated.targetId == 55
        assert self.systemStockageActivated.targetClassUuid == source.uuid
        assert self.systemStockageActivated.targetClassName == source.className
        assert self.systemStockageActivated.targetClassId == 12
        assert self.systemStockageActivated.targetClassCode == 0x120
        assert self.systemStockageActivated.targetComponentName == source.componentName
        assert self.systemStockageActivated.targetComponentType == source.componentType
        assert self.systemStockageActivated.targetSystemId == source.systemId
        assert self.systemStockageActivated.targetFolderPath == source.folderPath
        assert self.systemStockageActivated.targetFolderName == source.folderName
        assert self.systemStockageActivated.targetFolderSize == source.folderSize
        assert self.systemStockageActivated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageActivated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageActivated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageActivated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageActivated.set_target_from_instance(badSource) == False
        assert self.systemStockageActivated.targetId == 55

        source._componentName = 123
        assert self.systemStockageActivated.set_target_from_instance(source) == False

        self.systemStockageActivated.lock()
        assert self.systemStockageActivated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageActivated.set_target_from_component(source) == True
        assert self.systemStockageActivated.targetId == 55
        assert self.systemStockageActivated.targetClassUuid == source.uuid
        assert self.systemStockageActivated.targetClassName == source.className
        assert self.systemStockageActivated.targetClassId == 12
        assert self.systemStockageActivated.targetClassCode == 0x120
        assert self.systemStockageActivated.targetComponentName == source.componentName
        assert self.systemStockageActivated.targetComponentType == source.componentType
        assert self.systemStockageActivated.targetSystemId == source.systemId
        assert self.systemStockageActivated.targetFolderPath == source.folderPath
        assert self.systemStockageActivated.targetFolderName == source.folderName
        assert self.systemStockageActivated.targetFolderSize == source.folderSize
        assert self.systemStockageActivated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageActivated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageActivated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageActivated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageActivated.set_target_from_component(badSource) == False
        assert self.systemStockageActivated.targetId == 55

        source._componentName = 123
        assert self.systemStockageActivated.set_target_from_component(source) == False

        self.systemStockageActivated.lock()
        assert self.systemStockageActivated.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageActivated.set_target_from_folder(source) == True
        assert self.systemStockageActivated.targetId == 55
        assert self.systemStockageActivated.targetClassUuid == source.uuid
        assert self.systemStockageActivated.targetClassName == source.className
        assert self.systemStockageActivated.targetClassId == 12
        assert self.systemStockageActivated.targetClassCode == 0x120
        assert self.systemStockageActivated.targetComponentName == source.componentName
        assert self.systemStockageActivated.targetComponentType == source.componentType
        assert self.systemStockageActivated.targetSystemId == source.systemId
        assert self.systemStockageActivated.targetFolderPath == source.folderPath
        assert self.systemStockageActivated.targetFolderName == source.folderName
        assert self.systemStockageActivated.targetFolderSize == source.folderSize
        assert self.systemStockageActivated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageActivated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageActivated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageActivated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageActivated.set_target_from_folder(badSource) == False
        assert self.systemStockageActivated.targetId == 55

        source._componentName = 123
        assert self.systemStockageActivated.set_target_from_folder(source) == False

        self.systemStockageActivated.lock()
        assert self.systemStockageActivated.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageActivated.update({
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
        assert self.systemStockageActivated.stateName == "isActive"
        assert self.systemStockageActivated.oldState == "old"
        assert self.systemStockageActivated.newState == "new"
        assert self.systemStockageActivated.targetFolderPath == "data/new"
        assert self.systemStockageActivated.targetFolderName == "new"
        assert self.systemStockageActivated.targetFolderSize == 200
        assert self.systemStockageActivated.targetFolderFileCount == 13
        assert self.systemStockageActivated.targetStockageTotalMemory == 2000
        assert self.systemStockageActivated.targetStockageAvailableMemory == 100
        assert self.systemStockageActivated.targetStockageUsagePercentage == 95.5
        assert self.systemStockageActivated.targetComponentName == "new component"
        assert self.systemStockageActivated.targetComponentType == "soundCard"
        assert self.systemStockageActivated.targetSystemId == 8
        assert self.systemStockageActivated.targetId == 43
        assert self.systemStockageActivated.targetClassUuid == "new-target-uuid"
        assert self.systemStockageActivated.targetClassName == "NewTarget"
        assert self.systemStockageActivated.targetClassId == 11
        assert self.systemStockageActivated.targetClassCode == 257
        assert self.systemStockageActivated.description == "updated"

        assert self.systemStockageActivated.update({"unknownKey": 1}) == False
        assert self.systemStockageActivated.update("not_a_dict") == False
        assert self.systemStockageActivated.update({"readOnly": True}) == True
        assert self.systemStockageActivated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageActivated.to_dict()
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
        assert data["checksum"] == self.systemStockageActivated.checksum
        assert "checksum" not in self.systemStockageActivated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageActivated(readOnly=False)
        assert target.from_dict(self.systemStockageActivated.to_dict()) == True
        assert target == self.systemStockageActivated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageActivated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageActivated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageActivated)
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
        assert self.systemStockageActivated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageActivated.uuid == "restored-uuid"
        assert self.systemStockageActivated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageActivated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageActivated.checksum
        assert self.systemStockageActivated.restore_identity({}) == False
        assert self.systemStockageActivated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageActivated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageActivated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageActivated.clone()
            assert clone.uuid != self.systemStockageActivated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageActivated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageActivated = self.build_systemStockageActivated(readOnly=True)
        assert lockedSystemStockageActivated.unlock() == True
        assert lockedSystemStockageActivated.instanceVersion == 2
        assert lockedSystemStockageActivated.unlock() == False
        assert lockedSystemStockageActivated.instanceVersion == 2
