"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileReadOnlyError import *

class Test_bytesFileReadOnlyError_u(unittest.TestCase):
    """
        testing class of the BytesFileReadOnlyError

            attribute:
                bytesFileReadOnlyError: class to test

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
        self.bytesFileReadOnlyError = BytesFileReadOnlyError(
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
            event="bytes file read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileReadOnlyError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileReadOnlyError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileReadOnlyErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileReadOnlyError, BytesFileReadOnlyError)
        assert isinstance(self.bytesFileReadOnlyError, FileStateError)
        assert isinstance(self.bytesFileReadOnlyError, ClassStateError)
        assert isinstance(self.bytesFileReadOnlyError, ClassStateEvent)
        assert isinstance(self.bytesFileReadOnlyError, ClassError)
        assert isinstance(self.bytesFileReadOnlyError, BytesFileError)
        assert isinstance(self.bytesFileReadOnlyError, BytesFileEvent)
        assert isinstance(self.bytesFileReadOnlyError, ClassEvent)
        assert isinstance(self.bytesFileReadOnlyError, Error)
        assert isinstance(self.bytesFileReadOnlyError, Event)
        assert isinstance(self.bytesFileReadOnlyError, MainClass)
        assert isinstance(self.bytesFileReadOnlyError, Exception)

        assert self.bytesFileReadOnlyError.id == 1
        assert self.bytesFileReadOnlyError.stateName == "readOnly"
        assert self.bytesFileReadOnlyError.oldState == "True"
        assert self.bytesFileReadOnlyError.newState == "False"
        assert self.bytesFileReadOnlyError.targetId == 42
        assert self.bytesFileReadOnlyError.eventType == "bytesFileStateError"
        assert self.bytesFileReadOnlyError.event == "bytes file read only error"
        assert self.bytesFileReadOnlyError.eventCode == 403
        assert self.bytesFileReadOnlyError.classType == "BytesFileReadOnlyError"
        assert self.bytesFileReadOnlyError.className == "BytesFileReadOnlyError"
        assert self.bytesFileReadOnlyError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileReadOnlyError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStateError"
        assert defaultErr.event == "bytes file read only error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFileReadOnlyError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileReadOnlyError):
            raise defaultErr
        with self.assertRaises(FileStateError):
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
            BytesFileReadOnlyError(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileReadOnlyError(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileReadOnlyError(newState=123)
        with self.assertRaises(TypeError):
            BytesFileReadOnlyError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileReadOnlyError.to_dict()
        createdError = BytesFileReadOnlyError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileReadOnlyError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileReadOnlyError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileReadOnlyError.to_json()
        createdError = BytesFileReadOnlyError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileReadOnlyError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileReadOnlyError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileReadOnlyError.to_bytes()
        createdError = BytesFileReadOnlyError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileReadOnlyError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileReadOnlyError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileReadOnlyError.set_target_from_file, self.bytesFileReadOnlyError.set_target_from_instance):
            self.bytesFileReadOnlyError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileReadOnlyError.targetId == 55
            assert self.bytesFileReadOnlyError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileReadOnlyError.targetClassName == "CustomFile"
            assert self.bytesFileReadOnlyError.targetClassId == 12
            assert self.bytesFileReadOnlyError.targetClassCode == 0x120
            assert self.bytesFileReadOnlyError.targetFilePath == sourceFile.filePath
            assert self.bytesFileReadOnlyError.targetFileName == sourceFile.fileName
            assert self.bytesFileReadOnlyError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileReadOnlyError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileReadOnlyError.targetId == 55
            assert self.bytesFileReadOnlyError.targetFileSize == sourceFile.fileSize

        self.bytesFileReadOnlyError.lock()
        assert self.bytesFileReadOnlyError.set_target_from_file(sourceFile) == False
        assert self.bytesFileReadOnlyError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileReadOnlyError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileReadOnlyError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileReadOnlyError.update({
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
        assert self.bytesFileReadOnlyError.targetFilePath == "data/updated.bin"
        assert self.bytesFileReadOnlyError.targetFileName == "updated.bin"
        assert self.bytesFileReadOnlyError.targetFileSize == 88
        assert self.bytesFileReadOnlyError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileReadOnlyError.targetId == 43
        assert self.bytesFileReadOnlyError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileReadOnlyError(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="bytes file read only error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileReadOnlyError_identity",
            description="instance of bytes file read only error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileReadOnlyError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file read only error_identity",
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
                BytesFileReadOnlyError.__init_from_dict__(instance.to_dict()),
                BytesFileReadOnlyError.__init_from_json__(instance.to_json()),
                BytesFileReadOnlyError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileReadOnlyError, FileEvent)
        assert isinstance(self.bytesFileReadOnlyError, FileError)
        assert isinstance(self.bytesFileReadOnlyError, FileStateError)
        assert isinstance(self.bytesFileReadOnlyError, FileReadOnlyError)
        assert isinstance(self.bytesFileReadOnlyError, BytesFileEvent)
        assert isinstance(self.bytesFileReadOnlyError, BytesFileError)
        assert isinstance(self.bytesFileReadOnlyError, BytesFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileReadOnlyError.set_target_from_file, self.bytesFileReadOnlyError.set_target_from_instance):
            self.bytesFileReadOnlyError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileReadOnlyError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileReadOnlyError.targetFilePath == sourceFile.filePath
            assert self.bytesFileReadOnlyError.targetBytesIsAnalyzed == True
            assert self.bytesFileReadOnlyError.targetBytesFormat == "png"
            assert self.bytesFileReadOnlyError.targetBytesIsBinary == True

            checksum = self.bytesFileReadOnlyError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileReadOnlyError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileReadOnlyError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileReadOnlyError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileReadOnlyError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileReadOnlyError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileReadOnlyError, attrName, newValue)
            assert getattr(self.bytesFileReadOnlyError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileReadOnlyError, attrName, badValue)

            assert getattr(self.bytesFileReadOnlyError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileReadOnlyError, attrName)
            assert getattr(self.bytesFileReadOnlyError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileReadOnlyError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileReadOnlyError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileReadOnlyError.check_attributes_conformity() == False
            assert self.bytesFileReadOnlyError.to_dict() == {}
            assert str(self.bytesFileReadOnlyError) == "class not conform"

            setattr(self.bytesFileReadOnlyError, f"_{attrName}", goodValue)
            assert self.bytesFileReadOnlyError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileReadOnlyError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileReadOnlyError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileReadOnlyError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileReadOnlyError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileReadOnlyError.to_dict()
        checksum = self.bytesFileReadOnlyError.checksum

        assert self.bytesFileReadOnlyError.update("not_a_dict") == False
        assert self.bytesFileReadOnlyError.update({"unknownKey": 1}) == False
        assert self.bytesFileReadOnlyError.from_dict("not_a_dict") == False
        assert self.bytesFileReadOnlyError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileReadOnlyError.checksum == checksum

        with mock.patch.object(FileReadOnlyError, "to_dict", return_value=False):
            assert self.bytesFileReadOnlyError.to_dict() == {}
        with mock.patch.object(FileReadOnlyError, "from_dict", return_value=False):
            assert self.bytesFileReadOnlyError.from_dict(data) == False
        with mock.patch.object(FileReadOnlyError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileReadOnlyError.check_attributes_conformity() == False

        self.bytesFileReadOnlyError.lock()
        assert self.bytesFileReadOnlyError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileReadOnlyError.from_dict(data) == False
