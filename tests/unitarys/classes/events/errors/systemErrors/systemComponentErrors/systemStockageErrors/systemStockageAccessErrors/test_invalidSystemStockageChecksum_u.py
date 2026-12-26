"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.invalidSystemStockageChecksum import *

class Test_invalidSystemStockageChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidSystemStockageChecksum

            attribute:
                invalidSystemStockageChecksum: class to test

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
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_invalidSystemStockageChecksum(self, readOnly: bool = False):
        return InvalidSystemStockageChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
            accessorName="test user",
            accessType="read",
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
            eventType="invalidSystemStockageChecksum",
            event="invalid system stockage checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidSystemStockageChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidSystemStockageChecksum",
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
            self.invalidSystemStockageChecksum = self.build_invalidSystemStockageChecksum()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.invalidSystemStockageChecksum, InvalidSystemStockageChecksum)
        assert isinstance(self.invalidSystemStockageChecksum, SystemStockageAccessError)
        assert isinstance(self.invalidSystemStockageChecksum, SystemStockageError)
        assert isinstance(self.invalidSystemStockageChecksum, SystemStockageEvent)
        assert isinstance(self.invalidSystemStockageChecksum, InvalidFolderChecksum)
        assert isinstance(self.invalidSystemStockageChecksum, FolderAccessError)
        assert isinstance(self.invalidSystemStockageChecksum, FolderError)
        assert isinstance(self.invalidSystemStockageChecksum, FolderEvent)
        assert isinstance(self.invalidSystemStockageChecksum, InvalidSystemComponentChecksum)
        assert isinstance(self.invalidSystemStockageChecksum, SystemComponentAccessError)
        assert isinstance(self.invalidSystemStockageChecksum, SystemComponentError)
        assert isinstance(self.invalidSystemStockageChecksum, SystemComponentEvent)
        assert isinstance(self.invalidSystemStockageChecksum, ClassAccessError)
        assert isinstance(self.invalidSystemStockageChecksum, ClassAccessEvent)
        assert isinstance(self.invalidSystemStockageChecksum, ClassError)
        assert isinstance(self.invalidSystemStockageChecksum, ClassEvent)
        assert isinstance(self.invalidSystemStockageChecksum, Error)
        assert isinstance(self.invalidSystemStockageChecksum, Event)
        assert isinstance(self.invalidSystemStockageChecksum, MainClass)
        assert isinstance(self.invalidSystemStockageChecksum, Exception)

        assert self.invalidSystemStockageChecksum.id == 1
        assert self.invalidSystemStockageChecksum.expectedChecksum == "aaaaaaaa"
        assert self.invalidSystemStockageChecksum.actualChecksum == "bbbbbbbb"
        assert self.invalidSystemStockageChecksum.accessorName == "test user"
        assert self.invalidSystemStockageChecksum.accessType == "read"
        assert self.invalidSystemStockageChecksum.targetFolderPath == "data/disk"
        assert self.invalidSystemStockageChecksum.targetFolderName == "disk"
        assert self.invalidSystemStockageChecksum.targetFolderSize == 100
        assert self.invalidSystemStockageChecksum.targetFolderFileCount == 12
        assert self.invalidSystemStockageChecksum.targetStockageTotalMemory == 1000
        assert self.invalidSystemStockageChecksum.targetStockageAvailableMemory == 750
        assert self.invalidSystemStockageChecksum.targetStockageUsagePercentage == 25.0
        assert self.invalidSystemStockageChecksum.targetComponentName == "test component"
        assert self.invalidSystemStockageChecksum.targetComponentType == "graphicCard"
        assert self.invalidSystemStockageChecksum.targetSystemId == 7
        assert self.invalidSystemStockageChecksum.targetId == 42
        assert self.invalidSystemStockageChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.invalidSystemStockageChecksum.targetClassName == "TestTarget"
        assert self.invalidSystemStockageChecksum.targetClassId == 10
        assert self.invalidSystemStockageChecksum.targetClassCode == 256
        assert self.invalidSystemStockageChecksum.eventType == "invalidSystemStockageChecksum"
        assert self.invalidSystemStockageChecksum.event == "invalid system stockage checksum"
        assert self.invalidSystemStockageChecksum.classType == "InvalidSystemStockageChecksum"
        assert self.invalidSystemStockageChecksum.className == "InvalidSystemStockageChecksum"
        assert self.invalidSystemStockageChecksum.isConform == True

    def test_creation(self):
        defaultInvalidSystemStockageChecksum = InvalidSystemStockageChecksum()
        assert defaultInvalidSystemStockageChecksum.id == 0
        assert defaultInvalidSystemStockageChecksum.readOnly == True
        assert defaultInvalidSystemStockageChecksum.expectedChecksum == ""
        assert defaultInvalidSystemStockageChecksum.actualChecksum == ""
        assert defaultInvalidSystemStockageChecksum.accessorName == ""
        assert defaultInvalidSystemStockageChecksum.accessType == "verify"
        assert defaultInvalidSystemStockageChecksum.targetFolderPath == ""
        assert defaultInvalidSystemStockageChecksum.targetFolderName == ""
        assert defaultInvalidSystemStockageChecksum.targetFolderSize == -1
        assert defaultInvalidSystemStockageChecksum.targetFolderFileCount == -1
        assert defaultInvalidSystemStockageChecksum.targetStockageTotalMemory == -1
        assert defaultInvalidSystemStockageChecksum.targetStockageAvailableMemory == -1
        assert defaultInvalidSystemStockageChecksum.targetStockageUsagePercentage == -1.0
        assert defaultInvalidSystemStockageChecksum.targetComponentName == ""
        assert defaultInvalidSystemStockageChecksum.targetComponentType == ""
        assert defaultInvalidSystemStockageChecksum.targetSystemId == 0
        assert defaultInvalidSystemStockageChecksum.targetId == 0
        assert defaultInvalidSystemStockageChecksum.targetClassUuid == ""
        assert defaultInvalidSystemStockageChecksum.targetClassName == ""
        assert defaultInvalidSystemStockageChecksum.targetClassId == 0
        assert defaultInvalidSystemStockageChecksum.targetClassCode == 0
        assert defaultInvalidSystemStockageChecksum.eventType == "systemStockageAccessError"
        assert defaultInvalidSystemStockageChecksum.event == "invalid system stockage checksum"
        assert defaultInvalidSystemStockageChecksum.eventCode == 422
        assert defaultInvalidSystemStockageChecksum.eventLevel == 3
        assert defaultInvalidSystemStockageChecksum.classType == "InvalidSystemStockageChecksum"
        assert defaultInvalidSystemStockageChecksum.className == "InvalidSystemStockageChecksum"
        assert defaultInvalidSystemStockageChecksum.isConform == True

        with self.assertRaises(InvalidSystemStockageChecksum):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(SystemStockageAccessError):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(SystemStockageError):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(SystemStockageEvent):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(InvalidFolderChecksum):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(FolderAccessError):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(FolderError):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(FolderEvent):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(InvalidSystemComponentChecksum):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(ClassError):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(ClassEvent):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(Error):
            raise defaultInvalidSystemStockageChecksum
        with self.assertRaises(Event):
            raise defaultInvalidSystemStockageChecksum

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
            ("accessorName", 123),
            ("accessType", 123),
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
                InvalidSystemStockageChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.invalidSystemStockageChecksum.to_dict()
        createdInvalidSystemStockageChecksum = InvalidSystemStockageChecksum.__init_from_dict__(validDict)
        assert isinstance(createdInvalidSystemStockageChecksum, InvalidSystemStockageChecksum)
        assert createdInvalidSystemStockageChecksum == self.invalidSystemStockageChecksum
        assert createdInvalidSystemStockageChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            InvalidSystemStockageChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidSystemStockageChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdInvalidSystemStockageChecksum = InvalidSystemStockageChecksum.__init_from_json__(self.invalidSystemStockageChecksum.to_json())
        assert isinstance(createdInvalidSystemStockageChecksum, InvalidSystemStockageChecksum)
        assert createdInvalidSystemStockageChecksum == self.invalidSystemStockageChecksum

        with self.assertRaises(TypeError):
            InvalidSystemStockageChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidSystemStockageChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdInvalidSystemStockageChecksum = InvalidSystemStockageChecksum.__init_from_bytes__(self.invalidSystemStockageChecksum.to_bytes())
        assert isinstance(createdInvalidSystemStockageChecksum, InvalidSystemStockageChecksum)
        assert createdInvalidSystemStockageChecksum == self.invalidSystemStockageChecksum

        with self.assertRaises(TypeError):
            InvalidSystemStockageChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidSystemStockageChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("expectedChecksum", "cccccccc", 123),
            ("actualChecksum", "dddddddd", 123),
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.invalidSystemStockageChecksum, attributeName, newValue)
            assert getattr(self.invalidSystemStockageChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidSystemStockageChecksum, attributeName, badValue)
            assert getattr(self.invalidSystemStockageChecksum, attributeName) == newValue

            self.invalidSystemStockageChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.invalidSystemStockageChecksum, attributeName, newValue)
            self.invalidSystemStockageChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.invalidSystemStockageChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.invalidSystemStockageChecksum, attributeName)
            setattr(self.invalidSystemStockageChecksum, f"_{attributeName}", badValue)
            assert getattr(self.invalidSystemStockageChecksum, f"check_{attributeName}_conformity")() == False
            assert self.invalidSystemStockageChecksum.check_attributes_conformity() == False
            assert self.invalidSystemStockageChecksum.isConform == False
            assert str(self.invalidSystemStockageChecksum) == NOT_CONFORM_TEXT

            setattr(self.invalidSystemStockageChecksum, f"_{attributeName}", value)
            assert getattr(self.invalidSystemStockageChecksum, f"check_{attributeName}_conformity")() == True
            assert self.invalidSystemStockageChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.invalidSystemStockageChecksum.set_target_from_instance(source) == True
        assert self.invalidSystemStockageChecksum.targetId == 55
        assert self.invalidSystemStockageChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemStockageChecksum.targetClassName == source.className
        assert self.invalidSystemStockageChecksum.targetClassId == 12
        assert self.invalidSystemStockageChecksum.targetClassCode == 0x120
        assert self.invalidSystemStockageChecksum.targetComponentName == source.componentName
        assert self.invalidSystemStockageChecksum.targetComponentType == source.componentType
        assert self.invalidSystemStockageChecksum.targetSystemId == source.systemId
        assert self.invalidSystemStockageChecksum.targetFolderPath == source.folderPath
        assert self.invalidSystemStockageChecksum.targetFolderName == source.folderName
        assert self.invalidSystemStockageChecksum.targetFolderSize == source.folderSize
        assert self.invalidSystemStockageChecksum.targetFolderFileCount == source.folderFileCount
        assert self.invalidSystemStockageChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.invalidSystemStockageChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.invalidSystemStockageChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.invalidSystemStockageChecksum.set_target_from_instance(badSource) == False
        assert self.invalidSystemStockageChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidSystemStockageChecksum.set_target_from_instance(source) == False

        self.invalidSystemStockageChecksum.lock()
        assert self.invalidSystemStockageChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.invalidSystemStockageChecksum.set_target_from_component(source) == True
        assert self.invalidSystemStockageChecksum.targetId == 55
        assert self.invalidSystemStockageChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemStockageChecksum.targetClassName == source.className
        assert self.invalidSystemStockageChecksum.targetClassId == 12
        assert self.invalidSystemStockageChecksum.targetClassCode == 0x120
        assert self.invalidSystemStockageChecksum.targetComponentName == source.componentName
        assert self.invalidSystemStockageChecksum.targetComponentType == source.componentType
        assert self.invalidSystemStockageChecksum.targetSystemId == source.systemId
        assert self.invalidSystemStockageChecksum.targetFolderPath == source.folderPath
        assert self.invalidSystemStockageChecksum.targetFolderName == source.folderName
        assert self.invalidSystemStockageChecksum.targetFolderSize == source.folderSize
        assert self.invalidSystemStockageChecksum.targetFolderFileCount == source.folderFileCount
        assert self.invalidSystemStockageChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.invalidSystemStockageChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.invalidSystemStockageChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.invalidSystemStockageChecksum.set_target_from_component(badSource) == False
        assert self.invalidSystemStockageChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidSystemStockageChecksum.set_target_from_component(source) == False

        self.invalidSystemStockageChecksum.lock()
        assert self.invalidSystemStockageChecksum.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.invalidSystemStockageChecksum.set_target_from_folder(source) == True
        assert self.invalidSystemStockageChecksum.targetId == 55
        assert self.invalidSystemStockageChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemStockageChecksum.targetClassName == source.className
        assert self.invalidSystemStockageChecksum.targetClassId == 12
        assert self.invalidSystemStockageChecksum.targetClassCode == 0x120
        assert self.invalidSystemStockageChecksum.targetComponentName == source.componentName
        assert self.invalidSystemStockageChecksum.targetComponentType == source.componentType
        assert self.invalidSystemStockageChecksum.targetSystemId == source.systemId
        assert self.invalidSystemStockageChecksum.targetFolderPath == source.folderPath
        assert self.invalidSystemStockageChecksum.targetFolderName == source.folderName
        assert self.invalidSystemStockageChecksum.targetFolderSize == source.folderSize
        assert self.invalidSystemStockageChecksum.targetFolderFileCount == source.folderFileCount
        assert self.invalidSystemStockageChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.invalidSystemStockageChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.invalidSystemStockageChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.invalidSystemStockageChecksum.set_target_from_folder(badSource) == False
        assert self.invalidSystemStockageChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidSystemStockageChecksum.set_target_from_folder(source) == False

        self.invalidSystemStockageChecksum.lock()
        assert self.invalidSystemStockageChecksum.set_target_from_folder(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.invalidSystemStockageChecksum.verify_instance_checksum(source, "bad checksum") == True
        assert self.invalidSystemStockageChecksum.expectedChecksum == "bad checksum"
        assert self.invalidSystemStockageChecksum.actualChecksum == source.checksum
        assert self.invalidSystemStockageChecksum.targetId == 55

        # good checksum: there is no error to fill
        assert self.invalidSystemStockageChecksum.verify_instance_checksum(source, source.checksum) == False
        assert self.invalidSystemStockageChecksum.verify_instance_checksum(source, 123) == False
        assert self.invalidSystemStockageChecksum.verify_instance_checksum(Folder(), "bad checksum") == False

        source._componentName = 123
        assert self.invalidSystemStockageChecksum.verify_instance_checksum(source, "bad checksum") == False

        self.invalidSystemStockageChecksum.lock()
        assert self.invalidSystemStockageChecksum.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.invalidSystemStockageChecksum.update({
            "expectedChecksum": "cccccccc",
            "actualChecksum": "dddddddd",
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.invalidSystemStockageChecksum.expectedChecksum == "cccccccc"
        assert self.invalidSystemStockageChecksum.actualChecksum == "dddddddd"
        assert self.invalidSystemStockageChecksum.accessorName == "new user"
        assert self.invalidSystemStockageChecksum.accessType == "write"
        assert self.invalidSystemStockageChecksum.targetFolderPath == "data/new"
        assert self.invalidSystemStockageChecksum.targetFolderName == "new"
        assert self.invalidSystemStockageChecksum.targetFolderSize == 200
        assert self.invalidSystemStockageChecksum.targetFolderFileCount == 13
        assert self.invalidSystemStockageChecksum.targetStockageTotalMemory == 2000
        assert self.invalidSystemStockageChecksum.targetStockageAvailableMemory == 100
        assert self.invalidSystemStockageChecksum.targetStockageUsagePercentage == 95.5
        assert self.invalidSystemStockageChecksum.targetComponentName == "new component"
        assert self.invalidSystemStockageChecksum.targetComponentType == "soundCard"
        assert self.invalidSystemStockageChecksum.targetSystemId == 8
        assert self.invalidSystemStockageChecksum.targetId == 43
        assert self.invalidSystemStockageChecksum.targetClassUuid == "new-target-uuid"
        assert self.invalidSystemStockageChecksum.targetClassName == "NewTarget"
        assert self.invalidSystemStockageChecksum.targetClassId == 11
        assert self.invalidSystemStockageChecksum.targetClassCode == 257
        assert self.invalidSystemStockageChecksum.description == "updated"

        assert self.invalidSystemStockageChecksum.update({"unknownKey": 1}) == False
        assert self.invalidSystemStockageChecksum.update("not_a_dict") == False
        assert self.invalidSystemStockageChecksum.update({"readOnly": True}) == True
        assert self.invalidSystemStockageChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.invalidSystemStockageChecksum.to_dict()
        assert data["expectedChecksum"] == "aaaaaaaa"
        assert data["actualChecksum"] == "bbbbbbbb"
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.invalidSystemStockageChecksum.checksum
        assert "checksum" not in self.invalidSystemStockageChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = InvalidSystemStockageChecksum(readOnly=False)
        assert target.from_dict(self.invalidSystemStockageChecksum.to_dict()) == True
        assert target == self.invalidSystemStockageChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.invalidSystemStockageChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.invalidSystemStockageChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.invalidSystemStockageChecksum)
        assert "expectedChecksum: aaaaaaaa" in text
        assert "actualChecksum: bbbbbbbb" in text
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.invalidSystemStockageChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.invalidSystemStockageChecksum.uuid == "restored-uuid"
        assert self.invalidSystemStockageChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.invalidSystemStockageChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.invalidSystemStockageChecksum.checksum
        assert self.invalidSystemStockageChecksum.restore_identity({}) == False
        assert self.invalidSystemStockageChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.invalidSystemStockageChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.invalidSystemStockageChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.invalidSystemStockageChecksum.clone()
            assert clone.uuid != self.invalidSystemStockageChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.invalidSystemStockageChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedInvalidSystemStockageChecksum = self.build_invalidSystemStockageChecksum(readOnly=True)
        assert lockedInvalidSystemStockageChecksum.unlock() == True
        assert lockedInvalidSystemStockageChecksum.instanceVersion == 2
        assert lockedInvalidSystemStockageChecksum.unlock() == False
        assert lockedInvalidSystemStockageChecksum.instanceVersion == 2
