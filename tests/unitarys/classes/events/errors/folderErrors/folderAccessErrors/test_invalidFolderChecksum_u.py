"""extra import"""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.invalidFolderChecksum import *

class Test_invalidFolderChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidFolderChecksum

            attribute:
                invalidFolderChecksum: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_expectedChecksum_conformity
                        check_actualChecksum_conformity
                        check_attributes_conformity
                    verify methods:
                        verify_instance_checksum
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.invalidFolderChecksum = InvalidFolderChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderAccessError",
            event="invalid folder checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidFolderChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidFolderChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["invalidFolderChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidFolderChecksum, InvalidFolderChecksum)
        assert isinstance(self.invalidFolderChecksum, FolderAccessError)
        assert isinstance(self.invalidFolderChecksum, ClassAccessError)
        assert isinstance(self.invalidFolderChecksum, ClassAccessEvent)
        assert isinstance(self.invalidFolderChecksum, ClassError)
        assert isinstance(self.invalidFolderChecksum, FolderError)
        assert isinstance(self.invalidFolderChecksum, FolderEvent)
        assert isinstance(self.invalidFolderChecksum, ClassEvent)
        assert isinstance(self.invalidFolderChecksum, Error)
        assert isinstance(self.invalidFolderChecksum, Event)
        assert isinstance(self.invalidFolderChecksum, MainClass)
        assert isinstance(self.invalidFolderChecksum, Exception)

        assert self.invalidFolderChecksum.expectedChecksum == "a" * 64
        assert self.invalidFolderChecksum.actualChecksum == "b" * 64
        assert self.invalidFolderChecksum.accessType == "verify"
        assert self.invalidFolderChecksum.eventType == "folderAccessError"
        assert self.invalidFolderChecksum.eventCode == 422
        assert self.invalidFolderChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidFolderChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "folderAccessError"
        assert defaultErr.event == "invalid folder checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidFolderChecksum):
            raise defaultErr
        with self.assertRaises(FolderAccessError):
            raise defaultErr
        with self.assertRaises(FolderError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidFolderChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidFolderChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidFolderChecksum.expectedChecksum = "c" * 64
        assert self.invalidFolderChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidFolderChecksum.expectedChecksum = 123

        self.invalidFolderChecksum.actualChecksum = "d" * 64
        assert self.invalidFolderChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidFolderChecksum.actualChecksum = 123

        self.invalidFolderChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidFolderChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidFolderChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidFolderChecksum.to_dict()
        createdError = InvalidFolderChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidFolderChecksum)
        assert isinstance(createdError, FolderAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidFolderChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidFolderChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidFolderChecksum.__init_from_json__(self.invalidFolderChecksum.to_json())
        assert isinstance(createdError, InvalidFolderChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidFolderChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidFolderChecksum.__init_from_bytes__(self.invalidFolderChecksum.to_bytes())
        assert isinstance(createdError, InvalidFolderChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidFolderChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidFolderChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidFolderChecksum.check_actualChecksum_conformity() == True
        assert self.invalidFolderChecksum.check_attributes_conformity() == True

        target = Folder(id=99, className="SensorFolder", classId=10, classCode=0x100)
        assert self.invalidFolderChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidFolderChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidFolderChecksum.targetId == 99
        assert self.invalidFolderChecksum.expectedChecksum == "f" * 64
        assert self.invalidFolderChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidFolderChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidFolderChecksum.expectedChecksum == "1" * 64
        assert self.invalidFolderChecksum.actualChecksum == "2" * 64

        assert self.invalidFolderChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidFolderChecksum.subEvent == "parentUpdated"

        exported = self.invalidFolderChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidFolderChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidFolderChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidFolderChecksum)
        self.invalidFolderChecksum._expectedChecksum = 123
        assert str(self.invalidFolderChecksum) == "class not conform"


    """target folder tests"""
    def test_set_target_from_folder(self):
        sourceFolder = Folder(
            id=55,
            className="CustomFolder",
            classId=12,
            classCode=0x120,
            folderPath=str(Path(__file__).parent),
            includeContent=True
        )
        assert sourceFolder.folderExists == True

        for setTarget in (self.invalidFolderChecksum.set_target_from_folder, self.invalidFolderChecksum.set_target_from_instance):
            self.invalidFolderChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.invalidFolderChecksum.targetId == 55
            assert self.invalidFolderChecksum.targetClassUuid == sourceFolder.uuid
            assert self.invalidFolderChecksum.targetClassName == "CustomFolder"
            assert self.invalidFolderChecksum.targetClassId == 12
            assert self.invalidFolderChecksum.targetClassCode == 0x120
            assert self.invalidFolderChecksum.targetFolderPath == sourceFolder.folderPath
            assert self.invalidFolderChecksum.targetFolderName == sourceFolder.folderName
            assert self.invalidFolderChecksum.targetFolderSize == sourceFolder.folderSize
            assert self.invalidFolderChecksum.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.invalidFolderChecksum.targetId == 55
            assert self.invalidFolderChecksum.targetFolderSize == sourceFolder.folderSize

        self.invalidFolderChecksum.lock()
        assert self.invalidFolderChecksum.set_target_from_folder(sourceFolder) == False
        assert self.invalidFolderChecksum.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.invalidFolderChecksum.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = InvalidFolderChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.invalidFolderChecksum.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidFolderChecksum.targetFolderPath == "data/updated"
        assert self.invalidFolderChecksum.targetFolderName == "updated"
        assert self.invalidFolderChecksum.targetFolderSize == 88
        assert self.invalidFolderChecksum.targetFolderFileCount == 8
        assert self.invalidFolderChecksum.targetId == 43
        assert self.invalidFolderChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(FolderAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidFolderChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidFolderChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidFolderChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidFolderChecksum.check_attributes_conformity() == False
                assert self.invalidFolderChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidFolderChecksum.to_dict()
        checksum = self.invalidFolderChecksum.checksum

        assert self.invalidFolderChecksum.update(False) == False
        assert self.invalidFolderChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidFolderChecksum.from_dict(False) == False

        with patch.object(FolderAccessError, 'from_dict', return_value=False):
            assert self.invalidFolderChecksum.from_dict(data) == False

        with patch.object(FolderAccessError, 'to_dict', return_value=False):
            assert self.invalidFolderChecksum.to_dict() == {}

        assert self.invalidFolderChecksum.checksum == checksum

        self.invalidFolderChecksum.lock()
        checksum = self.invalidFolderChecksum.checksum
        assert self.invalidFolderChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidFolderChecksum.from_dict(data) == False
        assert self.invalidFolderChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = Folder(id=99, className="SensorFolder", classId=10, classCode=0x100)
        checksum = self.invalidFolderChecksum.checksum

        assert self.invalidFolderChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidFolderChecksum.verify_instance_checksum("not_a_folder", "0" * 64) == False
        assert self.invalidFolderChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidFolderChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidFolderChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidFolderChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidFolderChecksum.checksum == checksum

        self.invalidFolderChecksum.lock()
        assert self.invalidFolderChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidFolderChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderAccessError_identity",
            event="invalid folder checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFolderChecksum_identity",
            description="instance of invalid folder checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFolderChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid folder checksum error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                InvalidFolderChecksum.__init_from_dict__(instance.to_dict()),
                InvalidFolderChecksum.__init_from_json__(instance.to_json()),
                InvalidFolderChecksum.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
