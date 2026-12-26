"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileChecksumVerified import *

class Test_logFileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the LogFileChecksumVerified

            attribute:
                logFileChecksumVerified: class to test

            test list:
                class conformity
                creation

                properties:
                    isValid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isValid_conformity
                        check_attributes_conformity

                    verify methods:
                        verify_instance_checksum

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.logFileChecksumVerified = LogFileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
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
            eventType="logFileAccessEvent",
            event="log file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileChecksumVerified, LogFileChecksumVerified)
        assert isinstance(self.logFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.logFileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.logFileChecksumVerified, LogFileEvent)
        assert isinstance(self.logFileChecksumVerified, ClassEvent)
        assert isinstance(self.logFileChecksumVerified, Event)
        assert isinstance(self.logFileChecksumVerified, MainClass)
        assert isinstance(self.logFileChecksumVerified, Exception)

        assert self.logFileChecksumVerified.id == 1
        assert self.logFileChecksumVerified.isValid == False
        assert self.logFileChecksumVerified.accessorName == "integrity_checker"
        assert self.logFileChecksumVerified.accessType == "verify"
        assert self.logFileChecksumVerified.targetFilePath == "data/report.log"
        assert self.logFileChecksumVerified.targetFileName == "report.log"
        assert self.logFileChecksumVerified.targetFileSize == 100
        assert self.logFileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileChecksumVerified.targetId == 42
        assert self.logFileChecksumVerified.eventType == "logFileAccessEvent"
        assert self.logFileChecksumVerified.classType == "LogFileChecksumVerified"
        assert self.logFileChecksumVerified.className == "LogFileChecksumVerified"
        assert self.logFileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileAccessEvent"
        assert defaultEvt.event == "log file checksum verified"
        assert defaultEvt.classType == "LogFileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(LogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            LogFileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            LogFileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            LogFileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileChecksumVerified.to_dict()
        createdEvent = LogFileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileChecksumVerified.to_json()
        createdEvent = LogFileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileChecksumVerified)
        assert createdEvent.isValid == self.logFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.logFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileChecksumVerified.to_bytes()
        createdEvent = LogFileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileChecksumVerified)
        assert createdEvent.isValid == self.logFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.logFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.logFileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.logFileChecksumVerified.isValid = True
        assert self.logFileChecksumVerified.isValid == True

        self.logFileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileChecksumVerified.isValid = False
        self.logFileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.logFileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.logFileChecksumVerified, "_isValid", new="bad"):
            assert self.logFileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.logFileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.logFileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.logFileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = LogFile(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.logFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.logFileChecksumVerified.targetId == 202
        assert self.logFileChecksumVerified.isValid == True

        assert self.logFileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.logFileChecksumVerified.isValid == False

        assert self.logFileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.logFileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.logFileChecksumVerified._readOnly = True
        assert self.logFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.logFileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.logFileChecksumVerified.update(updateData) == True
        assert self.logFileChecksumVerified.id == 99
        assert self.logFileChecksumVerified.isValid == True
        assert self.logFileChecksumVerified.accessorName == "security_guard"

        assert self.logFileChecksumVerified.update(False) == False
        assert self.logFileChecksumVerified.update({"unknownOnly": 123}) == False

        self.logFileChecksumVerified._readOnly = True
        assert self.logFileChecksumVerified.update(updateData) == False
        self.logFileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.logFileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.logFileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.logFileChecksumVerified, 'check_conformity', return_value=False):
            assert self.logFileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.logFileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.logFileChecksumVerified.from_dict(data) == True
        assert self.logFileChecksumVerified.isValid == True

        assert self.logFileChecksumVerified.from_dict(False) == False
        assert self.logFileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.logFileChecksumVerified._readOnly = True
        assert self.logFileChecksumVerified.from_dict(data) == False
        self.logFileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.logFileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.logFileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.logFileChecksumVerified) == "class not conform"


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

        for setTarget in (self.logFileChecksumVerified.set_target_from_file, self.logFileChecksumVerified.set_target_from_instance):
            self.logFileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileChecksumVerified.targetId == 55
            assert self.logFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.logFileChecksumVerified.targetClassName == "CustomFile"
            assert self.logFileChecksumVerified.targetClassId == 12
            assert self.logFileChecksumVerified.targetClassCode == 0x120
            assert self.logFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.logFileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.logFileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.logFileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileChecksumVerified.targetId == 55
            assert self.logFileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.logFileChecksumVerified.lock()
        assert self.logFileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.logFileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileChecksumVerified.update({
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
        assert self.logFileChecksumVerified.targetFilePath == "data/updated.log"
        assert self.logFileChecksumVerified.targetFileName == "updated.log"
        assert self.logFileChecksumVerified.targetFileSize == 88
        assert self.logFileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileChecksumVerified.targetId == 43
        assert self.logFileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.logFileChecksumVerified.checksum

        assert self.logFileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.logFileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="fileAccessEvent_identity",
            event="log file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of log file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file checksum verified event_identity",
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
                LogFileChecksumVerified.__init_from_dict__(instance.to_dict()),
                LogFileChecksumVerified.__init_from_json__(instance.to_json()),
                LogFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileChecksumVerified, FileEvent)
        assert isinstance(self.logFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.logFileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.logFileChecksumVerified, LogFileEvent)
        assert isinstance(self.logFileChecksumVerified, LogFileAccessEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileChecksumVerified.set_target_from_file, self.logFileChecksumVerified.set_target_from_instance):
            self.logFileChecksumVerified.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.logFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.logFileChecksumVerified.targetLogIsValid == True
            assert self.logFileChecksumVerified.targetLogEntryCount == 2
            assert self.logFileChecksumVerified.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileChecksumVerified.targetLogIsValid == False
            assert self.logFileChecksumVerified.targetLogEntryCount == 2
            assert self.logFileChecksumVerified.targetLogDamagedLineCount == 1

            checksum = self.logFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.logFileChecksumVerified.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileChecksumVerified()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileChecksumVerified(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileChecksumVerified(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileChecksumVerified(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileChecksumVerified, attrName, newValue)
            assert getattr(self.logFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileChecksumVerified, attrName, badValue)

            assert getattr(self.logFileChecksumVerified, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileChecksumVerified, attrName)
            assert getattr(self.logFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.logFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.logFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.logFileChecksumVerified.check_attributes_conformity() == False
            assert self.logFileChecksumVerified.to_dict() == {}
            assert str(self.logFileChecksumVerified) == "class not conform"

            setattr(self.logFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.logFileChecksumVerified.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileChecksumVerified.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileChecksumVerified.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileChecksumVerified
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileChecksumVerified.to_dict()
        checksum = self.logFileChecksumVerified.checksum

        assert self.logFileChecksumVerified.update("not_a_dict") == False
        assert self.logFileChecksumVerified.update({"unknownKey": 1}) == False
        assert self.logFileChecksumVerified.from_dict("not_a_dict") == False
        assert self.logFileChecksumVerified.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileChecksumVerified.checksum == checksum

        with mock.patch.object(FileChecksumVerified, "to_dict", return_value=False):
            assert self.logFileChecksumVerified.to_dict() == {}
        with mock.patch.object(FileChecksumVerified, "from_dict", return_value=False):
            assert self.logFileChecksumVerified.from_dict(data) == False
        with mock.patch.object(FileChecksumVerified, "check_attributes_conformity", return_value=False):
            assert self.logFileChecksumVerified.check_attributes_conformity() == False

        self.logFileChecksumVerified.lock()
        assert self.logFileChecksumVerified.update({"targetLogIsValid": False}) == False
        assert self.logFileChecksumVerified.from_dict(data) == False