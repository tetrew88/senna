"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileExtension import *

class Test_failedGetBytesFileExtension_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesFileExtension

            attribute:
                failedGetBytesFileExtension: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedGetBytesFileExtension = FailedGetBytesFileExtension(
            id=1,
            accessorName="testAccessor",
            accessType="get",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileInformationError",
            event="failed get bytes file extension",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesFileExtension",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesFileExtension",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileExtensionTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetBytesFileExtension, FailedGetBytesFileExtension)
        assert isinstance(self.failedGetBytesFileExtension, FileInformationError)
        assert isinstance(self.failedGetBytesFileExtension, FileAccessError)
        assert isinstance(self.failedGetBytesFileExtension, ClassAccessError)
        assert isinstance(self.failedGetBytesFileExtension, ClassAccessEvent)
        assert isinstance(self.failedGetBytesFileExtension, ClassError)
        assert isinstance(self.failedGetBytesFileExtension, BytesFileError)
        assert isinstance(self.failedGetBytesFileExtension, BytesFileEvent)
        assert isinstance(self.failedGetBytesFileExtension, ClassEvent)
        assert isinstance(self.failedGetBytesFileExtension, Error)
        assert isinstance(self.failedGetBytesFileExtension, Event)
        assert isinstance(self.failedGetBytesFileExtension, MainClass)
        assert isinstance(self.failedGetBytesFileExtension, Exception)

        assert self.failedGetBytesFileExtension.id == 1
        assert self.failedGetBytesFileExtension.accessorName == "testAccessor"
        assert self.failedGetBytesFileExtension.accessType == "get"
        assert self.failedGetBytesFileExtension.targetId == 42
        assert self.failedGetBytesFileExtension.eventType == "bytesFileInformationError"
        assert self.failedGetBytesFileExtension.event == "failed get bytes file extension"
        assert self.failedGetBytesFileExtension.eventCode == 500
        assert self.failedGetBytesFileExtension.classType == "FailedGetBytesFileExtension"
        assert self.failedGetBytesFileExtension.className == "FailedGetBytesFileExtension"
        assert self.failedGetBytesFileExtension.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesFileExtension(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileInformationError"
        assert defaultErr.event == "failed get bytes file extension"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesFileExtension"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesFileExtension):
            raise defaultErr
        with self.assertRaises(FileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(BytesFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesFileExtension.to_dict()
        createdError = FailedGetBytesFileExtension.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesFileExtension)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileExtension.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesFileExtension.to_json()
        createdError = FailedGetBytesFileExtension.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesFileExtension)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileExtension.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesFileExtension.to_bytes()
        createdError = FailedGetBytesFileExtension.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesFileExtension)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileExtension.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedGetBytesFileExtension.set_target_from_file, self.failedGetBytesFileExtension.set_target_from_instance):
            self.failedGetBytesFileExtension.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesFileExtension.targetId == 55
            assert self.failedGetBytesFileExtension.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesFileExtension.targetClassName == "CustomFile"
            assert self.failedGetBytesFileExtension.targetClassId == 12
            assert self.failedGetBytesFileExtension.targetClassCode == 0x120
            assert self.failedGetBytesFileExtension.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesFileExtension.targetFileName == sourceFile.fileName
            assert self.failedGetBytesFileExtension.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesFileExtension.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesFileExtension.targetId == 55
            assert self.failedGetBytesFileExtension.targetFileSize == sourceFile.fileSize

        self.failedGetBytesFileExtension.lock()
        assert self.failedGetBytesFileExtension.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesFileExtension.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesFileExtension.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesFileExtension(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesFileExtension.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedGetBytesFileExtension.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesFileExtension.targetFileName == "updated.bin"
        assert self.failedGetBytesFileExtension.targetFileSize == 88
        assert self.failedGetBytesFileExtension.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesFileExtension.targetId == 43
        assert self.failedGetBytesFileExtension.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesFileExtension(
            accessorName="_identity",
            accessType="get_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            eventType="fileInformationError_identity",
            event="failed get bytes file extension_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileExtension_identity",
            description="instance of failed get bytes file extension error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileExtension_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes file extension error_identity",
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
                FailedGetBytesFileExtension.__init_from_dict__(instance.to_dict()),
                FailedGetBytesFileExtension.__init_from_json__(instance.to_json()),
                FailedGetBytesFileExtension.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedGetBytesFileExtension, FileEvent)
        assert isinstance(self.failedGetBytesFileExtension, FileError)
        assert isinstance(self.failedGetBytesFileExtension, FileAccessError)
        assert isinstance(self.failedGetBytesFileExtension, FileInformationError)
        assert isinstance(self.failedGetBytesFileExtension, FailedGetFileExtension)
        assert isinstance(self.failedGetBytesFileExtension, BytesFileEvent)
        assert isinstance(self.failedGetBytesFileExtension, BytesFileError)
        assert isinstance(self.failedGetBytesFileExtension, BytesFileAccessError)
        assert isinstance(self.failedGetBytesFileExtension, BytesFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetBytesFileExtension.set_target_from_file, self.failedGetBytesFileExtension.set_target_from_instance):
            self.failedGetBytesFileExtension.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesFileExtension.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesFileExtension.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesFileExtension.targetBytesIsAnalyzed == True
            assert self.failedGetBytesFileExtension.targetBytesFormat == "png"
            assert self.failedGetBytesFileExtension.targetBytesIsBinary == True

            checksum = self.failedGetBytesFileExtension.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesFileExtension.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesFileExtension()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileExtension(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesFileExtension, attrName, newValue)
            assert getattr(self.failedGetBytesFileExtension, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesFileExtension, attrName, badValue)

            assert getattr(self.failedGetBytesFileExtension, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesFileExtension, attrName)
            assert getattr(self.failedGetBytesFileExtension, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesFileExtension, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesFileExtension, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesFileExtension.check_attributes_conformity() == False
            assert self.failedGetBytesFileExtension.to_dict() == {}
            assert str(self.failedGetBytesFileExtension) == "class not conform"

            setattr(self.failedGetBytesFileExtension, f"_{attrName}", goodValue)
            assert self.failedGetBytesFileExtension.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesFileExtension.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesFileExtension.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesFileExtension(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesFileExtension
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedGetBytesFileExtension.to_dict()
        checksum = self.failedGetBytesFileExtension.checksum

        assert self.failedGetBytesFileExtension.update("not_a_dict") == False
        assert self.failedGetBytesFileExtension.update({"unknownKey": 1}) == False
        assert self.failedGetBytesFileExtension.from_dict("not_a_dict") == False
        assert self.failedGetBytesFileExtension.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedGetBytesFileExtension.checksum == checksum

        with mock.patch.object(FailedGetFileExtension, "to_dict", return_value=False):
            assert self.failedGetBytesFileExtension.to_dict() == {}
        with mock.patch.object(FailedGetFileExtension, "from_dict", return_value=False):
            assert self.failedGetBytesFileExtension.from_dict(data) == False
        with mock.patch.object(FailedGetFileExtension, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesFileExtension.check_attributes_conformity() == False

        self.failedGetBytesFileExtension.lock()
        assert self.failedGetBytesFileExtension.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedGetBytesFileExtension.from_dict(data) == False
