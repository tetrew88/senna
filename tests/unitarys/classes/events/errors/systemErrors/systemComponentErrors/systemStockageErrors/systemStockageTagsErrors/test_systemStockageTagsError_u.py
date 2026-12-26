"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.systemStockageTagsError import *

class Test_systemStockageTagsError_u(unittest.TestCase):
    """
        testing class of the SystemStockageTagsError

            attribute:
                systemStockageTagsError: class to test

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

    def build_systemStockageTagsError(self, readOnly: bool = False):
        return SystemStockageTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="systemStockageTagsError",
            event="system stockage tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagsError",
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
            self.systemStockageTagsError = self.build_systemStockageTagsError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageTagsError, SystemStockageTagsError)
        assert isinstance(self.systemStockageTagsError, SystemStockageError)
        assert isinstance(self.systemStockageTagsError, SystemStockageEvent)
        assert isinstance(self.systemStockageTagsError, FolderTagsError)
        assert isinstance(self.systemStockageTagsError, FolderError)
        assert isinstance(self.systemStockageTagsError, FolderEvent)
        assert isinstance(self.systemStockageTagsError, SystemComponentTagsError)
        assert isinstance(self.systemStockageTagsError, SystemComponentError)
        assert isinstance(self.systemStockageTagsError, SystemComponentEvent)
        assert isinstance(self.systemStockageTagsError, ClassTagsError)
        assert isinstance(self.systemStockageTagsError, ClassTagsEvent)
        assert isinstance(self.systemStockageTagsError, ClassError)
        assert isinstance(self.systemStockageTagsError, ClassEvent)
        assert isinstance(self.systemStockageTagsError, Error)
        assert isinstance(self.systemStockageTagsError, Event)
        assert isinstance(self.systemStockageTagsError, MainClass)
        assert isinstance(self.systemStockageTagsError, Exception)

        assert self.systemStockageTagsError.id == 1
        assert self.systemStockageTagsError.tagAction == "added"
        assert self.systemStockageTagsError.targetTag == "office"
        assert self.systemStockageTagsError.targetFolderPath == "data/disk"
        assert self.systemStockageTagsError.targetFolderName == "disk"
        assert self.systemStockageTagsError.targetFolderSize == 100
        assert self.systemStockageTagsError.targetFolderFileCount == 12
        assert self.systemStockageTagsError.targetStockageTotalMemory == 1000
        assert self.systemStockageTagsError.targetStockageAvailableMemory == 750
        assert self.systemStockageTagsError.targetStockageUsagePercentage == 25.0
        assert self.systemStockageTagsError.targetComponentName == "test component"
        assert self.systemStockageTagsError.targetComponentType == "graphicCard"
        assert self.systemStockageTagsError.targetSystemId == 7
        assert self.systemStockageTagsError.targetId == 42
        assert self.systemStockageTagsError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageTagsError.targetClassName == "TestTarget"
        assert self.systemStockageTagsError.targetClassId == 10
        assert self.systemStockageTagsError.targetClassCode == 256
        assert self.systemStockageTagsError.eventType == "systemStockageTagsError"
        assert self.systemStockageTagsError.event == "system stockage tags error"
        assert self.systemStockageTagsError.classType == "SystemStockageTagsError"
        assert self.systemStockageTagsError.className == "SystemStockageTagsError"
        assert self.systemStockageTagsError.isConform == True

    def test_creation(self):
        defaultSystemStockageTagsError = SystemStockageTagsError()
        assert defaultSystemStockageTagsError.id == 0
        assert defaultSystemStockageTagsError.readOnly == True
        assert defaultSystemStockageTagsError.tagAction == ""
        assert defaultSystemStockageTagsError.targetTag == ""
        assert defaultSystemStockageTagsError.targetFolderPath == ""
        assert defaultSystemStockageTagsError.targetFolderName == ""
        assert defaultSystemStockageTagsError.targetFolderSize == -1
        assert defaultSystemStockageTagsError.targetFolderFileCount == -1
        assert defaultSystemStockageTagsError.targetStockageTotalMemory == -1
        assert defaultSystemStockageTagsError.targetStockageAvailableMemory == -1
        assert defaultSystemStockageTagsError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageTagsError.targetComponentName == ""
        assert defaultSystemStockageTagsError.targetComponentType == ""
        assert defaultSystemStockageTagsError.targetSystemId == 0
        assert defaultSystemStockageTagsError.targetId == 0
        assert defaultSystemStockageTagsError.targetClassUuid == ""
        assert defaultSystemStockageTagsError.targetClassName == ""
        assert defaultSystemStockageTagsError.targetClassId == 0
        assert defaultSystemStockageTagsError.targetClassCode == 0
        assert defaultSystemStockageTagsError.eventType == "systemStockageTagsError"
        assert defaultSystemStockageTagsError.event == "system stockage tags error"
        assert defaultSystemStockageTagsError.eventCode == 500
        assert defaultSystemStockageTagsError.eventLevel == 2
        assert defaultSystemStockageTagsError.classType == "SystemStockageTagsError"
        assert defaultSystemStockageTagsError.className == "SystemStockageTagsError"
        assert defaultSystemStockageTagsError.isConform == True

        with self.assertRaises(SystemStockageTagsError):
            raise defaultSystemStockageTagsError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockageTagsError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageTagsError
        with self.assertRaises(FolderTagsError):
            raise defaultSystemStockageTagsError
        with self.assertRaises(FolderError):
            raise defaultSystemStockageTagsError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageTagsError
        with self.assertRaises(SystemComponentTagsError):
            raise defaultSystemStockageTagsError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockageTagsError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageTagsError
        with self.assertRaises(ClassTagsError):
            raise defaultSystemStockageTagsError
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemStockageTagsError
        with self.assertRaises(ClassError):
            raise defaultSystemStockageTagsError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageTagsError
        with self.assertRaises(Error):
            raise defaultSystemStockageTagsError
        with self.assertRaises(Event):
            raise defaultSystemStockageTagsError

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                SystemStockageTagsError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageTagsError.to_dict()
        createdSystemStockageTagsError = SystemStockageTagsError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageTagsError, SystemStockageTagsError)
        assert createdSystemStockageTagsError == self.systemStockageTagsError
        assert createdSystemStockageTagsError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageTagsError = SystemStockageTagsError.__init_from_json__(self.systemStockageTagsError.to_json())
        assert isinstance(createdSystemStockageTagsError, SystemStockageTagsError)
        assert createdSystemStockageTagsError == self.systemStockageTagsError

        with self.assertRaises(TypeError):
            SystemStockageTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageTagsError = SystemStockageTagsError.__init_from_bytes__(self.systemStockageTagsError.to_bytes())
        assert isinstance(createdSystemStockageTagsError, SystemStockageTagsError)
        assert createdSystemStockageTagsError == self.systemStockageTagsError

        with self.assertRaises(TypeError):
            SystemStockageTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageTagsError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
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
            setattr(self.systemStockageTagsError, attributeName, newValue)
            assert getattr(self.systemStockageTagsError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageTagsError, attributeName, badValue)
            assert getattr(self.systemStockageTagsError, attributeName) == newValue

            self.systemStockageTagsError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageTagsError, attributeName, newValue)
            self.systemStockageTagsError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageTagsError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
            value = getattr(self.systemStockageTagsError, attributeName)
            setattr(self.systemStockageTagsError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageTagsError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageTagsError.check_attributes_conformity() == False
            assert self.systemStockageTagsError.isConform == False
            assert str(self.systemStockageTagsError) == NOT_CONFORM_TEXT

            setattr(self.systemStockageTagsError, f"_{attributeName}", value)
            assert getattr(self.systemStockageTagsError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageTagsError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageTagsError.set_target_from_instance(source) == True
        assert self.systemStockageTagsError.targetId == 55
        assert self.systemStockageTagsError.targetClassUuid == source.uuid
        assert self.systemStockageTagsError.targetClassName == source.className
        assert self.systemStockageTagsError.targetClassId == 12
        assert self.systemStockageTagsError.targetClassCode == 0x120
        assert self.systemStockageTagsError.targetComponentName == source.componentName
        assert self.systemStockageTagsError.targetComponentType == source.componentType
        assert self.systemStockageTagsError.targetSystemId == source.systemId
        assert self.systemStockageTagsError.targetFolderPath == source.folderPath
        assert self.systemStockageTagsError.targetFolderName == source.folderName
        assert self.systemStockageTagsError.targetFolderSize == source.folderSize
        assert self.systemStockageTagsError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsError.set_target_from_instance(badSource) == False
        assert self.systemStockageTagsError.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsError.set_target_from_instance(source) == False

        self.systemStockageTagsError.lock()
        assert self.systemStockageTagsError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageTagsError.set_target_from_component(source) == True
        assert self.systemStockageTagsError.targetId == 55
        assert self.systemStockageTagsError.targetClassUuid == source.uuid
        assert self.systemStockageTagsError.targetClassName == source.className
        assert self.systemStockageTagsError.targetClassId == 12
        assert self.systemStockageTagsError.targetClassCode == 0x120
        assert self.systemStockageTagsError.targetComponentName == source.componentName
        assert self.systemStockageTagsError.targetComponentType == source.componentType
        assert self.systemStockageTagsError.targetSystemId == source.systemId
        assert self.systemStockageTagsError.targetFolderPath == source.folderPath
        assert self.systemStockageTagsError.targetFolderName == source.folderName
        assert self.systemStockageTagsError.targetFolderSize == source.folderSize
        assert self.systemStockageTagsError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsError.set_target_from_component(badSource) == False
        assert self.systemStockageTagsError.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsError.set_target_from_component(source) == False

        self.systemStockageTagsError.lock()
        assert self.systemStockageTagsError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageTagsError.set_target_from_folder(source) == True
        assert self.systemStockageTagsError.targetId == 55
        assert self.systemStockageTagsError.targetClassUuid == source.uuid
        assert self.systemStockageTagsError.targetClassName == source.className
        assert self.systemStockageTagsError.targetClassId == 12
        assert self.systemStockageTagsError.targetClassCode == 0x120
        assert self.systemStockageTagsError.targetComponentName == source.componentName
        assert self.systemStockageTagsError.targetComponentType == source.componentType
        assert self.systemStockageTagsError.targetSystemId == source.systemId
        assert self.systemStockageTagsError.targetFolderPath == source.folderPath
        assert self.systemStockageTagsError.targetFolderName == source.folderName
        assert self.systemStockageTagsError.targetFolderSize == source.folderSize
        assert self.systemStockageTagsError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageTagsError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageTagsError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageTagsError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageTagsError.set_target_from_folder(badSource) == False
        assert self.systemStockageTagsError.targetId == 55

        source._componentName = 123
        assert self.systemStockageTagsError.set_target_from_folder(source) == False

        self.systemStockageTagsError.lock()
        assert self.systemStockageTagsError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageTagsError.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.systemStockageTagsError.tagAction == "removed"
        assert self.systemStockageTagsError.targetTag == "home"
        assert self.systemStockageTagsError.targetFolderPath == "data/new"
        assert self.systemStockageTagsError.targetFolderName == "new"
        assert self.systemStockageTagsError.targetFolderSize == 200
        assert self.systemStockageTagsError.targetFolderFileCount == 13
        assert self.systemStockageTagsError.targetStockageTotalMemory == 2000
        assert self.systemStockageTagsError.targetStockageAvailableMemory == 100
        assert self.systemStockageTagsError.targetStockageUsagePercentage == 95.5
        assert self.systemStockageTagsError.targetComponentName == "new component"
        assert self.systemStockageTagsError.targetComponentType == "soundCard"
        assert self.systemStockageTagsError.targetSystemId == 8
        assert self.systemStockageTagsError.targetId == 43
        assert self.systemStockageTagsError.targetClassUuid == "new-target-uuid"
        assert self.systemStockageTagsError.targetClassName == "NewTarget"
        assert self.systemStockageTagsError.targetClassId == 11
        assert self.systemStockageTagsError.targetClassCode == 257
        assert self.systemStockageTagsError.description == "updated"

        assert self.systemStockageTagsError.update({"unknownKey": 1}) == False
        assert self.systemStockageTagsError.update("not_a_dict") == False
        assert self.systemStockageTagsError.update({"readOnly": True}) == True
        assert self.systemStockageTagsError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageTagsError.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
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
        assert data["checksum"] == self.systemStockageTagsError.checksum
        assert "checksum" not in self.systemStockageTagsError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageTagsError(readOnly=False)
        assert target.from_dict(self.systemStockageTagsError.to_dict()) == True
        assert target == self.systemStockageTagsError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageTagsError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageTagsError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageTagsError)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.systemStockageTagsError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageTagsError.uuid == "restored-uuid"
        assert self.systemStockageTagsError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageTagsError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageTagsError.checksum
        assert self.systemStockageTagsError.restore_identity({}) == False
        assert self.systemStockageTagsError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageTagsError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageTagsError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageTagsError.clone()
            assert clone.uuid != self.systemStockageTagsError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageTagsError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageTagsError = self.build_systemStockageTagsError(readOnly=True)
        assert lockedSystemStockageTagsError.unlock() == True
        assert lockedSystemStockageTagsError.instanceVersion == 2
        assert lockedSystemStockageTagsError.unlock() == False
        assert lockedSystemStockageTagsError.instanceVersion == 2
