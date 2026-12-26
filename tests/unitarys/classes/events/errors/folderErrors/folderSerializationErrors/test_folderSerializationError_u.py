"""extra import"""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.folderSerializationError import *

class Test_folderSerializationError_u(unittest.TestCase):
    """
        testing class of the FolderSerializationError

            attribute:
                folderSerializationError: class to test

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
        self.folderSerializationError = FolderSerializationError(
            id=1,
            serializationFormat="json",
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
            eventType="folderSerializationError",
            event="folder serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderSerializationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderSerializationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderSerializationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderSerializationError, FolderSerializationError)
        assert isinstance(self.folderSerializationError, ClassSerializationError)
        assert isinstance(self.folderSerializationError, ClassSerializationEvent)
        assert isinstance(self.folderSerializationError, ClassError)
        assert isinstance(self.folderSerializationError, FolderError)
        assert isinstance(self.folderSerializationError, FolderEvent)
        assert isinstance(self.folderSerializationError, ClassEvent)
        assert isinstance(self.folderSerializationError, Error)
        assert isinstance(self.folderSerializationError, Event)
        assert isinstance(self.folderSerializationError, MainClass)
        assert isinstance(self.folderSerializationError, Exception)

        assert self.folderSerializationError.id == 1
        assert self.folderSerializationError.serializationFormat == "json"
        assert self.folderSerializationError.targetId == 42
        assert self.folderSerializationError.eventType == "folderSerializationError"
        assert self.folderSerializationError.event == "folder serialization error"
        assert self.folderSerializationError.eventCode == 500
        assert self.folderSerializationError.classType == "FolderSerializationError"
        assert self.folderSerializationError.className == "FolderSerializationError"
        assert self.folderSerializationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderSerializationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderSerializationError"
        assert defaultErr.event == "folder serialization error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderSerializationError"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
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
            FolderSerializationError(serializationFormat=123)
        with self.assertRaises(TypeError):
            FolderSerializationError(targetId="bad_int")
        with self.assertRaises(TypeError):
            FolderSerializationError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderSerializationError.to_dict()
        createdError = FolderSerializationError.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderSerializationError)
        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassSerializationEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "folderSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderSerializationError.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderSerializationError.to_json()
        createdError = FolderSerializationError.__init_from_json__(validJson)

        assert isinstance(createdError, FolderSerializationError)
        assert isinstance(createdError, FolderError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "folderSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderSerializationError.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderSerializationError.to_bytes()
        createdError = FolderSerializationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderSerializationError)
        assert isinstance(createdError, FolderError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "folderSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderSerializationError.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderSerializationError.set_target_from_folder, self.folderSerializationError.set_target_from_instance):
            self.folderSerializationError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderSerializationError.targetId == 55
            assert self.folderSerializationError.targetClassUuid == sourceFolder.uuid
            assert self.folderSerializationError.targetClassName == "CustomFolder"
            assert self.folderSerializationError.targetClassId == 12
            assert self.folderSerializationError.targetClassCode == 0x120
            assert self.folderSerializationError.targetFolderPath == sourceFolder.folderPath
            assert self.folderSerializationError.targetFolderName == sourceFolder.folderName
            assert self.folderSerializationError.targetFolderSize == sourceFolder.folderSize
            assert self.folderSerializationError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderSerializationError.targetId == 55
            assert self.folderSerializationError.targetFolderSize == sourceFolder.folderSize

        self.folderSerializationError.lock()
        assert self.folderSerializationError.set_target_from_folder(sourceFolder) == False
        assert self.folderSerializationError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderSerializationError.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderSerializationError.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderSerializationError.targetFolderPath == "data/updated"
        assert self.folderSerializationError.targetFolderName == "updated"
        assert self.folderSerializationError.targetFolderSize == 88
        assert self.folderSerializationError.targetFolderFileCount == 8
        assert self.folderSerializationError.targetId == 43
        assert self.folderSerializationError.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderSerializationError(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderSerializationError(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderSerializationError(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderSerializationError(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderSerializationError, attrName, new=badValue):
                assert self.folderSerializationError.check_attributes_conformity() == False
                assert self.folderSerializationError.to_dict() == {}
                assert str(self.folderSerializationError) == "class not conform"

        with patch.object(ClassSerializationError, 'check_attributes_conformity', return_value=False):
            assert self.folderSerializationError.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderSerializationError)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    def test_target_folder_refusals(self):
        data = self.folderSerializationError.to_dict()
        checksum = self.folderSerializationError.checksum

        assert self.folderSerializationError.update(False) == False
        assert self.folderSerializationError.update({"unknownOnly": 123}) == False
        assert self.folderSerializationError.from_dict(False) == False
        assert self.folderSerializationError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassSerializationError, 'from_dict', return_value=False):
            assert self.folderSerializationError.from_dict(data) == False

        with patch.object(ClassSerializationError, 'to_dict', return_value=False):
            assert self.folderSerializationError.to_dict() == {}

        assert self.folderSerializationError.checksum == checksum

        self.folderSerializationError.lock()
        checksum = self.folderSerializationError.checksum
        assert self.folderSerializationError.update({"targetFolderSize": 999}) == False
        assert self.folderSerializationError.from_dict(data) == False
        assert self.folderSerializationError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderSerializationError(
            serializationFormat="json_identity",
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
            eventType="folderSerializationError_identity",
            event="folder serialization error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderSerializationError_identity",
            description="instance of folder serialization error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderSerializationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all folder serialization error of the core_identity",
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
                FolderSerializationError.__init_from_dict__(instance.to_dict()),
                FolderSerializationError.__init_from_json__(instance.to_json()),
                FolderSerializationError.__init_from_bytes__(instance.to_bytes())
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
