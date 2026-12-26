"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedCheckLogFileConformity import *

class Test_failedCheckLogFileConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckLogFileConformity

            attribute:
                failedCheckLogFileConformity: class to test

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
        self.failedCheckLogFileConformity = FailedCheckLogFileConformity(
            id=1,
            stateName="isConform",
            oldState="False",
            newState="True",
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
            eventType="logFileStateError",
            event="failed check log file conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckLogFileConformity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckLogFileConformity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileConformityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckLogFileConformity, FailedCheckLogFileConformity)
        assert isinstance(self.failedCheckLogFileConformity, FileStateError)
        assert isinstance(self.failedCheckLogFileConformity, ClassStateError)
        assert isinstance(self.failedCheckLogFileConformity, ClassStateEvent)
        assert isinstance(self.failedCheckLogFileConformity, ClassError)
        assert isinstance(self.failedCheckLogFileConformity, LogFileError)
        assert isinstance(self.failedCheckLogFileConformity, LogFileEvent)
        assert isinstance(self.failedCheckLogFileConformity, ClassEvent)
        assert isinstance(self.failedCheckLogFileConformity, Error)
        assert isinstance(self.failedCheckLogFileConformity, Event)
        assert isinstance(self.failedCheckLogFileConformity, MainClass)
        assert isinstance(self.failedCheckLogFileConformity, Exception)

        assert self.failedCheckLogFileConformity.id == 1
        assert self.failedCheckLogFileConformity.stateName == "isConform"
        assert self.failedCheckLogFileConformity.oldState == "False"
        assert self.failedCheckLogFileConformity.newState == "True"
        assert self.failedCheckLogFileConformity.targetId == 42
        assert self.failedCheckLogFileConformity.eventType == "logFileStateError"
        assert self.failedCheckLogFileConformity.event == "failed check log file conformity"
        assert self.failedCheckLogFileConformity.eventCode == 500
        assert self.failedCheckLogFileConformity.classType == "FailedCheckLogFileConformity"
        assert self.failedCheckLogFileConformity.className == "FailedCheckLogFileConformity"
        assert self.failedCheckLogFileConformity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckLogFileConformity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isConform"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "failed check log file conformity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckLogFileConformity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckLogFileConformity):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedCheckLogFileConformity(stateName=123)
        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity(oldState=123)
        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity(newState=123)
        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckLogFileConformity.to_dict()
        createdError = FailedCheckLogFileConformity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckLogFileConformity)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isConform"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckLogFileConformity.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckLogFileConformity.to_json()
        createdError = FailedCheckLogFileConformity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckLogFileConformity)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckLogFileConformity.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckLogFileConformity.to_bytes()
        createdError = FailedCheckLogFileConformity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckLogFileConformity)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckLogFileConformity.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckLogFileConformity.set_target_from_file, self.failedCheckLogFileConformity.set_target_from_instance):
            self.failedCheckLogFileConformity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckLogFileConformity.targetId == 55
            assert self.failedCheckLogFileConformity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckLogFileConformity.targetClassName == "CustomFile"
            assert self.failedCheckLogFileConformity.targetClassId == 12
            assert self.failedCheckLogFileConformity.targetClassCode == 0x120
            assert self.failedCheckLogFileConformity.targetFilePath == sourceFile.filePath
            assert self.failedCheckLogFileConformity.targetFileName == sourceFile.fileName
            assert self.failedCheckLogFileConformity.targetFileSize == sourceFile.fileSize
            assert self.failedCheckLogFileConformity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckLogFileConformity.targetId == 55
            assert self.failedCheckLogFileConformity.targetFileSize == sourceFile.fileSize

        self.failedCheckLogFileConformity.lock()
        assert self.failedCheckLogFileConformity.set_target_from_file(sourceFile) == False
        assert self.failedCheckLogFileConformity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckLogFileConformity.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckLogFileConformity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckLogFileConformity.update({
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
        assert self.failedCheckLogFileConformity.targetFilePath == "data/updated.log"
        assert self.failedCheckLogFileConformity.targetFileName == "updated.log"
        assert self.failedCheckLogFileConformity.targetFileSize == 88
        assert self.failedCheckLogFileConformity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckLogFileConformity.targetId == 43
        assert self.failedCheckLogFileConformity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckLogFileConformity(
            stateName="isConform_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="failed check log file conformity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileConformity_identity",
            description="instance of failed check log file conformity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileConformity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check log file conformity error_identity",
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
                FailedCheckLogFileConformity.__init_from_dict__(instance.to_dict()),
                FailedCheckLogFileConformity.__init_from_json__(instance.to_json()),
                FailedCheckLogFileConformity.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckLogFileConformity, FileEvent)
        assert isinstance(self.failedCheckLogFileConformity, FileError)
        assert isinstance(self.failedCheckLogFileConformity, FileStateError)
        assert isinstance(self.failedCheckLogFileConformity, FailedCheckFileConformity)
        assert isinstance(self.failedCheckLogFileConformity, LogFileEvent)
        assert isinstance(self.failedCheckLogFileConformity, LogFileError)
        assert isinstance(self.failedCheckLogFileConformity, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckLogFileConformity.set_target_from_file, self.failedCheckLogFileConformity.set_target_from_instance):
            self.failedCheckLogFileConformity.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckLogFileConformity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckLogFileConformity.targetFilePath == sourceFile.filePath
            assert self.failedCheckLogFileConformity.targetLogIsValid == True
            assert self.failedCheckLogFileConformity.targetLogEntryCount == 2
            assert self.failedCheckLogFileConformity.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCheckLogFileConformity.targetLogIsValid == False
            assert self.failedCheckLogFileConformity.targetLogEntryCount == 2
            assert self.failedCheckLogFileConformity.targetLogDamagedLineCount == 1

            checksum = self.failedCheckLogFileConformity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckLogFileConformity.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCheckLogFileConformity()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckLogFileConformity(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCheckLogFileConformity, attrName, newValue)
            assert getattr(self.failedCheckLogFileConformity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckLogFileConformity, attrName, badValue)

            assert getattr(self.failedCheckLogFileConformity, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckLogFileConformity, attrName)
            assert getattr(self.failedCheckLogFileConformity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckLogFileConformity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckLogFileConformity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckLogFileConformity.check_attributes_conformity() == False
            assert self.failedCheckLogFileConformity.to_dict() == {}
            assert str(self.failedCheckLogFileConformity) == "class not conform"

            setattr(self.failedCheckLogFileConformity, f"_{attrName}", goodValue)
            assert self.failedCheckLogFileConformity.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCheckLogFileConformity.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCheckLogFileConformity.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCheckLogFileConformity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckLogFileConformity
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedCheckLogFileConformity.to_dict()
        checksum = self.failedCheckLogFileConformity.checksum

        assert self.failedCheckLogFileConformity.update("not_a_dict") == False
        assert self.failedCheckLogFileConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckLogFileConformity.from_dict("not_a_dict") == False
        assert self.failedCheckLogFileConformity.from_dict({"targetLogIsValid": False}) == False
        assert self.failedCheckLogFileConformity.checksum == checksum

        with mock.patch.object(FailedCheckFileConformity, "to_dict", return_value=False):
            assert self.failedCheckLogFileConformity.to_dict() == {}
        with mock.patch.object(FailedCheckFileConformity, "from_dict", return_value=False):
            assert self.failedCheckLogFileConformity.from_dict(data) == False
        with mock.patch.object(FailedCheckFileConformity, "check_attributes_conformity", return_value=False):
            assert self.failedCheckLogFileConformity.check_attributes_conformity() == False

        self.failedCheckLogFileConformity.lock()
        assert self.failedCheckLogFileConformity.update({"targetLogIsValid": False}) == False
        assert self.failedCheckLogFileConformity.from_dict(data) == False