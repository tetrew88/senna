"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileNotConform import *

class Test_bytesFileNotConform_u(unittest.TestCase):
    """
        testing class of the BytesFileNotConform

            attribute:
                bytesFileNotConform: class to test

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
        self.bytesFileNotConform = BytesFileNotConform(
            id=1,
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
            eventType="bytesFileError",
            event="bytes file not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="BytesFileNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileNotConform, BytesFileNotConform)
        assert isinstance(self.bytesFileNotConform, ClassNotConform)
        assert isinstance(self.bytesFileNotConform, BytesFileError)
        assert isinstance(self.bytesFileNotConform, BytesFileEvent)
        assert isinstance(self.bytesFileNotConform, ClassError)
        assert isinstance(self.bytesFileNotConform, ClassEvent)
        assert isinstance(self.bytesFileNotConform, Error)
        assert isinstance(self.bytesFileNotConform, Event)
        assert isinstance(self.bytesFileNotConform, MainClass)
        assert isinstance(self.bytesFileNotConform, Exception)

        assert self.bytesFileNotConform.id == 1
        assert self.bytesFileNotConform.targetId == 42
        assert self.bytesFileNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileNotConform.eventType == "bytesFileError"
        assert self.bytesFileNotConform.event == "bytes file not conform"
        assert self.bytesFileNotConform.eventCode == 422
        assert self.bytesFileNotConform.classType == "BytesFileNotConform"
        assert self.bytesFileNotConform.className == "BytesFileNotConform"
        assert self.bytesFileNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileError"
        assert defaultErr.event == "bytes file not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "BytesFileNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(BytesFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            BytesFileNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesFileNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            BytesFileNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileNotConform.to_dict()
        createdError = BytesFileNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, BytesFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "bytesFileError"
        assert createdError.event == "bytes file not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileNotConform.to_json()
        createdError = BytesFileNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, BytesFileError)
        assert createdError.eventType == "bytesFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileNotConform.to_bytes()
        createdError = BytesFileNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, BytesFileError)
        assert createdError.eventType == "bytesFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileNotConform.set_target_from_file, self.bytesFileNotConform.set_target_from_instance):
            self.bytesFileNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileNotConform.targetId == 55
            assert self.bytesFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesFileNotConform.targetClassName == "CustomFile"
            assert self.bytesFileNotConform.targetClassId == 12
            assert self.bytesFileNotConform.targetClassCode == 0x120
            assert self.bytesFileNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesFileNotConform.targetFileName == sourceFile.fileName
            assert self.bytesFileNotConform.targetFileSize == sourceFile.fileSize
            assert self.bytesFileNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileNotConform.targetId == 55
            assert self.bytesFileNotConform.targetFileSize == sourceFile.fileSize

        self.bytesFileNotConform.lock()
        assert self.bytesFileNotConform.set_target_from_file(sourceFile) == False
        assert self.bytesFileNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileNotConform.update({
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
        assert self.bytesFileNotConform.targetFilePath == "data/updated.bin"
        assert self.bytesFileNotConform.targetFileName == "updated.bin"
        assert self.bytesFileNotConform.targetFileSize == 88
        assert self.bytesFileNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileNotConform.targetId == 43
        assert self.bytesFileNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileNotConform, attrName, new=badValue):
                assert self.bytesFileNotConform.check_attributes_conformity() == False
                assert self.bytesFileNotConform.to_dict() == {}
                assert str(self.bytesFileNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileNotConform)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesFileNotConform.to_dict()
        checksum = self.bytesFileNotConform.checksum

        assert self.bytesFileNotConform.update(False) == False
        assert self.bytesFileNotConform.update({"unknownOnly": 123}) == False
        assert self.bytesFileNotConform.from_dict(False) == False
        assert self.bytesFileNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(FileNotConform, 'from_dict', return_value=False):
            assert self.bytesFileNotConform.from_dict(data) == False

        with patch.object(FileNotConform, 'to_dict', return_value=False):
            assert self.bytesFileNotConform.to_dict() == {}

        assert self.bytesFileNotConform.checksum == checksum

        self.bytesFileNotConform.lock()
        checksum = self.bytesFileNotConform.checksum
        assert self.bytesFileNotConform.update({"targetFileSize": 999}) == False
        assert self.bytesFileNotConform.from_dict(data) == False
        assert self.bytesFileNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileNotConform(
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
            eventType="fileError_identity",
            event="bytes file not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileNotConform_identity",
            description="instance of bytes file not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file not conform error_identity",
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
                BytesFileNotConform.__init_from_dict__(instance.to_dict()),
                BytesFileNotConform.__init_from_json__(instance.to_json()),
                BytesFileNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileNotConform, FileEvent)
        assert isinstance(self.bytesFileNotConform, FileError)
        assert isinstance(self.bytesFileNotConform, FileNotConform)
        assert isinstance(self.bytesFileNotConform, BytesFileEvent)
        assert isinstance(self.bytesFileNotConform, BytesFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileNotConform.set_target_from_file, self.bytesFileNotConform.set_target_from_instance):
            self.bytesFileNotConform.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesFileNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesFileNotConform.targetBytesIsAnalyzed == True
            assert self.bytesFileNotConform.targetBytesFormat == "png"
            assert self.bytesFileNotConform.targetBytesIsBinary == True

            checksum = self.bytesFileNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileNotConform.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileNotConform()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileNotConform(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileNotConform(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileNotConform(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileNotConform, attrName, newValue)
            assert getattr(self.bytesFileNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileNotConform, attrName, badValue)

            assert getattr(self.bytesFileNotConform, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileNotConform, attrName)
            assert getattr(self.bytesFileNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileNotConform, f"_{attrName}", badValue)
            assert getattr(self.bytesFileNotConform, f"check_{attrName}_conformity")() == False
            assert self.bytesFileNotConform.check_attributes_conformity() == False
            assert self.bytesFileNotConform.to_dict() == {}
            assert str(self.bytesFileNotConform) == "class not conform"

            setattr(self.bytesFileNotConform, f"_{attrName}", goodValue)
            assert self.bytesFileNotConform.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileNotConform.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileNotConform.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileNotConform
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileNotConform.to_dict()
        checksum = self.bytesFileNotConform.checksum

        assert self.bytesFileNotConform.update("not_a_dict") == False
        assert self.bytesFileNotConform.update({"unknownKey": 1}) == False
        assert self.bytesFileNotConform.from_dict("not_a_dict") == False
        assert self.bytesFileNotConform.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileNotConform.checksum == checksum

        with mock.patch.object(FileNotConform, "to_dict", return_value=False):
            assert self.bytesFileNotConform.to_dict() == {}
        with mock.patch.object(FileNotConform, "from_dict", return_value=False):
            assert self.bytesFileNotConform.from_dict(data) == False
        with mock.patch.object(FileNotConform, "check_attributes_conformity", return_value=False):
            assert self.bytesFileNotConform.check_attributes_conformity() == False

        self.bytesFileNotConform.lock()
        assert self.bytesFileNotConform.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileNotConform.from_dict(data) == False
