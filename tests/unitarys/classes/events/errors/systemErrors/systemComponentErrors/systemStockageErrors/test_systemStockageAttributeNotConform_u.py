"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAttributeNotConform import *

class Test_systemStockageAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the SystemStockageAttributeNotConform

            attribute:
                systemStockageAttributeNotConform: class to test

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

    def build_systemStockageAttributeNotConform(self, readOnly: bool = False):
        return SystemStockageAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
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
            eventType="systemStockageAttributeNotConform",
            event="system stockage attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAttributeNotConform",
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
            self.systemStockageAttributeNotConform = self.build_systemStockageAttributeNotConform()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageAttributeNotConform, SystemStockageAttributeNotConform)
        assert isinstance(self.systemStockageAttributeNotConform, SystemStockageError)
        assert isinstance(self.systemStockageAttributeNotConform, SystemStockageEvent)
        assert isinstance(self.systemStockageAttributeNotConform, FolderAttributeNotConform)
        assert isinstance(self.systemStockageAttributeNotConform, FolderError)
        assert isinstance(self.systemStockageAttributeNotConform, FolderEvent)
        assert isinstance(self.systemStockageAttributeNotConform, SystemComponentAttributeNotConform)
        assert isinstance(self.systemStockageAttributeNotConform, SystemComponentError)
        assert isinstance(self.systemStockageAttributeNotConform, SystemComponentEvent)
        assert isinstance(self.systemStockageAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.systemStockageAttributeNotConform, ClassError)
        assert isinstance(self.systemStockageAttributeNotConform, ClassEvent)
        assert isinstance(self.systemStockageAttributeNotConform, Error)
        assert isinstance(self.systemStockageAttributeNotConform, Event)
        assert isinstance(self.systemStockageAttributeNotConform, MainClass)
        assert isinstance(self.systemStockageAttributeNotConform, Exception)

        assert self.systemStockageAttributeNotConform.id == 1
        assert self.systemStockageAttributeNotConform.attributeName == "description"
        assert self.systemStockageAttributeNotConform.expectedType == "str"
        assert self.systemStockageAttributeNotConform.targetFolderPath == "data/disk"
        assert self.systemStockageAttributeNotConform.targetFolderName == "disk"
        assert self.systemStockageAttributeNotConform.targetFolderSize == 100
        assert self.systemStockageAttributeNotConform.targetFolderFileCount == 12
        assert self.systemStockageAttributeNotConform.targetStockageTotalMemory == 1000
        assert self.systemStockageAttributeNotConform.targetStockageAvailableMemory == 750
        assert self.systemStockageAttributeNotConform.targetStockageUsagePercentage == 25.0
        assert self.systemStockageAttributeNotConform.targetComponentName == "test component"
        assert self.systemStockageAttributeNotConform.targetComponentType == "graphicCard"
        assert self.systemStockageAttributeNotConform.targetSystemId == 7
        assert self.systemStockageAttributeNotConform.targetId == 42
        assert self.systemStockageAttributeNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageAttributeNotConform.targetClassName == "TestTarget"
        assert self.systemStockageAttributeNotConform.targetClassId == 10
        assert self.systemStockageAttributeNotConform.targetClassCode == 256
        assert self.systemStockageAttributeNotConform.eventType == "systemStockageAttributeNotConform"
        assert self.systemStockageAttributeNotConform.event == "system stockage attribute not conform"
        assert self.systemStockageAttributeNotConform.classType == "SystemStockageAttributeNotConform"
        assert self.systemStockageAttributeNotConform.className == "SystemStockageAttributeNotConform"
        assert self.systemStockageAttributeNotConform.isConform == True

    def test_creation(self):
        defaultSystemStockageAttributeNotConform = SystemStockageAttributeNotConform()
        assert defaultSystemStockageAttributeNotConform.id == 0
        assert defaultSystemStockageAttributeNotConform.readOnly == True
        assert defaultSystemStockageAttributeNotConform.attributeName == ""
        assert defaultSystemStockageAttributeNotConform.expectedType == ""
        assert defaultSystemStockageAttributeNotConform.targetFolderPath == ""
        assert defaultSystemStockageAttributeNotConform.targetFolderName == ""
        assert defaultSystemStockageAttributeNotConform.targetFolderSize == -1
        assert defaultSystemStockageAttributeNotConform.targetFolderFileCount == -1
        assert defaultSystemStockageAttributeNotConform.targetStockageTotalMemory == -1
        assert defaultSystemStockageAttributeNotConform.targetStockageAvailableMemory == -1
        assert defaultSystemStockageAttributeNotConform.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageAttributeNotConform.targetComponentName == ""
        assert defaultSystemStockageAttributeNotConform.targetComponentType == ""
        assert defaultSystemStockageAttributeNotConform.targetSystemId == 0
        assert defaultSystemStockageAttributeNotConform.targetId == 0
        assert defaultSystemStockageAttributeNotConform.targetClassUuid == ""
        assert defaultSystemStockageAttributeNotConform.targetClassName == ""
        assert defaultSystemStockageAttributeNotConform.targetClassId == 0
        assert defaultSystemStockageAttributeNotConform.targetClassCode == 0
        assert defaultSystemStockageAttributeNotConform.eventType == "systemStockageError"
        assert defaultSystemStockageAttributeNotConform.event == "system stockage attribute not conform"
        assert defaultSystemStockageAttributeNotConform.eventCode == 422
        assert defaultSystemStockageAttributeNotConform.eventLevel == 2
        assert defaultSystemStockageAttributeNotConform.classType == "SystemStockageAttributeNotConform"
        assert defaultSystemStockageAttributeNotConform.className == "SystemStockageAttributeNotConform"
        assert defaultSystemStockageAttributeNotConform.isConform == True

        with self.assertRaises(SystemStockageAttributeNotConform):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(FolderAttributeNotConform):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(FolderError):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(SystemComponentAttributeNotConform):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(ClassError):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(Error):
            raise defaultSystemStockageAttributeNotConform
        with self.assertRaises(Event):
            raise defaultSystemStockageAttributeNotConform

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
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
                SystemStockageAttributeNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageAttributeNotConform.to_dict()
        createdSystemStockageAttributeNotConform = SystemStockageAttributeNotConform.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageAttributeNotConform, SystemStockageAttributeNotConform)
        assert createdSystemStockageAttributeNotConform == self.systemStockageAttributeNotConform
        assert createdSystemStockageAttributeNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageAttributeNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageAttributeNotConform = SystemStockageAttributeNotConform.__init_from_json__(self.systemStockageAttributeNotConform.to_json())
        assert isinstance(createdSystemStockageAttributeNotConform, SystemStockageAttributeNotConform)
        assert createdSystemStockageAttributeNotConform == self.systemStockageAttributeNotConform

        with self.assertRaises(TypeError):
            SystemStockageAttributeNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageAttributeNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageAttributeNotConform = SystemStockageAttributeNotConform.__init_from_bytes__(self.systemStockageAttributeNotConform.to_bytes())
        assert isinstance(createdSystemStockageAttributeNotConform, SystemStockageAttributeNotConform)
        assert createdSystemStockageAttributeNotConform == self.systemStockageAttributeNotConform

        with self.assertRaises(TypeError):
            SystemStockageAttributeNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageAttributeNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("attributeName", "tags", 123),
            ("expectedType", "list", 123),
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
            setattr(self.systemStockageAttributeNotConform, attributeName, newValue)
            assert getattr(self.systemStockageAttributeNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageAttributeNotConform, attributeName, badValue)
            assert getattr(self.systemStockageAttributeNotConform, attributeName) == newValue

            self.systemStockageAttributeNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageAttributeNotConform, attributeName, newValue)
            self.systemStockageAttributeNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageAttributeNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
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
            value = getattr(self.systemStockageAttributeNotConform, attributeName)
            setattr(self.systemStockageAttributeNotConform, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageAttributeNotConform, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageAttributeNotConform.check_attributes_conformity() == False
            assert self.systemStockageAttributeNotConform.isConform == False
            assert str(self.systemStockageAttributeNotConform) == NOT_CONFORM_TEXT

            setattr(self.systemStockageAttributeNotConform, f"_{attributeName}", value)
            assert getattr(self.systemStockageAttributeNotConform, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageAttributeNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageAttributeNotConform.set_target_from_instance(source) == True
        assert self.systemStockageAttributeNotConform.targetId == 55
        assert self.systemStockageAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemStockageAttributeNotConform.targetClassName == source.className
        assert self.systemStockageAttributeNotConform.targetClassId == 12
        assert self.systemStockageAttributeNotConform.targetClassCode == 0x120
        assert self.systemStockageAttributeNotConform.targetComponentName == source.componentName
        assert self.systemStockageAttributeNotConform.targetComponentType == source.componentType
        assert self.systemStockageAttributeNotConform.targetSystemId == source.systemId
        assert self.systemStockageAttributeNotConform.targetFolderPath == source.folderPath
        assert self.systemStockageAttributeNotConform.targetFolderName == source.folderName
        assert self.systemStockageAttributeNotConform.targetFolderSize == source.folderSize
        assert self.systemStockageAttributeNotConform.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAttributeNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAttributeNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAttributeNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAttributeNotConform.set_target_from_instance(badSource) == False
        assert self.systemStockageAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.systemStockageAttributeNotConform.set_target_from_instance(source) == False

        self.systemStockageAttributeNotConform.lock()
        assert self.systemStockageAttributeNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageAttributeNotConform.set_target_from_component(source) == True
        assert self.systemStockageAttributeNotConform.targetId == 55
        assert self.systemStockageAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemStockageAttributeNotConform.targetClassName == source.className
        assert self.systemStockageAttributeNotConform.targetClassId == 12
        assert self.systemStockageAttributeNotConform.targetClassCode == 0x120
        assert self.systemStockageAttributeNotConform.targetComponentName == source.componentName
        assert self.systemStockageAttributeNotConform.targetComponentType == source.componentType
        assert self.systemStockageAttributeNotConform.targetSystemId == source.systemId
        assert self.systemStockageAttributeNotConform.targetFolderPath == source.folderPath
        assert self.systemStockageAttributeNotConform.targetFolderName == source.folderName
        assert self.systemStockageAttributeNotConform.targetFolderSize == source.folderSize
        assert self.systemStockageAttributeNotConform.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAttributeNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAttributeNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAttributeNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAttributeNotConform.set_target_from_component(badSource) == False
        assert self.systemStockageAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.systemStockageAttributeNotConform.set_target_from_component(source) == False

        self.systemStockageAttributeNotConform.lock()
        assert self.systemStockageAttributeNotConform.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageAttributeNotConform.set_target_from_folder(source) == True
        assert self.systemStockageAttributeNotConform.targetId == 55
        assert self.systemStockageAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemStockageAttributeNotConform.targetClassName == source.className
        assert self.systemStockageAttributeNotConform.targetClassId == 12
        assert self.systemStockageAttributeNotConform.targetClassCode == 0x120
        assert self.systemStockageAttributeNotConform.targetComponentName == source.componentName
        assert self.systemStockageAttributeNotConform.targetComponentType == source.componentType
        assert self.systemStockageAttributeNotConform.targetSystemId == source.systemId
        assert self.systemStockageAttributeNotConform.targetFolderPath == source.folderPath
        assert self.systemStockageAttributeNotConform.targetFolderName == source.folderName
        assert self.systemStockageAttributeNotConform.targetFolderSize == source.folderSize
        assert self.systemStockageAttributeNotConform.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAttributeNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAttributeNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAttributeNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageAttributeNotConform.set_target_from_folder(badSource) == False
        assert self.systemStockageAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.systemStockageAttributeNotConform.set_target_from_folder(source) == False

        self.systemStockageAttributeNotConform.lock()
        assert self.systemStockageAttributeNotConform.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageAttributeNotConform.update({
            "attributeName": "tags",
            "expectedType": "list",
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
        assert self.systemStockageAttributeNotConform.attributeName == "tags"
        assert self.systemStockageAttributeNotConform.expectedType == "list"
        assert self.systemStockageAttributeNotConform.targetFolderPath == "data/new"
        assert self.systemStockageAttributeNotConform.targetFolderName == "new"
        assert self.systemStockageAttributeNotConform.targetFolderSize == 200
        assert self.systemStockageAttributeNotConform.targetFolderFileCount == 13
        assert self.systemStockageAttributeNotConform.targetStockageTotalMemory == 2000
        assert self.systemStockageAttributeNotConform.targetStockageAvailableMemory == 100
        assert self.systemStockageAttributeNotConform.targetStockageUsagePercentage == 95.5
        assert self.systemStockageAttributeNotConform.targetComponentName == "new component"
        assert self.systemStockageAttributeNotConform.targetComponentType == "soundCard"
        assert self.systemStockageAttributeNotConform.targetSystemId == 8
        assert self.systemStockageAttributeNotConform.targetId == 43
        assert self.systemStockageAttributeNotConform.targetClassUuid == "new-target-uuid"
        assert self.systemStockageAttributeNotConform.targetClassName == "NewTarget"
        assert self.systemStockageAttributeNotConform.targetClassId == 11
        assert self.systemStockageAttributeNotConform.targetClassCode == 257
        assert self.systemStockageAttributeNotConform.description == "updated"

        assert self.systemStockageAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.systemStockageAttributeNotConform.update("not_a_dict") == False
        assert self.systemStockageAttributeNotConform.update({"readOnly": True}) == True
        assert self.systemStockageAttributeNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageAttributeNotConform.to_dict()
        assert data["attributeName"] == "description"
        assert data["expectedType"] == "str"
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
        assert data["checksum"] == self.systemStockageAttributeNotConform.checksum
        assert "checksum" not in self.systemStockageAttributeNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageAttributeNotConform(readOnly=False)
        assert target.from_dict(self.systemStockageAttributeNotConform.to_dict()) == True
        assert target == self.systemStockageAttributeNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageAttributeNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageAttributeNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageAttributeNotConform)
        assert "attributeName: description" in text
        assert "expectedType: str" in text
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
        assert self.systemStockageAttributeNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageAttributeNotConform.uuid == "restored-uuid"
        assert self.systemStockageAttributeNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageAttributeNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageAttributeNotConform.checksum
        assert self.systemStockageAttributeNotConform.restore_identity({}) == False
        assert self.systemStockageAttributeNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageAttributeNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageAttributeNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageAttributeNotConform.clone()
            assert clone.uuid != self.systemStockageAttributeNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageAttributeNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageAttributeNotConform = self.build_systemStockageAttributeNotConform(readOnly=True)
        assert lockedSystemStockageAttributeNotConform.unlock() == True
        assert lockedSystemStockageAttributeNotConform.instanceVersion == 2
        assert lockedSystemStockageAttributeNotConform.unlock() == False
        assert lockedSystemStockageAttributeNotConform.instanceVersion == 2
