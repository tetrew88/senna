"""extra import"""
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileError import *

class Test_bytesConfigFileError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileError

            attribute:
                bytesConfigFileError: class to test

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
        self.bytesConfigFileError = BytesConfigFileError(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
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
            eventType="bytesConfigFileError",
            event="bytes config file error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileError, ClassError)
        assert isinstance(self.bytesConfigFileError, ClassEvent)
        assert isinstance(self.bytesConfigFileError, Error)
        assert isinstance(self.bytesConfigFileError, Event)
        assert isinstance(self.bytesConfigFileError, MainClass)
        assert isinstance(self.bytesConfigFileError, Exception)

        assert self.bytesConfigFileError.id == 1
        assert self.bytesConfigFileError.targetId == 42
        assert self.bytesConfigFileError.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileError.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileError.targetClassId == 10
        assert self.bytesConfigFileError.targetClassCode == 0x100
        assert self.bytesConfigFileError.eventId == 20
        assert self.bytesConfigFileError.eventType == "bytesConfigFileError"
        assert self.bytesConfigFileError.event == "bytes config file error"
        assert self.bytesConfigFileError.eventCode == 500
        assert self.bytesConfigFileError.eventLevel == 3
        assert self.bytesConfigFileError.classType == "BytesConfigFileError"
        assert self.bytesConfigFileError.className == "BytesConfigFileError"
        assert self.bytesConfigFileError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileError"
        assert defaultErr.event == "bytes config file error"
        assert defaultErr.classType == "BytesConfigFileError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr
        with self.assertRaises(Exception):
            raise defaultErr

        with self.assertRaises(TypeError):
            BytesConfigFileError(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileError(targetClassUuid=123)
        with self.assertRaises(TypeError):
            BytesConfigFileError(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileError.to_dict()
        createdError = BytesConfigFileError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.targetClassUuid == validDict["targetClassUuid"]
        assert createdError.eventType == "bytesConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileError.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileError.to_json()
        createdError = BytesConfigFileError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.bytesConfigFileError.targetId
        assert createdError.eventType == "bytesConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileError.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileError.to_bytes()
        createdError = BytesConfigFileError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.bytesConfigFileError.targetId
        assert createdError.eventType == "bytesConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileError.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesConfigFileError.set_target_from_file, self.bytesConfigFileError.set_target_from_instance):
            self.bytesConfigFileError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileError.targetId == 55
            assert self.bytesConfigFileError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileError.targetClassName == "CustomFile"
            assert self.bytesConfigFileError.targetClassId == 12
            assert self.bytesConfigFileError.targetClassCode == 0x120
            assert self.bytesConfigFileError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileError.targetId == 55
            assert self.bytesConfigFileError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileError.lock()
        assert self.bytesConfigFileError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileError.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileError.targetFileName == "updated.bin"
        assert self.bytesConfigFileError.targetFileSize == 88
        assert self.bytesConfigFileError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileError.targetId == 43
        assert self.bytesConfigFileError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileError(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="bytes config file error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileError_identity",
            description="instance of bytes config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes config file error of the core_identity",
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
                BytesConfigFileError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileError.__init_from_json__(instance.to_json()),
                BytesConfigFileError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileError, FileEvent)
        assert isinstance(self.bytesConfigFileError, FileError)
        assert isinstance(self.bytesConfigFileError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileError, BytesFileError)
        assert isinstance(self.bytesConfigFileError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileError, ConfigFileError)
        assert isinstance(self.bytesConfigFileError, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileError.set_target_from_file, self.bytesConfigFileError.set_target_from_instance):
            self.bytesConfigFileError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileError.targetBytesFormat == "png"
            assert self.bytesConfigFileError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileError, attrName, newValue)
            assert getattr(self.bytesConfigFileError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileError, attrName, badValue)

            assert getattr(self.bytesConfigFileError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileError, attrName)
            assert getattr(self.bytesConfigFileError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileError.check_attributes_conformity() == False
            assert self.bytesConfigFileError.to_dict() == {}
            assert str(self.bytesConfigFileError) == "class not conform"

            setattr(self.bytesConfigFileError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileError.set_target_from_file, self.bytesConfigFileError.set_target_from_instance):
            self.bytesConfigFileError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileError.targetConfigIsValid == True
            assert self.bytesConfigFileError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileError, attrName, newValue)
            assert getattr(self.bytesConfigFileError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileError, attrName, badValue)

            assert getattr(self.bytesConfigFileError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileError, attrName)
            assert getattr(self.bytesConfigFileError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileError.check_attributes_conformity() == False
            assert self.bytesConfigFileError.to_dict() == {}
            assert str(self.bytesConfigFileError) == "class not conform"

            setattr(self.bytesConfigFileError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)