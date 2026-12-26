"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileExistence import *

class Test_failedCheckBytesFileExistence_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileExistence

            attribute:
                failedCheckBytesFileExistence: class to test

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
        self.failedCheckBytesFileExistence = FailedCheckBytesFileExistence(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            event="failed check bytes file existence",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesFileExistence",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesFileExistence",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileExistenceTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesFileExistence, FailedCheckBytesFileExistence)
        assert isinstance(self.failedCheckBytesFileExistence, FileInformationError)
        assert isinstance(self.failedCheckBytesFileExistence, FileAccessError)
        assert isinstance(self.failedCheckBytesFileExistence, ClassAccessError)
        assert isinstance(self.failedCheckBytesFileExistence, ClassAccessEvent)
        assert isinstance(self.failedCheckBytesFileExistence, ClassError)
        assert isinstance(self.failedCheckBytesFileExistence, BytesFileError)
        assert isinstance(self.failedCheckBytesFileExistence, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileExistence, ClassEvent)
        assert isinstance(self.failedCheckBytesFileExistence, Error)
        assert isinstance(self.failedCheckBytesFileExistence, Event)
        assert isinstance(self.failedCheckBytesFileExistence, MainClass)
        assert isinstance(self.failedCheckBytesFileExistence, Exception)

        assert self.failedCheckBytesFileExistence.id == 1
        assert self.failedCheckBytesFileExistence.accessorName == "testAccessor"
        assert self.failedCheckBytesFileExistence.accessType == "check"
        assert self.failedCheckBytesFileExistence.targetId == 42
        assert self.failedCheckBytesFileExistence.eventType == "bytesFileInformationError"
        assert self.failedCheckBytesFileExistence.event == "failed check bytes file existence"
        assert self.failedCheckBytesFileExistence.eventCode == 500
        assert self.failedCheckBytesFileExistence.classType == "FailedCheckBytesFileExistence"
        assert self.failedCheckBytesFileExistence.className == "FailedCheckBytesFileExistence"
        assert self.failedCheckBytesFileExistence.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesFileExistence(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileInformationError"
        assert defaultErr.event == "failed check bytes file existence"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesFileExistence"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesFileExistence):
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
            FailedCheckBytesFileExistence(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileExistence(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileExistence(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesFileExistence.to_dict()
        createdError = FailedCheckBytesFileExistence.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesFileExistence)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileExistence.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileExistence.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesFileExistence.to_json()
        createdError = FailedCheckBytesFileExistence.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesFileExistence)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileExistence.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileExistence.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesFileExistence.to_bytes()
        createdError = FailedCheckBytesFileExistence.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesFileExistence)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileExistence.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileExistence.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesFileExistence.set_target_from_file, self.failedCheckBytesFileExistence.set_target_from_instance):
            self.failedCheckBytesFileExistence.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileExistence.targetId == 55
            assert self.failedCheckBytesFileExistence.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileExistence.targetClassName == "CustomFile"
            assert self.failedCheckBytesFileExistence.targetClassId == 12
            assert self.failedCheckBytesFileExistence.targetClassCode == 0x120
            assert self.failedCheckBytesFileExistence.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileExistence.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesFileExistence.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesFileExistence.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesFileExistence.targetId == 55
            assert self.failedCheckBytesFileExistence.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesFileExistence.lock()
        assert self.failedCheckBytesFileExistence.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesFileExistence.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesFileExistence.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesFileExistence(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesFileExistence.update({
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
        assert self.failedCheckBytesFileExistence.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesFileExistence.targetFileName == "updated.bin"
        assert self.failedCheckBytesFileExistence.targetFileSize == 88
        assert self.failedCheckBytesFileExistence.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesFileExistence.targetId == 43
        assert self.failedCheckBytesFileExistence.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesFileExistence(
            accessorName="_identity",
            accessType="check_identity",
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
            event="failed check bytes file existence_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileExistence_identity",
            description="instance of failed check bytes file existence error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileExistence_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes file existence error_identity",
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
                FailedCheckBytesFileExistence.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesFileExistence.__init_from_json__(instance.to_json()),
                FailedCheckBytesFileExistence.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesFileExistence, FileEvent)
        assert isinstance(self.failedCheckBytesFileExistence, FileError)
        assert isinstance(self.failedCheckBytesFileExistence, FileAccessError)
        assert isinstance(self.failedCheckBytesFileExistence, FileInformationError)
        assert isinstance(self.failedCheckBytesFileExistence, FailedCheckFileExistence)
        assert isinstance(self.failedCheckBytesFileExistence, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileExistence, BytesFileError)
        assert isinstance(self.failedCheckBytesFileExistence, BytesFileAccessError)
        assert isinstance(self.failedCheckBytesFileExistence, BytesFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckBytesFileExistence.set_target_from_file, self.failedCheckBytesFileExistence.set_target_from_instance):
            self.failedCheckBytesFileExistence.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileExistence.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileExistence.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileExistence.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesFileExistence.targetBytesFormat == "png"
            assert self.failedCheckBytesFileExistence.targetBytesIsBinary == True

            checksum = self.failedCheckBytesFileExistence.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesFileExistence.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesFileExistence()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesFileExistence(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesFileExistence(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileExistence(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesFileExistence, attrName, newValue)
            assert getattr(self.failedCheckBytesFileExistence, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesFileExistence, attrName, badValue)

            assert getattr(self.failedCheckBytesFileExistence, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesFileExistence, attrName)
            assert getattr(self.failedCheckBytesFileExistence, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesFileExistence, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesFileExistence, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesFileExistence.check_attributes_conformity() == False
            assert self.failedCheckBytesFileExistence.to_dict() == {}
            assert str(self.failedCheckBytesFileExistence) == "class not conform"

            setattr(self.failedCheckBytesFileExistence, f"_{attrName}", goodValue)
            assert self.failedCheckBytesFileExistence.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesFileExistence.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesFileExistence.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesFileExistence(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesFileExistence
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedCheckBytesFileExistence.to_dict()
        checksum = self.failedCheckBytesFileExistence.checksum

        assert self.failedCheckBytesFileExistence.update("not_a_dict") == False
        assert self.failedCheckBytesFileExistence.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesFileExistence.from_dict("not_a_dict") == False
        assert self.failedCheckBytesFileExistence.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileExistence.checksum == checksum

        with mock.patch.object(FailedCheckFileExistence, "to_dict", return_value=False):
            assert self.failedCheckBytesFileExistence.to_dict() == {}
        with mock.patch.object(FailedCheckFileExistence, "from_dict", return_value=False):
            assert self.failedCheckBytesFileExistence.from_dict(data) == False
        with mock.patch.object(FailedCheckFileExistence, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesFileExistence.check_attributes_conformity() == False

        self.failedCheckBytesFileExistence.lock()
        assert self.failedCheckBytesFileExistence.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileExistence.from_dict(data) == False
