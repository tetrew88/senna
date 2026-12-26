"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileValidity import *

class Test_failedCheckLogFileValidity_u(unittest.TestCase):
    """
        testing class of the FailedCheckLogFileValidity

            attribute:
                failedCheckLogFileValidity: class to test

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
        self.failedCheckLogFileValidity = FailedCheckLogFileValidity(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            eventType="logFileInformationError",
            event="failed check log file validity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckLogFileValidity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckLogFileValidity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileSymlinkTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckLogFileValidity, FailedCheckLogFileValidity)
        assert isinstance(self.failedCheckLogFileValidity, LogFileInformationError)
        assert isinstance(self.failedCheckLogFileValidity, FileAccessError)
        assert isinstance(self.failedCheckLogFileValidity, ClassAccessError)
        assert isinstance(self.failedCheckLogFileValidity, ClassAccessEvent)
        assert isinstance(self.failedCheckLogFileValidity, ClassError)
        assert isinstance(self.failedCheckLogFileValidity, LogFileError)
        assert isinstance(self.failedCheckLogFileValidity, LogFileEvent)
        assert isinstance(self.failedCheckLogFileValidity, ClassEvent)
        assert isinstance(self.failedCheckLogFileValidity, Error)
        assert isinstance(self.failedCheckLogFileValidity, Event)
        assert isinstance(self.failedCheckLogFileValidity, MainClass)
        assert isinstance(self.failedCheckLogFileValidity, Exception)

        assert self.failedCheckLogFileValidity.id == 1
        assert self.failedCheckLogFileValidity.accessorName == "testAccessor"
        assert self.failedCheckLogFileValidity.accessType == "check"
        assert self.failedCheckLogFileValidity.targetId == 42
        assert self.failedCheckLogFileValidity.eventType == "logFileInformationError"
        assert self.failedCheckLogFileValidity.event == "failed check log file validity"
        assert self.failedCheckLogFileValidity.eventCode == 500
        assert self.failedCheckLogFileValidity.classType == "FailedCheckLogFileValidity"
        assert self.failedCheckLogFileValidity.className == "FailedCheckLogFileValidity"
        assert self.failedCheckLogFileValidity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckLogFileValidity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileInformationError"
        assert defaultErr.event == "failed check log file validity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckLogFileValidity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckLogFileValidity):
            raise defaultErr
        with self.assertRaises(LogFileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedCheckLogFileValidity(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckLogFileValidity(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckLogFileValidity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckLogFileValidity.to_dict()
        createdError = FailedCheckLogFileValidity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckLogFileValidity)
        assert isinstance(createdError, LogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckLogFileValidity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckLogFileValidity.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckLogFileValidity.to_json()
        createdError = FailedCheckLogFileValidity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckLogFileValidity)
        assert isinstance(createdError, LogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckLogFileValidity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckLogFileValidity.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckLogFileValidity.to_bytes()
        createdError = FailedCheckLogFileValidity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckLogFileValidity)
        assert isinstance(createdError, LogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckLogFileValidity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckLogFileValidity.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckLogFileValidity.set_target_from_file, self.failedCheckLogFileValidity.set_target_from_instance):
            self.failedCheckLogFileValidity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckLogFileValidity.targetId == 55
            assert self.failedCheckLogFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckLogFileValidity.targetClassName == "CustomFile"
            assert self.failedCheckLogFileValidity.targetClassId == 12
            assert self.failedCheckLogFileValidity.targetClassCode == 0x120
            assert self.failedCheckLogFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckLogFileValidity.targetFileName == sourceFile.fileName
            assert self.failedCheckLogFileValidity.targetFileSize == sourceFile.fileSize
            assert self.failedCheckLogFileValidity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckLogFileValidity.targetId == 55
            assert self.failedCheckLogFileValidity.targetFileSize == sourceFile.fileSize

        self.failedCheckLogFileValidity.lock()
        assert self.failedCheckLogFileValidity.set_target_from_file(sourceFile) == False
        assert self.failedCheckLogFileValidity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckLogFileValidity.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckLogFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckLogFileValidity.update({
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
        assert self.failedCheckLogFileValidity.targetFilePath == "data/updated.log"
        assert self.failedCheckLogFileValidity.targetFileName == "updated.log"
        assert self.failedCheckLogFileValidity.targetFileSize == 88
        assert self.failedCheckLogFileValidity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckLogFileValidity.targetId == 43
        assert self.failedCheckLogFileValidity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckLogFileValidity(
            accessorName="_identity",
            accessType="check_identity",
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
            eventType="fileInformationError_identity",
            event="failed check log file validity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileSymlink_identity",
            description="instance of failed check log file validity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileSymlink_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check log file validity error_identity",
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
                FailedCheckLogFileValidity.__init_from_dict__(instance.to_dict()),
                FailedCheckLogFileValidity.__init_from_json__(instance.to_json()),
                FailedCheckLogFileValidity.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedCheckLogFileValidity, FileEvent)
        assert isinstance(self.failedCheckLogFileValidity, FileError)
        assert isinstance(self.failedCheckLogFileValidity, FileAccessError)
        assert isinstance(self.failedCheckLogFileValidity, FileInformationError)
        assert isinstance(self.failedCheckLogFileValidity, LogFileEvent)
        assert isinstance(self.failedCheckLogFileValidity, LogFileError)
        assert isinstance(self.failedCheckLogFileValidity, LogFileAccessError)
        assert isinstance(self.failedCheckLogFileValidity, LogFileInformationError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckLogFileValidity.set_target_from_file, self.failedCheckLogFileValidity.set_target_from_instance):
            self.failedCheckLogFileValidity.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckLogFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckLogFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckLogFileValidity.targetLogIsValid == True
            assert self.failedCheckLogFileValidity.targetLogEntryCount == 2
            assert self.failedCheckLogFileValidity.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCheckLogFileValidity.targetLogIsValid == False
            assert self.failedCheckLogFileValidity.targetLogEntryCount == 2
            assert self.failedCheckLogFileValidity.targetLogDamagedLineCount == 1

            checksum = self.failedCheckLogFileValidity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckLogFileValidity.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCheckLogFileValidity()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCheckLogFileValidity(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckLogFileValidity(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckLogFileValidity(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCheckLogFileValidity, attrName, newValue)
            assert getattr(self.failedCheckLogFileValidity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckLogFileValidity, attrName, badValue)

            assert getattr(self.failedCheckLogFileValidity, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckLogFileValidity, attrName)
            assert getattr(self.failedCheckLogFileValidity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckLogFileValidity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckLogFileValidity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckLogFileValidity.check_attributes_conformity() == False
            assert self.failedCheckLogFileValidity.to_dict() == {}
            assert str(self.failedCheckLogFileValidity) == "class not conform"

            setattr(self.failedCheckLogFileValidity, f"_{attrName}", goodValue)
            assert self.failedCheckLogFileValidity.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCheckLogFileValidity.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCheckLogFileValidity.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCheckLogFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckLogFileValidity
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)