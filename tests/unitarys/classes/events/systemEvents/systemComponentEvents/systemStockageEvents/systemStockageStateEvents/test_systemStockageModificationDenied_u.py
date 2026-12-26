"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageModificationDenied import *

class Test_systemStockageModificationDenied_u(unittest.TestCase):
    """
        testing class of the SystemStockageModificationDenied

            attribute:
                systemStockageModificationDenied: class to test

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

    def build_systemStockageModificationDenied(self, readOnly: bool = False):
        return SystemStockageModificationDenied(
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
            eventType="systemStockageModificationDenied",
            event="system stockage modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageModificationDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageModificationDenied",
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
            self.systemStockageModificationDenied = self.build_systemStockageModificationDenied()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageModificationDenied, SystemStockageModificationDenied)
        assert isinstance(self.systemStockageModificationDenied, SystemStockageStateEvent)
        assert isinstance(self.systemStockageModificationDenied, SystemStockageEvent)
        assert isinstance(self.systemStockageModificationDenied, FolderModificationDenied)
        assert isinstance(self.systemStockageModificationDenied, FolderStateEvent)
        assert isinstance(self.systemStockageModificationDenied, FolderEvent)
        assert isinstance(self.systemStockageModificationDenied, SystemComponentModificationDenied)
        assert isinstance(self.systemStockageModificationDenied, SystemComponentStateEvent)
        assert isinstance(self.systemStockageModificationDenied, SystemComponentEvent)
        assert isinstance(self.systemStockageModificationDenied, ClassStateEvent)
        assert isinstance(self.systemStockageModificationDenied, ClassEvent)
        assert isinstance(self.systemStockageModificationDenied, Event)
        assert isinstance(self.systemStockageModificationDenied, MainClass)
        assert isinstance(self.systemStockageModificationDenied, Exception)

        assert self.systemStockageModificationDenied.id == 1
        assert self.systemStockageModificationDenied.stateName == "readOnly"
        assert self.systemStockageModificationDenied.oldState == "False"
        assert self.systemStockageModificationDenied.newState == "True"
        assert self.systemStockageModificationDenied.targetFolderPath == "data/disk"
        assert self.systemStockageModificationDenied.targetFolderName == "disk"
        assert self.systemStockageModificationDenied.targetFolderSize == 100
        assert self.systemStockageModificationDenied.targetFolderFileCount == 12
        assert self.systemStockageModificationDenied.targetStockageTotalMemory == 1000
        assert self.systemStockageModificationDenied.targetStockageAvailableMemory == 750
        assert self.systemStockageModificationDenied.targetStockageUsagePercentage == 25.0
        assert self.systemStockageModificationDenied.targetComponentName == "test component"
        assert self.systemStockageModificationDenied.targetComponentType == "graphicCard"
        assert self.systemStockageModificationDenied.targetSystemId == 7
        assert self.systemStockageModificationDenied.targetId == 42
        assert self.systemStockageModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageModificationDenied.targetClassName == "TestTarget"
        assert self.systemStockageModificationDenied.targetClassId == 10
        assert self.systemStockageModificationDenied.targetClassCode == 256
        assert self.systemStockageModificationDenied.eventType == "systemStockageModificationDenied"
        assert self.systemStockageModificationDenied.event == "system stockage modification denied"
        assert self.systemStockageModificationDenied.classType == "SystemStockageModificationDenied"
        assert self.systemStockageModificationDenied.className == "SystemStockageModificationDenied"
        assert self.systemStockageModificationDenied.isConform == True

    def test_creation(self):
        defaultSystemStockageModificationDenied = SystemStockageModificationDenied()
        assert defaultSystemStockageModificationDenied.id == 0
        assert defaultSystemStockageModificationDenied.readOnly == True
        assert defaultSystemStockageModificationDenied.stateName == "readOnly"
        assert defaultSystemStockageModificationDenied.oldState == "True"
        assert defaultSystemStockageModificationDenied.newState == "True"
        assert defaultSystemStockageModificationDenied.targetFolderPath == ""
        assert defaultSystemStockageModificationDenied.targetFolderName == ""
        assert defaultSystemStockageModificationDenied.targetFolderSize == -1
        assert defaultSystemStockageModificationDenied.targetFolderFileCount == -1
        assert defaultSystemStockageModificationDenied.targetStockageTotalMemory == -1
        assert defaultSystemStockageModificationDenied.targetStockageAvailableMemory == -1
        assert defaultSystemStockageModificationDenied.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageModificationDenied.targetComponentName == ""
        assert defaultSystemStockageModificationDenied.targetComponentType == ""
        assert defaultSystemStockageModificationDenied.targetSystemId == 0
        assert defaultSystemStockageModificationDenied.targetId == 0
        assert defaultSystemStockageModificationDenied.targetClassUuid == ""
        assert defaultSystemStockageModificationDenied.targetClassName == ""
        assert defaultSystemStockageModificationDenied.targetClassId == 0
        assert defaultSystemStockageModificationDenied.targetClassCode == 0
        assert defaultSystemStockageModificationDenied.eventType == "systemStockageStateEvent"
        assert defaultSystemStockageModificationDenied.event == "system stockage modification denied"
        assert defaultSystemStockageModificationDenied.eventCode == 0
        assert defaultSystemStockageModificationDenied.eventLevel == 2
        assert defaultSystemStockageModificationDenied.classType == "SystemStockageModificationDenied"
        assert defaultSystemStockageModificationDenied.className == "SystemStockageModificationDenied"
        assert defaultSystemStockageModificationDenied.isConform == True

        with self.assertRaises(SystemStockageModificationDenied):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(FolderModificationDenied):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(FolderStateEvent):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(SystemComponentModificationDenied):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageModificationDenied
        with self.assertRaises(Event):
            raise defaultSystemStockageModificationDenied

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
                SystemStockageModificationDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageModificationDenied.to_dict()
        createdSystemStockageModificationDenied = SystemStockageModificationDenied.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageModificationDenied, SystemStockageModificationDenied)
        assert createdSystemStockageModificationDenied == self.systemStockageModificationDenied
        assert createdSystemStockageModificationDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageModificationDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageModificationDenied = SystemStockageModificationDenied.__init_from_json__(self.systemStockageModificationDenied.to_json())
        assert isinstance(createdSystemStockageModificationDenied, SystemStockageModificationDenied)
        assert createdSystemStockageModificationDenied == self.systemStockageModificationDenied

        with self.assertRaises(TypeError):
            SystemStockageModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageModificationDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageModificationDenied = SystemStockageModificationDenied.__init_from_bytes__(self.systemStockageModificationDenied.to_bytes())
        assert isinstance(createdSystemStockageModificationDenied, SystemStockageModificationDenied)
        assert createdSystemStockageModificationDenied == self.systemStockageModificationDenied

        with self.assertRaises(TypeError):
            SystemStockageModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageModificationDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageModificationDenied, attributeName, newValue)
            assert getattr(self.systemStockageModificationDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageModificationDenied, attributeName, badValue)
            assert getattr(self.systemStockageModificationDenied, attributeName) == newValue

            self.systemStockageModificationDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageModificationDenied, attributeName, newValue)
            self.systemStockageModificationDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageModificationDenied.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageModificationDenied, attributeName)
            setattr(self.systemStockageModificationDenied, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageModificationDenied, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageModificationDenied.check_attributes_conformity() == False
            assert self.systemStockageModificationDenied.isConform == False
            assert str(self.systemStockageModificationDenied) == NOT_CONFORM_TEXT

            setattr(self.systemStockageModificationDenied, f"_{attributeName}", value)
            assert getattr(self.systemStockageModificationDenied, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageModificationDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageModificationDenied.set_target_from_instance(source) == True
        assert self.systemStockageModificationDenied.targetId == 55
        assert self.systemStockageModificationDenied.targetClassUuid == source.uuid
        assert self.systemStockageModificationDenied.targetClassName == source.className
        assert self.systemStockageModificationDenied.targetClassId == 12
        assert self.systemStockageModificationDenied.targetClassCode == 0x120
        assert self.systemStockageModificationDenied.targetComponentName == source.componentName
        assert self.systemStockageModificationDenied.targetComponentType == source.componentType
        assert self.systemStockageModificationDenied.targetSystemId == source.systemId
        assert self.systemStockageModificationDenied.targetFolderPath == source.folderPath
        assert self.systemStockageModificationDenied.targetFolderName == source.folderName
        assert self.systemStockageModificationDenied.targetFolderSize == source.folderSize
        assert self.systemStockageModificationDenied.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageModificationDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageModificationDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageModificationDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageModificationDenied.set_target_from_instance(badSource) == False
        assert self.systemStockageModificationDenied.targetId == 55

        source._componentName = 123
        assert self.systemStockageModificationDenied.set_target_from_instance(source) == False

        self.systemStockageModificationDenied.lock()
        assert self.systemStockageModificationDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageModificationDenied.set_target_from_component(source) == True
        assert self.systemStockageModificationDenied.targetId == 55
        assert self.systemStockageModificationDenied.targetClassUuid == source.uuid
        assert self.systemStockageModificationDenied.targetClassName == source.className
        assert self.systemStockageModificationDenied.targetClassId == 12
        assert self.systemStockageModificationDenied.targetClassCode == 0x120
        assert self.systemStockageModificationDenied.targetComponentName == source.componentName
        assert self.systemStockageModificationDenied.targetComponentType == source.componentType
        assert self.systemStockageModificationDenied.targetSystemId == source.systemId
        assert self.systemStockageModificationDenied.targetFolderPath == source.folderPath
        assert self.systemStockageModificationDenied.targetFolderName == source.folderName
        assert self.systemStockageModificationDenied.targetFolderSize == source.folderSize
        assert self.systemStockageModificationDenied.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageModificationDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageModificationDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageModificationDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageModificationDenied.set_target_from_component(badSource) == False
        assert self.systemStockageModificationDenied.targetId == 55

        source._componentName = 123
        assert self.systemStockageModificationDenied.set_target_from_component(source) == False

        self.systemStockageModificationDenied.lock()
        assert self.systemStockageModificationDenied.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageModificationDenied.set_target_from_folder(source) == True
        assert self.systemStockageModificationDenied.targetId == 55
        assert self.systemStockageModificationDenied.targetClassUuid == source.uuid
        assert self.systemStockageModificationDenied.targetClassName == source.className
        assert self.systemStockageModificationDenied.targetClassId == 12
        assert self.systemStockageModificationDenied.targetClassCode == 0x120
        assert self.systemStockageModificationDenied.targetComponentName == source.componentName
        assert self.systemStockageModificationDenied.targetComponentType == source.componentType
        assert self.systemStockageModificationDenied.targetSystemId == source.systemId
        assert self.systemStockageModificationDenied.targetFolderPath == source.folderPath
        assert self.systemStockageModificationDenied.targetFolderName == source.folderName
        assert self.systemStockageModificationDenied.targetFolderSize == source.folderSize
        assert self.systemStockageModificationDenied.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageModificationDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageModificationDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageModificationDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageModificationDenied.set_target_from_folder(badSource) == False
        assert self.systemStockageModificationDenied.targetId == 55

        source._componentName = 123
        assert self.systemStockageModificationDenied.set_target_from_folder(source) == False

        self.systemStockageModificationDenied.lock()
        assert self.systemStockageModificationDenied.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageModificationDenied.update({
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
        assert self.systemStockageModificationDenied.stateName == "isActive"
        assert self.systemStockageModificationDenied.oldState == "old"
        assert self.systemStockageModificationDenied.newState == "new"
        assert self.systemStockageModificationDenied.targetFolderPath == "data/new"
        assert self.systemStockageModificationDenied.targetFolderName == "new"
        assert self.systemStockageModificationDenied.targetFolderSize == 200
        assert self.systemStockageModificationDenied.targetFolderFileCount == 13
        assert self.systemStockageModificationDenied.targetStockageTotalMemory == 2000
        assert self.systemStockageModificationDenied.targetStockageAvailableMemory == 100
        assert self.systemStockageModificationDenied.targetStockageUsagePercentage == 95.5
        assert self.systemStockageModificationDenied.targetComponentName == "new component"
        assert self.systemStockageModificationDenied.targetComponentType == "soundCard"
        assert self.systemStockageModificationDenied.targetSystemId == 8
        assert self.systemStockageModificationDenied.targetId == 43
        assert self.systemStockageModificationDenied.targetClassUuid == "new-target-uuid"
        assert self.systemStockageModificationDenied.targetClassName == "NewTarget"
        assert self.systemStockageModificationDenied.targetClassId == 11
        assert self.systemStockageModificationDenied.targetClassCode == 257
        assert self.systemStockageModificationDenied.description == "updated"

        assert self.systemStockageModificationDenied.update({"unknownKey": 1}) == False
        assert self.systemStockageModificationDenied.update("not_a_dict") == False
        assert self.systemStockageModificationDenied.update({"readOnly": True}) == True
        assert self.systemStockageModificationDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageModificationDenied.to_dict()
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
        assert data["checksum"] == self.systemStockageModificationDenied.checksum
        assert "checksum" not in self.systemStockageModificationDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageModificationDenied(readOnly=False)
        assert target.from_dict(self.systemStockageModificationDenied.to_dict()) == True
        assert target == self.systemStockageModificationDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageModificationDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageModificationDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageModificationDenied)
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
        assert self.systemStockageModificationDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageModificationDenied.uuid == "restored-uuid"
        assert self.systemStockageModificationDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageModificationDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageModificationDenied.checksum
        assert self.systemStockageModificationDenied.restore_identity({}) == False
        assert self.systemStockageModificationDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageModificationDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageModificationDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageModificationDenied.clone()
            assert clone.uuid != self.systemStockageModificationDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageModificationDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageModificationDenied = self.build_systemStockageModificationDenied(readOnly=True)
        assert lockedSystemStockageModificationDenied.unlock() == True
        assert lockedSystemStockageModificationDenied.instanceVersion == 2
        assert lockedSystemStockageModificationDenied.unlock() == False
        assert lockedSystemStockageModificationDenied.instanceVersion == 2
