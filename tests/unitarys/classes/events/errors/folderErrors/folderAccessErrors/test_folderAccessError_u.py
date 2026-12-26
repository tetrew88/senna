"""extra import"""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderAccessError import *

class Test_folderAccessError_u(unittest.TestCase):
    """
        testing class of the FolderAccessError

            attribute:
                folderAccessError: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderAccessError = FolderAccessError(
            id=1,
            accessorName="testAccessor",
            accessType="inspect",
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
            event="folder access error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderAccessError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderAccessError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderAccessErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderAccessError, FolderAccessError)
        assert isinstance(self.folderAccessError, ClassAccessError)
        assert isinstance(self.folderAccessError, ClassAccessEvent)
        assert isinstance(self.folderAccessError, ClassError)
        assert isinstance(self.folderAccessError, FolderError)
        assert isinstance(self.folderAccessError, FolderEvent)
        assert isinstance(self.folderAccessError, ClassEvent)
        assert isinstance(self.folderAccessError, Error)
        assert isinstance(self.folderAccessError, Event)
        assert isinstance(self.folderAccessError, MainClass)
        assert isinstance(self.folderAccessError, Exception)

        assert self.folderAccessError.id == 1
        assert self.folderAccessError.accessorName == "testAccessor"
        assert self.folderAccessError.accessType == "inspect"
        assert self.folderAccessError.targetId == 42
        assert self.folderAccessError.eventType == "folderAccessError"
        assert self.folderAccessError.event == "folder access error"
        assert self.folderAccessError.eventCode == 403
        assert self.folderAccessError.classType == "FolderAccessError"
        assert self.folderAccessError.className == "FolderAccessError"
        assert self.folderAccessError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderAccessError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "list"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderAccessError"
        assert defaultErr.event == "folder access error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderAccessError"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(FolderError):
            raise defaultErr
        with self.assertRaises(FolderEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FolderAccessError(accessorName=123)
        with self.assertRaises(TypeError):
            FolderAccessError(accessType=123)
        with self.assertRaises(TypeError):
            FolderAccessError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderAccessError.to_dict()
        createdError = FolderAccessError.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderAccessError)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassAccessEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderAccessError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderAccessError.to_json()
        createdError = FolderAccessError.__init_from_json__(validJson)

        assert isinstance(createdError, FolderAccessError)
        assert isinstance(createdError, FolderError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderAccessError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderAccessError.to_bytes()
        createdError = FolderAccessError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderAccessError)
        assert isinstance(createdError, FolderError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderAccessError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderAccessError.set_target_from_folder, self.folderAccessError.set_target_from_instance):
            self.folderAccessError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderAccessError.targetId == 55
            assert self.folderAccessError.targetClassUuid == sourceFolder.uuid
            assert self.folderAccessError.targetClassName == "CustomFolder"
            assert self.folderAccessError.targetClassId == 12
            assert self.folderAccessError.targetClassCode == 0x120
            assert self.folderAccessError.targetFolderPath == sourceFolder.folderPath
            assert self.folderAccessError.targetFolderName == sourceFolder.folderName
            assert self.folderAccessError.targetFolderSize == sourceFolder.folderSize
            assert self.folderAccessError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderAccessError.targetId == 55
            assert self.folderAccessError.targetFolderSize == sourceFolder.folderSize

        self.folderAccessError.lock()
        assert self.folderAccessError.set_target_from_folder(sourceFolder) == False
        assert self.folderAccessError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderAccessError.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderAccessError.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderAccessError.targetFolderPath == "data/updated"
        assert self.folderAccessError.targetFolderName == "updated"
        assert self.folderAccessError.targetFolderSize == 88
        assert self.folderAccessError.targetFolderFileCount == 8
        assert self.folderAccessError.targetId == 43
        assert self.folderAccessError.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderAccessError(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderAccessError(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderAccessError(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderAccessError(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderAccessError, attrName, new=badValue):
                assert self.folderAccessError.check_attributes_conformity() == False
                assert self.folderAccessError.to_dict() == {}
                assert str(self.folderAccessError) == "class not conform"

        with patch.object(ClassAccessError, 'check_attributes_conformity', return_value=False):
            assert self.folderAccessError.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderAccessError)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    def test_target_folder_refusals(self):
        data = self.folderAccessError.to_dict()
        checksum = self.folderAccessError.checksum

        assert self.folderAccessError.update(False) == False
        assert self.folderAccessError.update({"unknownOnly": 123}) == False
        assert self.folderAccessError.from_dict(False) == False
        assert self.folderAccessError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassAccessError, 'from_dict', return_value=False):
            assert self.folderAccessError.from_dict(data) == False

        with patch.object(ClassAccessError, 'to_dict', return_value=False):
            assert self.folderAccessError.to_dict() == {}

        assert self.folderAccessError.checksum == checksum

        self.folderAccessError.lock()
        checksum = self.folderAccessError.checksum
        assert self.folderAccessError.update({"targetFolderSize": 999}) == False
        assert self.folderAccessError.from_dict(data) == False
        assert self.folderAccessError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderAccessError(
            accessorName="_identity",
            accessType="read_identity",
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
            event="folder access error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderAccessError_identity",
            description="instance of folder access error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderAccessError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all folder access error of the core_identity",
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
                FolderAccessError.__init_from_dict__(instance.to_dict()),
                FolderAccessError.__init_from_json__(instance.to_json()),
                FolderAccessError.__init_from_bytes__(instance.to_bytes())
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
