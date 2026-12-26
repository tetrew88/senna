"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileStateError import *

class Test_bytesFileStateError_u(unittest.TestCase):
    """
        testing class of the BytesFileStateError

            attribute:
                bytesFileStateError: class to test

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
        self.bytesFileStateError = BytesFileStateError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            eventType="bytesFileStateError",
            event="bytes file state error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="BytesFileStateError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileStateError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileStateError, BytesFileStateError)
        assert isinstance(self.bytesFileStateError, ClassStateError)
        assert isinstance(self.bytesFileStateError, ClassStateEvent)
        assert isinstance(self.bytesFileStateError, ClassError)
        assert isinstance(self.bytesFileStateError, BytesFileError)
        assert isinstance(self.bytesFileStateError, BytesFileEvent)
        assert isinstance(self.bytesFileStateError, ClassEvent)
        assert isinstance(self.bytesFileStateError, Error)
        assert isinstance(self.bytesFileStateError, Event)
        assert isinstance(self.bytesFileStateError, MainClass)
        assert isinstance(self.bytesFileStateError, Exception)

        assert self.bytesFileStateError.id == 1
        assert self.bytesFileStateError.stateName == "readOnly"
        assert self.bytesFileStateError.oldState == "True"
        assert self.bytesFileStateError.newState == "False"
        assert self.bytesFileStateError.targetId == 42
        assert self.bytesFileStateError.eventType == "bytesFileStateError"
        assert self.bytesFileStateError.event == "bytes file state error"
        assert self.bytesFileStateError.classType == "BytesFileStateError"
        assert self.bytesFileStateError.className == "BytesFileStateError"
        assert self.bytesFileStateError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileStateError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStateError"
        assert defaultErr.event == "bytes file state error"
        assert defaultErr.classType == "BytesFileStateError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            BytesFileStateError(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileStateError(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileStateError(newState=123)
        with self.assertRaises(TypeError):
            BytesFileStateError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileStateError.to_dict()
        createdError = BytesFileStateError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileStateError)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassStateEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileStateError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileStateError.to_json()
        createdError = BytesFileStateError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileStateError)
        assert isinstance(createdError, BytesFileError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileStateError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileStateError.to_bytes()
        createdError = BytesFileStateError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileStateError)
        assert isinstance(createdError, BytesFileError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileStateError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileStateError.set_target_from_file, self.bytesFileStateError.set_target_from_instance):
            self.bytesFileStateError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileStateError.targetId == 55
            assert self.bytesFileStateError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileStateError.targetClassName == "CustomFile"
            assert self.bytesFileStateError.targetClassId == 12
            assert self.bytesFileStateError.targetClassCode == 0x120
            assert self.bytesFileStateError.targetFilePath == sourceFile.filePath
            assert self.bytesFileStateError.targetFileName == sourceFile.fileName
            assert self.bytesFileStateError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileStateError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileStateError.targetId == 55
            assert self.bytesFileStateError.targetFileSize == sourceFile.fileSize

        self.bytesFileStateError.lock()
        assert self.bytesFileStateError.set_target_from_file(sourceFile) == False
        assert self.bytesFileStateError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileStateError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileStateError.update({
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
        assert self.bytesFileStateError.targetFilePath == "data/updated.bin"
        assert self.bytesFileStateError.targetFileName == "updated.bin"
        assert self.bytesFileStateError.targetFileSize == 88
        assert self.bytesFileStateError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileStateError.targetId == 43
        assert self.bytesFileStateError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileStateError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileStateError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileStateError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileStateError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileStateError, attrName, new=badValue):
                assert self.bytesFileStateError.check_attributes_conformity() == False
                assert self.bytesFileStateError.to_dict() == {}
                assert str(self.bytesFileStateError) == "class not conform"

        with patch.object(ClassStateError, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileStateError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileStateError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesFileStateError.to_dict()
        checksum = self.bytesFileStateError.checksum

        assert self.bytesFileStateError.update(False) == False
        assert self.bytesFileStateError.update({"unknownOnly": 123}) == False
        assert self.bytesFileStateError.from_dict(False) == False
        assert self.bytesFileStateError.from_dict({"bad": "dict"}) == False

        with patch.object(FileStateError, 'from_dict', return_value=False):
            assert self.bytesFileStateError.from_dict(data) == False

        with patch.object(FileStateError, 'to_dict', return_value=False):
            assert self.bytesFileStateError.to_dict() == {}

        assert self.bytesFileStateError.checksum == checksum

        self.bytesFileStateError.lock()
        checksum = self.bytesFileStateError.checksum
        assert self.bytesFileStateError.update({"targetFileSize": 999}) == False
        assert self.bytesFileStateError.from_dict(data) == False
        assert self.bytesFileStateError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileStateError(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            eventType="fileStateError_identity",
            event="bytes file state error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateError_identity",
            description="instance of bytes file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes file state error of the core_identity",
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
                BytesFileStateError.__init_from_dict__(instance.to_dict()),
                BytesFileStateError.__init_from_json__(instance.to_json()),
                BytesFileStateError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileStateError, FileEvent)
        assert isinstance(self.bytesFileStateError, FileError)
        assert isinstance(self.bytesFileStateError, FileStateError)
        assert isinstance(self.bytesFileStateError, BytesFileEvent)
        assert isinstance(self.bytesFileStateError, BytesFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileStateError.set_target_from_file, self.bytesFileStateError.set_target_from_instance):
            self.bytesFileStateError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileStateError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileStateError.targetFilePath == sourceFile.filePath
            assert self.bytesFileStateError.targetBytesIsAnalyzed == True
            assert self.bytesFileStateError.targetBytesFormat == "png"
            assert self.bytesFileStateError.targetBytesIsBinary == True

            checksum = self.bytesFileStateError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileStateError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileStateError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileStateError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileStateError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileStateError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileStateError, attrName, newValue)
            assert getattr(self.bytesFileStateError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileStateError, attrName, badValue)

            assert getattr(self.bytesFileStateError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileStateError, attrName)
            assert getattr(self.bytesFileStateError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileStateError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileStateError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileStateError.check_attributes_conformity() == False
            assert self.bytesFileStateError.to_dict() == {}
            assert str(self.bytesFileStateError) == "class not conform"

            setattr(self.bytesFileStateError, f"_{attrName}", goodValue)
            assert self.bytesFileStateError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileStateError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileStateError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileStateError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileStateError.to_dict()
        checksum = self.bytesFileStateError.checksum

        assert self.bytesFileStateError.update("not_a_dict") == False
        assert self.bytesFileStateError.update({"unknownKey": 1}) == False
        assert self.bytesFileStateError.from_dict("not_a_dict") == False
        assert self.bytesFileStateError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileStateError.checksum == checksum

        with mock.patch.object(FileStateError, "to_dict", return_value=False):
            assert self.bytesFileStateError.to_dict() == {}
        with mock.patch.object(FileStateError, "from_dict", return_value=False):
            assert self.bytesFileStateError.from_dict(data) == False
        with mock.patch.object(FileStateError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileStateError.check_attributes_conformity() == False

        self.bytesFileStateError.lock()
        assert self.bytesFileStateError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileStateError.from_dict(data) == False
