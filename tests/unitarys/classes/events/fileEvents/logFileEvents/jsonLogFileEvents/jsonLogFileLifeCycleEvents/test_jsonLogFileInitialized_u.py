"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileInitialized import *

class Test_jsonLogFileInitialized_u(unittest.TestCase):
    """
        testing class of the JsonLogFileInitialized

            attribute:
                jsonLogFileInitialized: class to test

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
        self.jsonLogFileInitialized = JsonLogFileInitialized(
            id=1,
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
            eventType="jsonLogFileLifeCycleEvent",
            event="json log file initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileInitialized, JsonLogFileInitialized)
        assert isinstance(self.jsonLogFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileInitialized, ClassLifeCycleEvent)
        assert isinstance(self.jsonLogFileInitialized, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileInitialized, ClassEvent)
        assert isinstance(self.jsonLogFileInitialized, Event)
        assert isinstance(self.jsonLogFileInitialized, MainClass)
        assert isinstance(self.jsonLogFileInitialized, Exception)

        assert self.jsonLogFileInitialized.id == 1
        assert self.jsonLogFileInitialized.targetFilePath == "data/report.log"
        assert self.jsonLogFileInitialized.targetFileName == "report.log"
        assert self.jsonLogFileInitialized.targetFileSize == 100
        assert self.jsonLogFileInitialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileInitialized.targetId == 42
        assert self.jsonLogFileInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileInitialized.targetClassName == "TestTargetFile"
        assert self.jsonLogFileInitialized.targetClassId == 10
        assert self.jsonLogFileInitialized.targetClassCode == 0x100
        assert self.jsonLogFileInitialized.eventType == "jsonLogFileLifeCycleEvent"
        assert self.jsonLogFileInitialized.event == "json log file initialized"
        assert self.jsonLogFileInitialized.classType == "JsonLogFileInitialized"
        assert self.jsonLogFileInitialized.className == "JsonLogFileInitialized"
        assert self.jsonLogFileInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileInitialized = JsonLogFileInitialized(readOnly=False)
        assert defaultFileInitialized.id == 0
        assert defaultFileInitialized.targetId == 0
        assert defaultFileInitialized.targetClassUuid == ""
        assert defaultFileInitialized.eventType == "jsonLogFileLifeCycleEvent"
        assert defaultFileInitialized.event == "json log file initialized"
        assert defaultFileInitialized.classType == "JsonLogFileInitialized"
        assert defaultFileInitialized.className == "JsonLogFileInitialized"
        assert defaultFileInitialized.isConform == True

        with self.assertRaises(JsonLogFileInitialized):
            raise defaultFileInitialized
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassEvent):
            raise defaultFileInitialized
        with self.assertRaises(Event):
            raise defaultFileInitialized

        with self.assertRaises(TypeError):
            JsonLogFileInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileInitialized(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileInitialized.to_dict()
        createdEvent = JsonLogFileInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonLogFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileInitialized.to_json()
        createdEvent = JsonLogFileInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonLogFileInitialized.id
        assert createdEvent.targetId == self.jsonLogFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileInitialized.to_bytes()
        createdEvent = JsonLogFileInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonLogFileInitialized.id
        assert createdEvent.targetId == self.jsonLogFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileInitialized.set_target_from_file, self.jsonLogFileInitialized.set_target_from_instance):
            self.jsonLogFileInitialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInitialized.targetId == 55
            assert self.jsonLogFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInitialized.targetClassName == "CustomFile"
            assert self.jsonLogFileInitialized.targetClassId == 12
            assert self.jsonLogFileInitialized.targetClassCode == 0x120
            assert self.jsonLogFileInitialized.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInitialized.targetFileName == sourceFile.fileName
            assert self.jsonLogFileInitialized.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileInitialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileInitialized.targetId == 55
            assert self.jsonLogFileInitialized.targetFileSize == sourceFile.fileSize

        self.jsonLogFileInitialized.lock()
        assert self.jsonLogFileInitialized.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileInitialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileInitialized.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileInitialized.update({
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
        assert self.jsonLogFileInitialized.targetFilePath == "data/updated.log"
        assert self.jsonLogFileInitialized.targetFileName == "updated.log"
        assert self.jsonLogFileInitialized.targetFileSize == 88
        assert self.jsonLogFileInitialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileInitialized.targetId == 43
        assert self.jsonLogFileInitialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileInitialized(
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
            eventType="fileLifeCycleEvent_identity",
            event="json log file initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInitialized_identity",
            description="instance of json log file initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file initialized event_identity",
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
                JsonLogFileInitialized.__init_from_dict__(instance.to_dict()),
                JsonLogFileInitialized.__init_from_json__(instance.to_json()),
                JsonLogFileInitialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileInitialized, FileEvent)
        assert isinstance(self.jsonLogFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileInitialized, FileInitialized)
        assert isinstance(self.jsonLogFileInitialized, JsonFileEvent)
        assert isinstance(self.jsonLogFileInitialized, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileInitialized, JsonFileInitialized)
        assert isinstance(self.jsonLogFileInitialized, LogFileEvent)
        assert isinstance(self.jsonLogFileInitialized, LogFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileInitialized, LogFileInitialized)
        assert isinstance(self.jsonLogFileInitialized, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileInitialized, JsonLogFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileInitialized.set_target_from_file, self.jsonLogFileInitialized.set_target_from_instance):
            self.jsonLogFileInitialized.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInitialized.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInitialized.targetJsonIsValid == True
            assert self.jsonLogFileInitialized.targetJsonRootType == "lines"
            assert self.jsonLogFileInitialized.targetJsonLength == 2

            checksum = self.jsonLogFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileInitialized.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileInitialized()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileInitialized(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileInitialized(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileInitialized(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileInitialized, attrName, newValue)
            assert getattr(self.jsonLogFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileInitialized, attrName, badValue)

            assert getattr(self.jsonLogFileInitialized, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileInitialized, attrName)
            assert getattr(self.jsonLogFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileInitialized.check_attributes_conformity() == False
            assert self.jsonLogFileInitialized.to_dict() == {}
            assert str(self.jsonLogFileInitialized) == "class not conform"

            setattr(self.jsonLogFileInitialized, f"_{attrName}", goodValue)
            assert self.jsonLogFileInitialized.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileInitialized.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileInitialized.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileInitialized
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

        for setTarget in (self.jsonLogFileInitialized.set_target_from_file, self.jsonLogFileInitialized.set_target_from_instance):
            self.jsonLogFileInitialized.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInitialized.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInitialized.targetLogIsValid == True
            assert self.jsonLogFileInitialized.targetLogEntryCount == 2
            assert self.jsonLogFileInitialized.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileInitialized.targetLogIsValid == False
            assert self.jsonLogFileInitialized.targetLogEntryCount == 2
            assert self.jsonLogFileInitialized.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileInitialized.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileInitialized()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileInitialized(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileInitialized(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileInitialized(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileInitialized, attrName, newValue)
            assert getattr(self.jsonLogFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileInitialized, attrName, badValue)

            assert getattr(self.jsonLogFileInitialized, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileInitialized, attrName)
            assert getattr(self.jsonLogFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileInitialized.check_attributes_conformity() == False
            assert self.jsonLogFileInitialized.to_dict() == {}
            assert str(self.jsonLogFileInitialized) == "class not conform"

            setattr(self.jsonLogFileInitialized, f"_{attrName}", goodValue)
            assert self.jsonLogFileInitialized.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileInitialized.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileInitialized.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileInitialized
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileInitialized.to_dict()
        checksum = self.jsonLogFileInitialized.checksum

        assert self.jsonLogFileInitialized.update("not_a_dict") == False
        assert self.jsonLogFileInitialized.update({"unknownKey": 1}) == False
        assert self.jsonLogFileInitialized.from_dict("not_a_dict") == False
        assert self.jsonLogFileInitialized.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileInitialized.checksum == checksum

        with mock.patch.object(JsonFileInitialized, "to_dict", return_value=False):
            assert self.jsonLogFileInitialized.to_dict() == {}
        with mock.patch.object(JsonFileInitialized, "from_dict", return_value=False):
            assert self.jsonLogFileInitialized.from_dict(data) == False
        with mock.patch.object(JsonFileInitialized, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileInitialized.check_attributes_conformity() == False

        self.jsonLogFileInitialized.lock()
        assert self.jsonLogFileInitialized.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileInitialized.from_dict(data) == False