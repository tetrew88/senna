"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileExecutability import *

class Test_failedCheckBytesFileExecutability_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileExecutability

            attribute:
                failedCheckBytesFileExecutability: class to test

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
        self.failedCheckBytesFileExecutability = FailedCheckBytesFileExecutability(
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
            event="failed check bytes file executability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesFileExecutability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesFileExecutability",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileExecutabilityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesFileExecutability, FailedCheckBytesFileExecutability)
        assert isinstance(self.failedCheckBytesFileExecutability, FileInformationError)
        assert isinstance(self.failedCheckBytesFileExecutability, FileAccessError)
        assert isinstance(self.failedCheckBytesFileExecutability, ClassAccessError)
        assert isinstance(self.failedCheckBytesFileExecutability, ClassAccessEvent)
        assert isinstance(self.failedCheckBytesFileExecutability, ClassError)
        assert isinstance(self.failedCheckBytesFileExecutability, BytesFileError)
        assert isinstance(self.failedCheckBytesFileExecutability, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileExecutability, ClassEvent)
        assert isinstance(self.failedCheckBytesFileExecutability, Error)
        assert isinstance(self.failedCheckBytesFileExecutability, Event)
        assert isinstance(self.failedCheckBytesFileExecutability, MainClass)
        assert isinstance(self.failedCheckBytesFileExecutability, Exception)

        assert self.failedCheckBytesFileExecutability.id == 1
        assert self.failedCheckBytesFileExecutability.accessorName == "testAccessor"
        assert self.failedCheckBytesFileExecutability.accessType == "check"
        assert self.failedCheckBytesFileExecutability.targetId == 42
        assert self.failedCheckBytesFileExecutability.eventType == "bytesFileInformationError"
        assert self.failedCheckBytesFileExecutability.event == "failed check bytes file executability"
        assert self.failedCheckBytesFileExecutability.eventCode == 500
        assert self.failedCheckBytesFileExecutability.classType == "FailedCheckBytesFileExecutability"
        assert self.failedCheckBytesFileExecutability.className == "FailedCheckBytesFileExecutability"
        assert self.failedCheckBytesFileExecutability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesFileExecutability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileInformationError"
        assert defaultErr.event == "failed check bytes file executability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesFileExecutability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesFileExecutability):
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
            FailedCheckBytesFileExecutability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileExecutability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileExecutability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesFileExecutability.to_dict()
        createdError = FailedCheckBytesFileExecutability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesFileExecutability)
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
            FailedCheckBytesFileExecutability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileExecutability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesFileExecutability.to_json()
        createdError = FailedCheckBytesFileExecutability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileExecutability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileExecutability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesFileExecutability.to_bytes()
        createdError = FailedCheckBytesFileExecutability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileExecutability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileExecutability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesFileExecutability.set_target_from_file, self.failedCheckBytesFileExecutability.set_target_from_instance):
            self.failedCheckBytesFileExecutability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileExecutability.targetId == 55
            assert self.failedCheckBytesFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileExecutability.targetClassName == "CustomFile"
            assert self.failedCheckBytesFileExecutability.targetClassId == 12
            assert self.failedCheckBytesFileExecutability.targetClassCode == 0x120
            assert self.failedCheckBytesFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileExecutability.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesFileExecutability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesFileExecutability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesFileExecutability.targetId == 55
            assert self.failedCheckBytesFileExecutability.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesFileExecutability.lock()
        assert self.failedCheckBytesFileExecutability.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesFileExecutability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesFileExecutability.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesFileExecutability.update({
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
        assert self.failedCheckBytesFileExecutability.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesFileExecutability.targetFileName == "updated.bin"
        assert self.failedCheckBytesFileExecutability.targetFileSize == 88
        assert self.failedCheckBytesFileExecutability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesFileExecutability.targetId == 43
        assert self.failedCheckBytesFileExecutability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesFileExecutability(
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
            event="failed check bytes file executability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileExecutability_identity",
            description="instance of failed check bytes file executability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileExecutability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes file executability error_identity",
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
                FailedCheckBytesFileExecutability.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesFileExecutability.__init_from_json__(instance.to_json()),
                FailedCheckBytesFileExecutability.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesFileExecutability, FileEvent)
        assert isinstance(self.failedCheckBytesFileExecutability, FileError)
        assert isinstance(self.failedCheckBytesFileExecutability, FileAccessError)
        assert isinstance(self.failedCheckBytesFileExecutability, FileInformationError)
        assert isinstance(self.failedCheckBytesFileExecutability, FailedCheckFileExecutability)
        assert isinstance(self.failedCheckBytesFileExecutability, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileExecutability, BytesFileError)
        assert isinstance(self.failedCheckBytesFileExecutability, BytesFileAccessError)
        assert isinstance(self.failedCheckBytesFileExecutability, BytesFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckBytesFileExecutability.set_target_from_file, self.failedCheckBytesFileExecutability.set_target_from_instance):
            self.failedCheckBytesFileExecutability.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileExecutability.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesFileExecutability.targetBytesFormat == "png"
            assert self.failedCheckBytesFileExecutability.targetBytesIsBinary == True

            checksum = self.failedCheckBytesFileExecutability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesFileExecutability.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesFileExecutability()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesFileExecutability(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesFileExecutability(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileExecutability(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesFileExecutability, attrName, newValue)
            assert getattr(self.failedCheckBytesFileExecutability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesFileExecutability, attrName, badValue)

            assert getattr(self.failedCheckBytesFileExecutability, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesFileExecutability, attrName)
            assert getattr(self.failedCheckBytesFileExecutability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesFileExecutability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesFileExecutability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesFileExecutability.check_attributes_conformity() == False
            assert self.failedCheckBytesFileExecutability.to_dict() == {}
            assert str(self.failedCheckBytesFileExecutability) == "class not conform"

            setattr(self.failedCheckBytesFileExecutability, f"_{attrName}", goodValue)
            assert self.failedCheckBytesFileExecutability.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesFileExecutability.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesFileExecutability.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesFileExecutability
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedCheckBytesFileExecutability.to_dict()
        checksum = self.failedCheckBytesFileExecutability.checksum

        assert self.failedCheckBytesFileExecutability.update("not_a_dict") == False
        assert self.failedCheckBytesFileExecutability.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesFileExecutability.from_dict("not_a_dict") == False
        assert self.failedCheckBytesFileExecutability.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileExecutability.checksum == checksum

        with mock.patch.object(FailedCheckFileExecutability, "to_dict", return_value=False):
            assert self.failedCheckBytesFileExecutability.to_dict() == {}
        with mock.patch.object(FailedCheckFileExecutability, "from_dict", return_value=False):
            assert self.failedCheckBytesFileExecutability.from_dict(data) == False
        with mock.patch.object(FailedCheckFileExecutability, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesFileExecutability.check_attributes_conformity() == False

        self.failedCheckBytesFileExecutability.lock()
        assert self.failedCheckBytesFileExecutability.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileExecutability.from_dict(data) == False
