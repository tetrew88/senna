"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileSerializationErrors.fileSerializationError import *

class Test_fileSerializationError_u(unittest.TestCase):
    """
        testing class of the FileSerializationError

            attribute:
                fileSerializationError: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileSerializationError = FileSerializationError(
            id=1,
            serializationFormat="json",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileSerializationError",
            event="file serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileSerializationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileSerializationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileSerializationError, FileSerializationError)
        assert isinstance(self.fileSerializationError, ClassSerializationError)
        assert isinstance(self.fileSerializationError, ClassSerializationEvent)
        assert isinstance(self.fileSerializationError, ClassError)
        assert isinstance(self.fileSerializationError, FileError)
        assert isinstance(self.fileSerializationError, FileEvent)
        assert isinstance(self.fileSerializationError, ClassEvent)
        assert isinstance(self.fileSerializationError, Error)
        assert isinstance(self.fileSerializationError, Event)
        assert isinstance(self.fileSerializationError, MainClass)
        assert isinstance(self.fileSerializationError, Exception)

        assert self.fileSerializationError.id == 1
        assert self.fileSerializationError.serializationFormat == "json"
        assert self.fileSerializationError.targetId == 42
        assert self.fileSerializationError.eventType == "fileSerializationError"
        assert self.fileSerializationError.event == "file serialization error"
        assert self.fileSerializationError.eventCode == 500
        assert self.fileSerializationError.classType == "FileSerializationError"
        assert self.fileSerializationError.className == "FileSerializationError"
        assert self.fileSerializationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileSerializationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileSerializationError"
        assert defaultErr.event == "file serialization error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FileSerializationError"
        assert defaultErr.isConform == True

        with self.assertRaises(FileSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(FileError):
            raise defaultErr
        with self.assertRaises(FileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FileSerializationError(serializationFormat=123)
        with self.assertRaises(TypeError):
            FileSerializationError(targetId="bad_int")
        with self.assertRaises(TypeError):
            FileSerializationError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileSerializationError.to_dict()
        createdError = FileSerializationError.__init_from_dict__(validDict)

        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassSerializationEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "fileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileSerializationError.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileSerializationError.to_json()
        createdError = FileSerializationError.__init_from_json__(validJson)

        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, FileError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "fileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileSerializationError.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileSerializationError.to_bytes()
        createdError = FileSerializationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, FileError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "fileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileSerializationError.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileSerializationError.set_target_from_file, self.fileSerializationError.set_target_from_instance):
            self.fileSerializationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileSerializationError.targetId == 55
            assert self.fileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.fileSerializationError.targetClassName == "CustomFile"
            assert self.fileSerializationError.targetClassId == 12
            assert self.fileSerializationError.targetClassCode == 0x120
            assert self.fileSerializationError.targetFilePath == sourceFile.filePath
            assert self.fileSerializationError.targetFileName == sourceFile.fileName
            assert self.fileSerializationError.targetFileSize == sourceFile.fileSize
            assert self.fileSerializationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileSerializationError.targetId == 55
            assert self.fileSerializationError.targetFileSize == sourceFile.fileSize

        self.fileSerializationError.lock()
        assert self.fileSerializationError.set_target_from_file(sourceFile) == False
        assert self.fileSerializationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileSerializationError.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileSerializationError.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileSerializationError.targetFilePath == "data/updated.txt"
        assert self.fileSerializationError.targetFileName == "updated.txt"
        assert self.fileSerializationError.targetFileSize == 88
        assert self.fileSerializationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileSerializationError.targetId == 43
        assert self.fileSerializationError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileSerializationError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileSerializationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileSerializationError(targetFileName=123)
        with self.assertRaises(TypeError):
            FileSerializationError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileSerializationError, attrName, new=badValue):
                assert self.fileSerializationError.check_attributes_conformity() == False
                assert self.fileSerializationError.to_dict() == {}
                assert str(self.fileSerializationError) == "class not conform"

        with patch.object(ClassSerializationError, 'check_attributes_conformity', return_value=False):
            assert self.fileSerializationError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileSerializationError)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.fileSerializationError.to_dict()
        checksum = self.fileSerializationError.checksum

        assert self.fileSerializationError.update(False) == False
        assert self.fileSerializationError.update({"unknownOnly": 123}) == False
        assert self.fileSerializationError.from_dict(False) == False
        assert self.fileSerializationError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassSerializationError, 'from_dict', return_value=False):
            assert self.fileSerializationError.from_dict(data) == False

        with patch.object(ClassSerializationError, 'to_dict', return_value=False):
            assert self.fileSerializationError.to_dict() == {}

        assert self.fileSerializationError.checksum == checksum

        self.fileSerializationError.lock()
        checksum = self.fileSerializationError.checksum
        assert self.fileSerializationError.update({"targetFileSize": 999}) == False
        assert self.fileSerializationError.from_dict(data) == False
        assert self.fileSerializationError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileSerializationError(
            serializationFormat="json_identity",
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileSerializationError_identity",
            event="file serialization error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileSerializationError_identity",
            description="instance of file serialization error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all file serialization error of the core_identity",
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
                FileSerializationError.__init_from_dict__(instance.to_dict()),
                FileSerializationError.__init_from_json__(instance.to_json()),
                FileSerializationError.__init_from_bytes__(instance.to_bytes())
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
