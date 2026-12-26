"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageNotConform import *

class Test_systemStockageNotConform_u(unittest.TestCase):
    """
        testing class of the SystemStockageNotConform

            attribute:
                systemStockageNotConform: class to test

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

    def build_systemStockageNotConform(self, readOnly: bool = False):
        return SystemStockageNotConform(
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
            eventType="systemStockageNotConform",
            event="system stockage not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageNotConform",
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
            self.systemStockageNotConform = self.build_systemStockageNotConform()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageNotConform, SystemStockageNotConform)
        assert isinstance(self.systemStockageNotConform, SystemStockageError)
        assert isinstance(self.systemStockageNotConform, SystemStockageEvent)
        assert isinstance(self.systemStockageNotConform, FolderNotConform)
        assert isinstance(self.systemStockageNotConform, FolderError)
        assert isinstance(self.systemStockageNotConform, FolderEvent)
        assert isinstance(self.systemStockageNotConform, SystemComponentNotConform)
        assert isinstance(self.systemStockageNotConform, SystemComponentError)
        assert isinstance(self.systemStockageNotConform, SystemComponentEvent)
        assert isinstance(self.systemStockageNotConform, ClassNotConform)
        assert isinstance(self.systemStockageNotConform, ClassError)
        assert isinstance(self.systemStockageNotConform, ClassEvent)
        assert isinstance(self.systemStockageNotConform, Error)
        assert isinstance(self.systemStockageNotConform, Event)
        assert isinstance(self.systemStockageNotConform, MainClass)
        assert isinstance(self.systemStockageNotConform, Exception)

        assert self.systemStockageNotConform.id == 1
        assert self.systemStockageNotConform.targetFolderPath == "data/disk"
        assert self.systemStockageNotConform.targetFolderName == "disk"
        assert self.systemStockageNotConform.targetFolderSize == 100
        assert self.systemStockageNotConform.targetFolderFileCount == 12
        assert self.systemStockageNotConform.targetStockageTotalMemory == 1000
        assert self.systemStockageNotConform.targetStockageAvailableMemory == 750
        assert self.systemStockageNotConform.targetStockageUsagePercentage == 25.0
        assert self.systemStockageNotConform.targetComponentName == "test component"
        assert self.systemStockageNotConform.targetComponentType == "graphicCard"
        assert self.systemStockageNotConform.targetSystemId == 7
        assert self.systemStockageNotConform.targetId == 42
        assert self.systemStockageNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageNotConform.targetClassName == "TestTarget"
        assert self.systemStockageNotConform.targetClassId == 10
        assert self.systemStockageNotConform.targetClassCode == 256
        assert self.systemStockageNotConform.eventType == "systemStockageNotConform"
        assert self.systemStockageNotConform.event == "system stockage not conform"
        assert self.systemStockageNotConform.classType == "SystemStockageNotConform"
        assert self.systemStockageNotConform.className == "SystemStockageNotConform"
        assert self.systemStockageNotConform.isConform == True

    def test_creation(self):
        defaultSystemStockageNotConform = SystemStockageNotConform()
        assert defaultSystemStockageNotConform.id == 0
        assert defaultSystemStockageNotConform.readOnly == True
        assert defaultSystemStockageNotConform.targetFolderPath == ""
        assert defaultSystemStockageNotConform.targetFolderName == ""
        assert defaultSystemStockageNotConform.targetFolderSize == -1
        assert defaultSystemStockageNotConform.targetFolderFileCount == -1
        assert defaultSystemStockageNotConform.targetStockageTotalMemory == -1
        assert defaultSystemStockageNotConform.targetStockageAvailableMemory == -1
        assert defaultSystemStockageNotConform.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageNotConform.targetComponentName == ""
        assert defaultSystemStockageNotConform.targetComponentType == ""
        assert defaultSystemStockageNotConform.targetSystemId == 0
        assert defaultSystemStockageNotConform.targetId == 0
        assert defaultSystemStockageNotConform.targetClassUuid == ""
        assert defaultSystemStockageNotConform.targetClassName == ""
        assert defaultSystemStockageNotConform.targetClassId == 0
        assert defaultSystemStockageNotConform.targetClassCode == 0
        assert defaultSystemStockageNotConform.eventType == "systemStockageError"
        assert defaultSystemStockageNotConform.event == "system stockage not conform"
        assert defaultSystemStockageNotConform.eventCode == 422
        assert defaultSystemStockageNotConform.eventLevel == 3
        assert defaultSystemStockageNotConform.classType == "SystemStockageNotConform"
        assert defaultSystemStockageNotConform.className == "SystemStockageNotConform"
        assert defaultSystemStockageNotConform.isConform == True

        with self.assertRaises(SystemStockageNotConform):
            raise defaultSystemStockageNotConform
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageNotConform
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageNotConform
        with self.assertRaises(FolderNotConform):
            raise defaultSystemStockageNotConform
        with self.assertRaises(FolderError):
            raise defaultSystemStockageNotConform
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageNotConform
        with self.assertRaises(SystemComponentNotConform):
            raise defaultSystemStockageNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageNotConform
        with self.assertRaises(ClassNotConform):
            raise defaultSystemStockageNotConform
        with self.assertRaises(ClassError):
            raise defaultSystemStockageNotConform
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageNotConform
        with self.assertRaises(Error):
            raise defaultSystemStockageNotConform
        with self.assertRaises(Event):
            raise defaultSystemStockageNotConform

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
                SystemStockageNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageNotConform.to_dict()
        createdSystemStockageNotConform = SystemStockageNotConform.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageNotConform, SystemStockageNotConform)
        assert createdSystemStockageNotConform == self.systemStockageNotConform
        assert createdSystemStockageNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageNotConform = SystemStockageNotConform.__init_from_json__(self.systemStockageNotConform.to_json())
        assert isinstance(createdSystemStockageNotConform, SystemStockageNotConform)
        assert createdSystemStockageNotConform == self.systemStockageNotConform

        with self.assertRaises(TypeError):
            SystemStockageNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageNotConform = SystemStockageNotConform.__init_from_bytes__(self.systemStockageNotConform.to_bytes())
        assert isinstance(createdSystemStockageNotConform, SystemStockageNotConform)
        assert createdSystemStockageNotConform == self.systemStockageNotConform

        with self.assertRaises(TypeError):
            SystemStockageNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageNotConform, attributeName, newValue)
            assert getattr(self.systemStockageNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageNotConform, attributeName, badValue)
            assert getattr(self.systemStockageNotConform, attributeName) == newValue

            self.systemStockageNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageNotConform, attributeName, newValue)
            self.systemStockageNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageNotConform.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageNotConform, attributeName)
            setattr(self.systemStockageNotConform, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageNotConform, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageNotConform.check_attributes_conformity() == False
            assert self.systemStockageNotConform.isConform == False
            assert str(self.systemStockageNotConform) == NOT_CONFORM_TEXT

            setattr(self.systemStockageNotConform, f"_{attributeName}", value)
            assert getattr(self.systemStockageNotConform, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageNotConform.set_target_from_instance(source) == True
        assert self.systemStockageNotConform.targetId == 55
        assert self.systemStockageNotConform.targetClassUuid == source.uuid
        assert self.systemStockageNotConform.targetClassName == source.className
        assert self.systemStockageNotConform.targetClassId == 12
        assert self.systemStockageNotConform.targetClassCode == 0x120
        assert self.systemStockageNotConform.targetComponentName == source.componentName
        assert self.systemStockageNotConform.targetComponentType == source.componentType
        assert self.systemStockageNotConform.targetSystemId == source.systemId
        assert self.systemStockageNotConform.targetFolderPath == source.folderPath
        assert self.systemStockageNotConform.targetFolderName == source.folderName
        assert self.systemStockageNotConform.targetFolderSize == source.folderSize
        assert self.systemStockageNotConform.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageNotConform.set_target_from_instance(badSource) == False
        assert self.systemStockageNotConform.targetId == 55

        source._componentName = 123
        assert self.systemStockageNotConform.set_target_from_instance(source) == False

        self.systemStockageNotConform.lock()
        assert self.systemStockageNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageNotConform.set_target_from_component(source) == True
        assert self.systemStockageNotConform.targetId == 55
        assert self.systemStockageNotConform.targetClassUuid == source.uuid
        assert self.systemStockageNotConform.targetClassName == source.className
        assert self.systemStockageNotConform.targetClassId == 12
        assert self.systemStockageNotConform.targetClassCode == 0x120
        assert self.systemStockageNotConform.targetComponentName == source.componentName
        assert self.systemStockageNotConform.targetComponentType == source.componentType
        assert self.systemStockageNotConform.targetSystemId == source.systemId
        assert self.systemStockageNotConform.targetFolderPath == source.folderPath
        assert self.systemStockageNotConform.targetFolderName == source.folderName
        assert self.systemStockageNotConform.targetFolderSize == source.folderSize
        assert self.systemStockageNotConform.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageNotConform.set_target_from_component(badSource) == False
        assert self.systemStockageNotConform.targetId == 55

        source._componentName = 123
        assert self.systemStockageNotConform.set_target_from_component(source) == False

        self.systemStockageNotConform.lock()
        assert self.systemStockageNotConform.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageNotConform.set_target_from_folder(source) == True
        assert self.systemStockageNotConform.targetId == 55
        assert self.systemStockageNotConform.targetClassUuid == source.uuid
        assert self.systemStockageNotConform.targetClassName == source.className
        assert self.systemStockageNotConform.targetClassId == 12
        assert self.systemStockageNotConform.targetClassCode == 0x120
        assert self.systemStockageNotConform.targetComponentName == source.componentName
        assert self.systemStockageNotConform.targetComponentType == source.componentType
        assert self.systemStockageNotConform.targetSystemId == source.systemId
        assert self.systemStockageNotConform.targetFolderPath == source.folderPath
        assert self.systemStockageNotConform.targetFolderName == source.folderName
        assert self.systemStockageNotConform.targetFolderSize == source.folderSize
        assert self.systemStockageNotConform.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageNotConform.set_target_from_folder(badSource) == False
        assert self.systemStockageNotConform.targetId == 55

        source._componentName = 123
        assert self.systemStockageNotConform.set_target_from_folder(source) == False

        self.systemStockageNotConform.lock()
        assert self.systemStockageNotConform.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageNotConform.update({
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
        assert self.systemStockageNotConform.targetFolderPath == "data/new"
        assert self.systemStockageNotConform.targetFolderName == "new"
        assert self.systemStockageNotConform.targetFolderSize == 200
        assert self.systemStockageNotConform.targetFolderFileCount == 13
        assert self.systemStockageNotConform.targetStockageTotalMemory == 2000
        assert self.systemStockageNotConform.targetStockageAvailableMemory == 100
        assert self.systemStockageNotConform.targetStockageUsagePercentage == 95.5
        assert self.systemStockageNotConform.targetComponentName == "new component"
        assert self.systemStockageNotConform.targetComponentType == "soundCard"
        assert self.systemStockageNotConform.targetSystemId == 8
        assert self.systemStockageNotConform.targetId == 43
        assert self.systemStockageNotConform.targetClassUuid == "new-target-uuid"
        assert self.systemStockageNotConform.targetClassName == "NewTarget"
        assert self.systemStockageNotConform.targetClassId == 11
        assert self.systemStockageNotConform.targetClassCode == 257
        assert self.systemStockageNotConform.description == "updated"

        assert self.systemStockageNotConform.update({"unknownKey": 1}) == False
        assert self.systemStockageNotConform.update("not_a_dict") == False
        assert self.systemStockageNotConform.update({"readOnly": True}) == True
        assert self.systemStockageNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageNotConform.to_dict()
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
        assert data["checksum"] == self.systemStockageNotConform.checksum
        assert "checksum" not in self.systemStockageNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageNotConform(readOnly=False)
        assert target.from_dict(self.systemStockageNotConform.to_dict()) == True
        assert target == self.systemStockageNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageNotConform)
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
        assert self.systemStockageNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageNotConform.uuid == "restored-uuid"
        assert self.systemStockageNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageNotConform.checksum
        assert self.systemStockageNotConform.restore_identity({}) == False
        assert self.systemStockageNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageNotConform.clone()
            assert clone.uuid != self.systemStockageNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageNotConform = self.build_systemStockageNotConform(readOnly=True)
        assert lockedSystemStockageNotConform.unlock() == True
        assert lockedSystemStockageNotConform.instanceVersion == 2
        assert lockedSystemStockageNotConform.unlock() == False
        assert lockedSystemStockageNotConform.instanceVersion == 2
