"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileConformityChecked import *

class Test_jsonLogFileConformityChecked_u(unittest.TestCase):
    """
        testing class of the JsonLogFileConformityChecked

            attribute:
                jsonLogFileConformityChecked: class to test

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
        self.jsonLogFileConformityChecked = JsonLogFileConformityChecked(
            id=1,
            stateName="isConform",
            oldState="False",
            newState="True",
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
            eventType="jsonLogFileStateEvent",
            event="json log file conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileConformityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileConformityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileConformityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileConformityChecked, JsonLogFileConformityChecked)
        assert isinstance(self.jsonLogFileConformityChecked, FileStateChanged)
        assert isinstance(self.jsonLogFileConformityChecked, FileStateEvent)
        assert isinstance(self.jsonLogFileConformityChecked, ClassStateEvent)
        assert isinstance(self.jsonLogFileConformityChecked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileConformityChecked, ClassEvent)
        assert isinstance(self.jsonLogFileConformityChecked, Event)
        assert isinstance(self.jsonLogFileConformityChecked, MainClass)
        assert isinstance(self.jsonLogFileConformityChecked, Exception)

        assert self.jsonLogFileConformityChecked.id == 1
        assert self.jsonLogFileConformityChecked.stateName == "isConform"
        assert self.jsonLogFileConformityChecked.oldState == "False"
        assert self.jsonLogFileConformityChecked.newState == "True"
        assert self.jsonLogFileConformityChecked.targetFilePath == "data/report.log"
        assert self.jsonLogFileConformityChecked.targetFileName == "report.log"
        assert self.jsonLogFileConformityChecked.targetFileSize == 100
        assert self.jsonLogFileConformityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileConformityChecked.targetId == 42
        assert self.jsonLogFileConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileConformityChecked.eventType == "jsonLogFileStateEvent"
        assert self.jsonLogFileConformityChecked.event == "json log file conformity checked"
        assert self.jsonLogFileConformityChecked.classType == "JsonLogFileConformityChecked"
        assert self.jsonLogFileConformityChecked.className == "JsonLogFileConformityChecked"
        assert self.jsonLogFileConformityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileConformityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "isConform"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileStateEvent"
        assert defaultEvt.event == "json log file conformity checked"
        assert defaultEvt.classType == "JsonLogFileConformityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileConformityChecked):
            raise defaultEvt
        with self.assertRaises(FileStateChanged):
            raise defaultEvt
        with self.assertRaises(FileStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileConformityChecked.to_dict()
        createdEvent = JsonLogFileConformityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "isConform"
        assert createdEvent.oldState == "False"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileConformityChecked.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileConformityChecked.to_json()
        createdEvent = JsonLogFileConformityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileConformityChecked.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileConformityChecked.to_bytes()
        createdEvent = JsonLogFileConformityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileConformityChecked.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileConformityChecked.set_target_from_file, self.jsonLogFileConformityChecked.set_target_from_instance):
            self.jsonLogFileConformityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileConformityChecked.targetId == 55
            assert self.jsonLogFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileConformityChecked.targetClassName == "CustomFile"
            assert self.jsonLogFileConformityChecked.targetClassId == 12
            assert self.jsonLogFileConformityChecked.targetClassCode == 0x120
            assert self.jsonLogFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileConformityChecked.targetFileName == sourceFile.fileName
            assert self.jsonLogFileConformityChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileConformityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileConformityChecked.targetId == 55
            assert self.jsonLogFileConformityChecked.targetFileSize == sourceFile.fileSize

        self.jsonLogFileConformityChecked.lock()
        assert self.jsonLogFileConformityChecked.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileConformityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileConformityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileConformityChecked.update({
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
        assert self.jsonLogFileConformityChecked.targetFilePath == "data/updated.log"
        assert self.jsonLogFileConformityChecked.targetFileName == "updated.log"
        assert self.jsonLogFileConformityChecked.targetFileSize == 88
        assert self.jsonLogFileConformityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileConformityChecked.targetId == 43
        assert self.jsonLogFileConformityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileConformityChecked(
            stateName="isConform_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateEvent_identity",
            event="json log file conformity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileConformityChecked_identity",
            description="instance of json log file conformity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileConformityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file conformity checked event_identity",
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
                JsonLogFileConformityChecked.__init_from_dict__(instance.to_dict()),
                JsonLogFileConformityChecked.__init_from_json__(instance.to_json()),
                JsonLogFileConformityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileConformityChecked, FileEvent)
        assert isinstance(self.jsonLogFileConformityChecked, FileStateEvent)
        assert isinstance(self.jsonLogFileConformityChecked, FileStateChanged)
        assert isinstance(self.jsonLogFileConformityChecked, FileConformityChecked)
        assert isinstance(self.jsonLogFileConformityChecked, JsonFileEvent)
        assert isinstance(self.jsonLogFileConformityChecked, JsonFileStateEvent)
        assert isinstance(self.jsonLogFileConformityChecked, JsonFileStateChanged)
        assert isinstance(self.jsonLogFileConformityChecked, JsonFileConformityChecked)
        assert isinstance(self.jsonLogFileConformityChecked, LogFileEvent)
        assert isinstance(self.jsonLogFileConformityChecked, LogFileStateEvent)
        assert isinstance(self.jsonLogFileConformityChecked, LogFileStateChanged)
        assert isinstance(self.jsonLogFileConformityChecked, LogFileConformityChecked)
        assert isinstance(self.jsonLogFileConformityChecked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileConformityChecked, JsonLogFileStateEvent)
        assert isinstance(self.jsonLogFileConformityChecked, JsonLogFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileConformityChecked.set_target_from_file, self.jsonLogFileConformityChecked.set_target_from_instance):
            self.jsonLogFileConformityChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileConformityChecked.targetJsonIsValid == True
            assert self.jsonLogFileConformityChecked.targetJsonRootType == "lines"
            assert self.jsonLogFileConformityChecked.targetJsonLength == 2

            checksum = self.jsonLogFileConformityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileConformityChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileConformityChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileConformityChecked, attrName, newValue)
            assert getattr(self.jsonLogFileConformityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileConformityChecked, attrName, badValue)

            assert getattr(self.jsonLogFileConformityChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileConformityChecked, attrName)
            assert getattr(self.jsonLogFileConformityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileConformityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileConformityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileConformityChecked.check_attributes_conformity() == False
            assert self.jsonLogFileConformityChecked.to_dict() == {}
            assert str(self.jsonLogFileConformityChecked) == "class not conform"

            setattr(self.jsonLogFileConformityChecked, f"_{attrName}", goodValue)
            assert self.jsonLogFileConformityChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileConformityChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileConformityChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileConformityChecked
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

        for setTarget in (self.jsonLogFileConformityChecked.set_target_from_file, self.jsonLogFileConformityChecked.set_target_from_instance):
            self.jsonLogFileConformityChecked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileConformityChecked.targetLogIsValid == True
            assert self.jsonLogFileConformityChecked.targetLogEntryCount == 2
            assert self.jsonLogFileConformityChecked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileConformityChecked.targetLogIsValid == False
            assert self.jsonLogFileConformityChecked.targetLogEntryCount == 2
            assert self.jsonLogFileConformityChecked.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileConformityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileConformityChecked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileConformityChecked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileConformityChecked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileConformityChecked, attrName, newValue)
            assert getattr(self.jsonLogFileConformityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileConformityChecked, attrName, badValue)

            assert getattr(self.jsonLogFileConformityChecked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileConformityChecked, attrName)
            assert getattr(self.jsonLogFileConformityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileConformityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileConformityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileConformityChecked.check_attributes_conformity() == False
            assert self.jsonLogFileConformityChecked.to_dict() == {}
            assert str(self.jsonLogFileConformityChecked) == "class not conform"

            setattr(self.jsonLogFileConformityChecked, f"_{attrName}", goodValue)
            assert self.jsonLogFileConformityChecked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileConformityChecked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileConformityChecked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileConformityChecked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileConformityChecked.to_dict()
        checksum = self.jsonLogFileConformityChecked.checksum

        assert self.jsonLogFileConformityChecked.update("not_a_dict") == False
        assert self.jsonLogFileConformityChecked.update({"unknownKey": 1}) == False
        assert self.jsonLogFileConformityChecked.from_dict("not_a_dict") == False
        assert self.jsonLogFileConformityChecked.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileConformityChecked.checksum == checksum

        with mock.patch.object(JsonFileConformityChecked, "to_dict", return_value=False):
            assert self.jsonLogFileConformityChecked.to_dict() == {}
        with mock.patch.object(JsonFileConformityChecked, "from_dict", return_value=False):
            assert self.jsonLogFileConformityChecked.from_dict(data) == False
        with mock.patch.object(JsonFileConformityChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileConformityChecked.check_attributes_conformity() == False

        self.jsonLogFileConformityChecked.lock()
        assert self.jsonLogFileConformityChecked.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileConformityChecked.from_dict(data) == False