"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileInspected import *

class Test_jsonLogFileInspected_u(unittest.TestCase):
    """
        testing class of the JsonLogFileInspected

            attribute:
                jsonLogFileInspected: class to test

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
        self.jsonLogFileInspected = JsonLogFileInspected(
            id=1,
            accessorName="debug_console",
            accessType="inspect",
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
            event="json log file inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileInspected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileInspected",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileInspected, JsonLogFileInspected)
        assert isinstance(self.jsonLogFileInspected, FileAccessEvent)
        assert isinstance(self.jsonLogFileInspected, ClassAccessEvent)
        assert isinstance(self.jsonLogFileInspected, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileInspected, ClassEvent)
        assert isinstance(self.jsonLogFileInspected, Event)
        assert isinstance(self.jsonLogFileInspected, MainClass)
        assert isinstance(self.jsonLogFileInspected, Exception)

        assert self.jsonLogFileInspected.id == 1
        assert self.jsonLogFileInspected.accessorName == "debug_console"
        assert self.jsonLogFileInspected.accessType == "inspect"
        assert self.jsonLogFileInspected.targetFilePath == "data/report.log"
        assert self.jsonLogFileInspected.targetFileName == "report.log"
        assert self.jsonLogFileInspected.targetFileSize == 100
        assert self.jsonLogFileInspected.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileInspected.targetId == 42
        assert self.jsonLogFileInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileInspected.eventType == "jsonLogFileAccessEvent"
        assert self.jsonLogFileInspected.event == "json log file inspected"
        assert self.jsonLogFileInspected.classType == "JsonLogFileInspected"
        assert self.jsonLogFileInspected.className == "JsonLogFileInspected"
        assert self.jsonLogFileInspected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileInspected(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "inspect"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileAccessEvent"
        assert defaultEvt.event == "json log file inspected"
        assert defaultEvt.classType == "JsonLogFileInspected"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileInspected):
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
            JsonLogFileInspected(accessorName=123)
        with self.assertRaises(TypeError):
            JsonLogFileInspected(accessType=123)
        with self.assertRaises(TypeError):
            JsonLogFileInspected(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileInspected.to_dict()
        createdEvent = JsonLogFileInspected.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInspected.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileInspected.to_json()
        createdEvent = JsonLogFileInspected.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInspected.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileInspected.to_bytes()
        createdEvent = JsonLogFileInspected.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInspected.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileInspected.set_target_from_file, self.jsonLogFileInspected.set_target_from_instance):
            self.jsonLogFileInspected.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInspected.targetId == 55
            assert self.jsonLogFileInspected.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInspected.targetClassName == "CustomFile"
            assert self.jsonLogFileInspected.targetClassId == 12
            assert self.jsonLogFileInspected.targetClassCode == 0x120
            assert self.jsonLogFileInspected.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInspected.targetFileName == sourceFile.fileName
            assert self.jsonLogFileInspected.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileInspected.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileInspected.targetId == 55
            assert self.jsonLogFileInspected.targetFileSize == sourceFile.fileSize

        self.jsonLogFileInspected.lock()
        assert self.jsonLogFileInspected.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileInspected.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileInspected.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileInspected.update({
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
        assert self.jsonLogFileInspected.targetFilePath == "data/updated.log"
        assert self.jsonLogFileInspected.targetFileName == "updated.log"
        assert self.jsonLogFileInspected.targetFileSize == 88
        assert self.jsonLogFileInspected.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileInspected.targetId == 43
        assert self.jsonLogFileInspected.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileInspected(
            accessorName="_identity",
            accessType="inspect_identity",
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
            event="json log file inspected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of json log file inspected event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file inspected event_identity",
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
                JsonLogFileInspected.__init_from_dict__(instance.to_dict()),
                JsonLogFileInspected.__init_from_json__(instance.to_json()),
                JsonLogFileInspected.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileInspected, FileEvent)
        assert isinstance(self.jsonLogFileInspected, FileAccessEvent)
        assert isinstance(self.jsonLogFileInspected, FileInspected)
        assert isinstance(self.jsonLogFileInspected, JsonFileEvent)
        assert isinstance(self.jsonLogFileInspected, JsonFileAccessEvent)
        assert isinstance(self.jsonLogFileInspected, JsonFileInspected)
        assert isinstance(self.jsonLogFileInspected, LogFileEvent)
        assert isinstance(self.jsonLogFileInspected, LogFileAccessEvent)
        assert isinstance(self.jsonLogFileInspected, LogFileInspected)
        assert isinstance(self.jsonLogFileInspected, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileInspected, JsonLogFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileInspected.set_target_from_file, self.jsonLogFileInspected.set_target_from_instance):
            self.jsonLogFileInspected.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInspected.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInspected.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInspected.targetJsonIsValid == True
            assert self.jsonLogFileInspected.targetJsonRootType == "lines"
            assert self.jsonLogFileInspected.targetJsonLength == 2

            checksum = self.jsonLogFileInspected.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileInspected.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileInspected()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileInspected(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileInspected(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileInspected(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileInspected, attrName, newValue)
            assert getattr(self.jsonLogFileInspected, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileInspected, attrName, badValue)

            assert getattr(self.jsonLogFileInspected, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileInspected, attrName)
            assert getattr(self.jsonLogFileInspected, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileInspected, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileInspected, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileInspected.check_attributes_conformity() == False
            assert self.jsonLogFileInspected.to_dict() == {}
            assert str(self.jsonLogFileInspected) == "class not conform"

            setattr(self.jsonLogFileInspected, f"_{attrName}", goodValue)
            assert self.jsonLogFileInspected.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileInspected.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileInspected.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileInspected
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

        for setTarget in (self.jsonLogFileInspected.set_target_from_file, self.jsonLogFileInspected.set_target_from_instance):
            self.jsonLogFileInspected.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInspected.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInspected.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInspected.targetLogIsValid == True
            assert self.jsonLogFileInspected.targetLogEntryCount == 2
            assert self.jsonLogFileInspected.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileInspected.targetLogIsValid == False
            assert self.jsonLogFileInspected.targetLogEntryCount == 2
            assert self.jsonLogFileInspected.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileInspected.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileInspected.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileInspected()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileInspected(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileInspected(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileInspected(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileInspected, attrName, newValue)
            assert getattr(self.jsonLogFileInspected, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileInspected, attrName, badValue)

            assert getattr(self.jsonLogFileInspected, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileInspected, attrName)
            assert getattr(self.jsonLogFileInspected, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileInspected, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileInspected, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileInspected.check_attributes_conformity() == False
            assert self.jsonLogFileInspected.to_dict() == {}
            assert str(self.jsonLogFileInspected) == "class not conform"

            setattr(self.jsonLogFileInspected, f"_{attrName}", goodValue)
            assert self.jsonLogFileInspected.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileInspected.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileInspected.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileInspected
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileInspected.to_dict()
        checksum = self.jsonLogFileInspected.checksum

        assert self.jsonLogFileInspected.update("not_a_dict") == False
        assert self.jsonLogFileInspected.update({"unknownKey": 1}) == False
        assert self.jsonLogFileInspected.from_dict("not_a_dict") == False
        assert self.jsonLogFileInspected.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileInspected.checksum == checksum

        with mock.patch.object(JsonFileInspected, "to_dict", return_value=False):
            assert self.jsonLogFileInspected.to_dict() == {}
        with mock.patch.object(JsonFileInspected, "from_dict", return_value=False):
            assert self.jsonLogFileInspected.from_dict(data) == False
        with mock.patch.object(JsonFileInspected, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileInspected.check_attributes_conformity() == False

        self.jsonLogFileInspected.lock()
        assert self.jsonLogFileInspected.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileInspected.from_dict(data) == False