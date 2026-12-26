"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileExtraData import *

class Test_failedUpdateLogFileExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateLogFileExtraData

            attribute:
                failedUpdateLogFileExtraData: class to test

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
        self.failedUpdateLogFileExtraData = FailedUpdateLogFileExtraData(
            id=1,
            metadataField="extraData",
            modifiedKeys=["zone", "sensorMode"],
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="logFileMetadataError",
            event="failed update log file extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateLogFileExtraData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateLogFileExtraData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileExtraDataTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateLogFileExtraData, FailedUpdateLogFileExtraData)
        assert isinstance(self.failedUpdateLogFileExtraData, FileMetadataError)
        assert isinstance(self.failedUpdateLogFileExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateLogFileExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateLogFileExtraData, ClassError)
        assert isinstance(self.failedUpdateLogFileExtraData, LogFileError)
        assert isinstance(self.failedUpdateLogFileExtraData, LogFileEvent)
        assert isinstance(self.failedUpdateLogFileExtraData, ClassEvent)
        assert isinstance(self.failedUpdateLogFileExtraData, Error)
        assert isinstance(self.failedUpdateLogFileExtraData, Event)
        assert isinstance(self.failedUpdateLogFileExtraData, MainClass)
        assert isinstance(self.failedUpdateLogFileExtraData, Exception)

        assert self.failedUpdateLogFileExtraData.id == 1
        assert self.failedUpdateLogFileExtraData.metadataField == "extraData"
        assert self.failedUpdateLogFileExtraData.modifiedKeys == ["zone", "sensorMode"]
        assert self.failedUpdateLogFileExtraData.targetId == 42
        assert self.failedUpdateLogFileExtraData.eventType == "logFileMetadataError"
        assert self.failedUpdateLogFileExtraData.event == "failed update log file extra data"
        assert self.failedUpdateLogFileExtraData.eventCode == 500
        assert self.failedUpdateLogFileExtraData.classType == "FailedUpdateLogFileExtraData"
        assert self.failedUpdateLogFileExtraData.className == "FailedUpdateLogFileExtraData"
        assert self.failedUpdateLogFileExtraData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateLogFileExtraData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "extraData"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileMetadataError"
        assert defaultErr.event == "failed update log file extra data"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateLogFileExtraData"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateLogFileExtraData):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateLogFileExtraData.to_dict()
        createdError = FailedUpdateLogFileExtraData.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateLogFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "extraData"
        assert createdError.modifiedKeys == ["zone", "sensorMode"]
        assert createdError.eventType == "logFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateLogFileExtraData.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateLogFileExtraData.to_json()
        createdError = FailedUpdateLogFileExtraData.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateLogFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "logFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateLogFileExtraData.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateLogFileExtraData.to_bytes()
        createdError = FailedUpdateLogFileExtraData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateLogFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "logFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateLogFileExtraData.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUpdateLogFileExtraData.set_target_from_file, self.failedUpdateLogFileExtraData.set_target_from_instance):
            self.failedUpdateLogFileExtraData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateLogFileExtraData.targetId == 55
            assert self.failedUpdateLogFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateLogFileExtraData.targetClassName == "CustomFile"
            assert self.failedUpdateLogFileExtraData.targetClassId == 12
            assert self.failedUpdateLogFileExtraData.targetClassCode == 0x120
            assert self.failedUpdateLogFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateLogFileExtraData.targetFileName == sourceFile.fileName
            assert self.failedUpdateLogFileExtraData.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateLogFileExtraData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateLogFileExtraData.targetId == 55
            assert self.failedUpdateLogFileExtraData.targetFileSize == sourceFile.fileSize

        self.failedUpdateLogFileExtraData.lock()
        assert self.failedUpdateLogFileExtraData.set_target_from_file(sourceFile) == False
        assert self.failedUpdateLogFileExtraData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateLogFileExtraData.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateLogFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateLogFileExtraData.update({
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateLogFileExtraData.targetFilePath == "data/updated.log"
        assert self.failedUpdateLogFileExtraData.targetFileName == "updated.log"
        assert self.failedUpdateLogFileExtraData.targetFileSize == 88
        assert self.failedUpdateLogFileExtraData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateLogFileExtraData.targetId == 43
        assert self.failedUpdateLogFileExtraData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateLogFileExtraData(
            metadataField="extraData_identity",
            modifiedKeys=['description', 'tags'],
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            eventType="fileMetadataError_identity",
            event="failed update log file extra data_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileExtraData_identity",
            description="instance of failed update log file extra data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileExtraData_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update log file extra data error_identity",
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
                FailedUpdateLogFileExtraData.__init_from_dict__(instance.to_dict()),
                FailedUpdateLogFileExtraData.__init_from_json__(instance.to_json()),
                FailedUpdateLogFileExtraData.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateLogFileExtraData, FileEvent)
        assert isinstance(self.failedUpdateLogFileExtraData, FileError)
        assert isinstance(self.failedUpdateLogFileExtraData, FileMetadataError)
        assert isinstance(self.failedUpdateLogFileExtraData, FailedUpdateFileExtraData)
        assert isinstance(self.failedUpdateLogFileExtraData, LogFileEvent)
        assert isinstance(self.failedUpdateLogFileExtraData, LogFileError)
        assert isinstance(self.failedUpdateLogFileExtraData, LogFileMetadataError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateLogFileExtraData.set_target_from_file, self.failedUpdateLogFileExtraData.set_target_from_instance):
            self.failedUpdateLogFileExtraData.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateLogFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateLogFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateLogFileExtraData.targetLogIsValid == True
            assert self.failedUpdateLogFileExtraData.targetLogEntryCount == 2
            assert self.failedUpdateLogFileExtraData.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUpdateLogFileExtraData.targetLogIsValid == False
            assert self.failedUpdateLogFileExtraData.targetLogEntryCount == 2
            assert self.failedUpdateLogFileExtraData.targetLogDamagedLineCount == 1

            checksum = self.failedUpdateLogFileExtraData.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateLogFileExtraData.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUpdateLogFileExtraData()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateLogFileExtraData(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUpdateLogFileExtraData, attrName, newValue)
            assert getattr(self.failedUpdateLogFileExtraData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateLogFileExtraData, attrName, badValue)

            assert getattr(self.failedUpdateLogFileExtraData, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateLogFileExtraData, attrName)
            assert getattr(self.failedUpdateLogFileExtraData, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateLogFileExtraData, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateLogFileExtraData, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateLogFileExtraData.check_attributes_conformity() == False
            assert self.failedUpdateLogFileExtraData.to_dict() == {}
            assert str(self.failedUpdateLogFileExtraData) == "class not conform"

            setattr(self.failedUpdateLogFileExtraData, f"_{attrName}", goodValue)
            assert self.failedUpdateLogFileExtraData.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUpdateLogFileExtraData.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUpdateLogFileExtraData.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUpdateLogFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateLogFileExtraData
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUpdateLogFileExtraData.to_dict()
        checksum = self.failedUpdateLogFileExtraData.checksum

        assert self.failedUpdateLogFileExtraData.update("not_a_dict") == False
        assert self.failedUpdateLogFileExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateLogFileExtraData.from_dict("not_a_dict") == False
        assert self.failedUpdateLogFileExtraData.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUpdateLogFileExtraData.checksum == checksum

        with mock.patch.object(FailedUpdateFileExtraData, "to_dict", return_value=False):
            assert self.failedUpdateLogFileExtraData.to_dict() == {}
        with mock.patch.object(FailedUpdateFileExtraData, "from_dict", return_value=False):
            assert self.failedUpdateLogFileExtraData.from_dict(data) == False
        with mock.patch.object(FailedUpdateFileExtraData, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateLogFileExtraData.check_attributes_conformity() == False

        self.failedUpdateLogFileExtraData.lock()
        assert self.failedUpdateLogFileExtraData.update({"targetLogIsValid": False}) == False
        assert self.failedUpdateLogFileExtraData.from_dict(data) == False