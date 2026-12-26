"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileChecksumVerified import *

class Test_jsonLogFileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the JsonLogFileChecksumVerified

            attribute:
                jsonLogFileChecksumVerified: class to test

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
        self.jsonLogFileChecksumVerified = JsonLogFileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileAccessEvent",
            event="json log file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileChecksumVerified",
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
        assert isinstance(self.jsonLogFileChecksumVerified, JsonLogFileChecksumVerified)
        assert isinstance(self.jsonLogFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, ClassEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, Event)
        assert isinstance(self.jsonLogFileChecksumVerified, MainClass)
        assert isinstance(self.jsonLogFileChecksumVerified, Exception)

        assert self.jsonLogFileChecksumVerified.id == 1
        assert self.jsonLogFileChecksumVerified.isValid == False
        assert self.jsonLogFileChecksumVerified.accessorName == "integrity_checker"
        assert self.jsonLogFileChecksumVerified.accessType == "verify"
        assert self.jsonLogFileChecksumVerified.targetFilePath == "data/report.log"
        assert self.jsonLogFileChecksumVerified.targetFileName == "report.log"
        assert self.jsonLogFileChecksumVerified.targetFileSize == 100
        assert self.jsonLogFileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileChecksumVerified.targetId == 42
        assert self.jsonLogFileChecksumVerified.eventType == "jsonLogFileAccessEvent"
        assert self.jsonLogFileChecksumVerified.classType == "JsonLogFileChecksumVerified"
        assert self.jsonLogFileChecksumVerified.className == "JsonLogFileChecksumVerified"
        assert self.jsonLogFileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileAccessEvent"
        assert defaultEvt.event == "json log file checksum verified"
        assert defaultEvt.classType == "JsonLogFileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileChecksumVerified.to_dict()
        createdEvent = JsonLogFileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileChecksumVerified.to_json()
        createdEvent = JsonLogFileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileChecksumVerified)
        assert createdEvent.isValid == self.jsonLogFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.jsonLogFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileChecksumVerified.to_bytes()
        createdEvent = JsonLogFileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileChecksumVerified)
        assert createdEvent.isValid == self.jsonLogFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.jsonLogFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.jsonLogFileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.jsonLogFileChecksumVerified.isValid = True
        assert self.jsonLogFileChecksumVerified.isValid == True

        self.jsonLogFileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileChecksumVerified.isValid = False
        self.jsonLogFileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.jsonLogFileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.jsonLogFileChecksumVerified, "_isValid", new="bad"):
            assert self.jsonLogFileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.jsonLogFileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = JsonLogFile(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.jsonLogFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.jsonLogFileChecksumVerified.targetId == 202
        assert self.jsonLogFileChecksumVerified.isValid == True

        assert self.jsonLogFileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.jsonLogFileChecksumVerified.isValid == False

        assert self.jsonLogFileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.jsonLogFileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.jsonLogFileChecksumVerified._readOnly = True
        assert self.jsonLogFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.jsonLogFileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileChecksumVerified.update(updateData) == True
        assert self.jsonLogFileChecksumVerified.id == 99
        assert self.jsonLogFileChecksumVerified.isValid == True
        assert self.jsonLogFileChecksumVerified.accessorName == "security_guard"

        assert self.jsonLogFileChecksumVerified.update(False) == False
        assert self.jsonLogFileChecksumVerified.update({"unknownOnly": 123}) == False

        self.jsonLogFileChecksumVerified._readOnly = True
        assert self.jsonLogFileChecksumVerified.update(updateData) == False
        self.jsonLogFileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileChecksumVerified, 'check_conformity', return_value=False):
            assert self.jsonLogFileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.jsonLogFileChecksumVerified.from_dict(data) == True
        assert self.jsonLogFileChecksumVerified.isValid == True

        assert self.jsonLogFileChecksumVerified.from_dict(False) == False
        assert self.jsonLogFileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.jsonLogFileChecksumVerified._readOnly = True
        assert self.jsonLogFileChecksumVerified.from_dict(data) == False
        self.jsonLogFileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.jsonLogFileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileChecksumVerified) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonLogFileChecksumVerified.set_target_from_file, self.jsonLogFileChecksumVerified.set_target_from_instance):
            self.jsonLogFileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileChecksumVerified.targetId == 55
            assert self.jsonLogFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileChecksumVerified.targetClassName == "CustomFile"
            assert self.jsonLogFileChecksumVerified.targetClassId == 12
            assert self.jsonLogFileChecksumVerified.targetClassCode == 0x120
            assert self.jsonLogFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.jsonLogFileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileChecksumVerified.targetId == 55
            assert self.jsonLogFileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.jsonLogFileChecksumVerified.lock()
        assert self.jsonLogFileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileChecksumVerified.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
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
        assert self.jsonLogFileChecksumVerified.targetFilePath == "data/updated.log"
        assert self.jsonLogFileChecksumVerified.targetFileName == "updated.log"
        assert self.jsonLogFileChecksumVerified.targetFileSize == 88
        assert self.jsonLogFileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileChecksumVerified.targetId == 43
        assert self.jsonLogFileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonLogFileChecksumVerified.checksum

        assert self.jsonLogFileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.jsonLogFileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json log file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of json log file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file checksum verified event_identity",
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
                JsonLogFileChecksumVerified.__init_from_dict__(instance.to_dict()),
                JsonLogFileChecksumVerified.__init_from_json__(instance.to_json()),
                JsonLogFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonLogFileChecksumVerified, FileEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.jsonLogFileChecksumVerified, JsonFileEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, JsonFileAccessEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, JsonFileChecksumVerified)
        assert isinstance(self.jsonLogFileChecksumVerified, LogFileEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, LogFileAccessEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, LogFileChecksumVerified)
        assert isinstance(self.jsonLogFileChecksumVerified, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileChecksumVerified, JsonLogFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileChecksumVerified.set_target_from_file, self.jsonLogFileChecksumVerified.set_target_from_instance):
            self.jsonLogFileChecksumVerified.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileChecksumVerified.targetJsonIsValid == True
            assert self.jsonLogFileChecksumVerified.targetJsonRootType == "lines"
            assert self.jsonLogFileChecksumVerified.targetJsonLength == 2

            checksum = self.jsonLogFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileChecksumVerified.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileChecksumVerified()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileChecksumVerified, attrName, newValue)
            assert getattr(self.jsonLogFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileChecksumVerified, attrName, badValue)

            assert getattr(self.jsonLogFileChecksumVerified, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileChecksumVerified, attrName)
            assert getattr(self.jsonLogFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileChecksumVerified.check_attributes_conformity() == False
            assert self.jsonLogFileChecksumVerified.to_dict() == {}
            assert str(self.jsonLogFileChecksumVerified) == "class not conform"

            setattr(self.jsonLogFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.jsonLogFileChecksumVerified.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileChecksumVerified.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileChecksumVerified.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileChecksumVerified
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.jsonLogFileChecksumVerified.set_target_from_file, self.jsonLogFileChecksumVerified.set_target_from_instance):
            self.jsonLogFileChecksumVerified.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileChecksumVerified.targetLogIsValid == True
            assert self.jsonLogFileChecksumVerified.targetLogEntryCount == 2
            assert self.jsonLogFileChecksumVerified.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileChecksumVerified.targetLogIsValid == False
            assert self.jsonLogFileChecksumVerified.targetLogEntryCount == 2
            assert self.jsonLogFileChecksumVerified.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileChecksumVerified.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileChecksumVerified()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileChecksumVerified(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileChecksumVerified, attrName, newValue)
            assert getattr(self.jsonLogFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileChecksumVerified, attrName, badValue)

            assert getattr(self.jsonLogFileChecksumVerified, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileChecksumVerified, attrName)
            assert getattr(self.jsonLogFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileChecksumVerified.check_attributes_conformity() == False
            assert self.jsonLogFileChecksumVerified.to_dict() == {}
            assert str(self.jsonLogFileChecksumVerified) == "class not conform"

            setattr(self.jsonLogFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.jsonLogFileChecksumVerified.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileChecksumVerified.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileChecksumVerified.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileChecksumVerified
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileChecksumVerified.to_dict()
        checksum = self.jsonLogFileChecksumVerified.checksum

        assert self.jsonLogFileChecksumVerified.update("not_a_dict") == False
        assert self.jsonLogFileChecksumVerified.update({"unknownKey": 1}) == False
        assert self.jsonLogFileChecksumVerified.from_dict("not_a_dict") == False
        assert self.jsonLogFileChecksumVerified.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileChecksumVerified.checksum == checksum

        with mock.patch.object(JsonFileChecksumVerified, "to_dict", return_value=False):
            assert self.jsonLogFileChecksumVerified.to_dict() == {}
        with mock.patch.object(JsonFileChecksumVerified, "from_dict", return_value=False):
            assert self.jsonLogFileChecksumVerified.from_dict(data) == False
        with mock.patch.object(JsonFileChecksumVerified, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileChecksumVerified.check_attributes_conformity() == False

        self.jsonLogFileChecksumVerified.lock()
        assert self.jsonLogFileChecksumVerified.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileChecksumVerified.from_dict(data) == False