"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileEqualityChecked import *

class Test_jsonLogFileEqualityChecked_u(unittest.TestCase):
    """
        testing class of the JsonLogFileEqualityChecked

            attribute:
                jsonLogFileEqualityChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        check_equality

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
        self.jsonLogFileEqualityChecked = JsonLogFileEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="jsonLogFileComparisonEvent",
            event="json log file equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileEqualityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileEqualityChecked, JsonLogFileEqualityChecked)
        assert isinstance(self.jsonLogFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, ClassEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, Event)
        assert isinstance(self.jsonLogFileEqualityChecked, MainClass)
        assert isinstance(self.jsonLogFileEqualityChecked, Exception)

        assert self.jsonLogFileEqualityChecked.id == 1
        assert self.jsonLogFileEqualityChecked.isEqual == False
        assert self.jsonLogFileEqualityChecked.comparedId == 99
        assert self.jsonLogFileEqualityChecked.targetFilePath == "data/report.log"
        assert self.jsonLogFileEqualityChecked.targetFileName == "report.log"
        assert self.jsonLogFileEqualityChecked.targetFileSize == 100
        assert self.jsonLogFileEqualityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileEqualityChecked.targetId == 42
        assert self.jsonLogFileEqualityChecked.eventType == "jsonLogFileComparisonEvent"
        assert self.jsonLogFileEqualityChecked.classType == "JsonLogFileEqualityChecked"
        assert self.jsonLogFileEqualityChecked.className == "JsonLogFileEqualityChecked"
        assert self.jsonLogFileEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileComparisonEvent"
        assert defaultEvt.event == "json log file equality checked"
        assert defaultEvt.classType == "JsonLogFileEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileEqualityChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileEqualityChecked.to_dict()
        createdEvent = JsonLogFileEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileEqualityChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileEqualityChecked.to_json()
        createdEvent = JsonLogFileEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileEqualityChecked)
        assert createdEvent.isEqual == self.jsonLogFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.jsonLogFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileEqualityChecked.to_bytes()
        createdEvent = JsonLogFileEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileEqualityChecked)
        assert createdEvent.isEqual == self.jsonLogFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.jsonLogFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.jsonLogFileEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.jsonLogFileEqualityChecked.isEqual = True
        assert self.jsonLogFileEqualityChecked.isEqual == True

        self.jsonLogFileEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileEqualityChecked.isEqual = False
        self.jsonLogFileEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.jsonLogFileEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.jsonLogFileEqualityChecked, "_isEqual", new="bad"):
            assert self.jsonLogFileEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileEqualityChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.jsonLogFileEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = JsonLogFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = JsonLogFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.jsonLogFileEqualityChecked.check_equality(inst1, inst2) == True
        assert self.jsonLogFileEqualityChecked.targetId == 10
        assert self.jsonLogFileEqualityChecked.comparedId == 20
        assert self.jsonLogFileEqualityChecked.isEqual == False

        assert self.jsonLogFileEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.jsonLogFileEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.jsonLogFileEqualityChecked._readOnly = True
        assert self.jsonLogFileEqualityChecked.check_equality(inst1, inst2) == False
        self.jsonLogFileEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileEqualityChecked.update(updateData) == True
        assert self.jsonLogFileEqualityChecked.id == 99
        assert self.jsonLogFileEqualityChecked.isEqual == True
        assert self.jsonLogFileEqualityChecked.comparedId == 88

        assert self.jsonLogFileEqualityChecked.update(False) == False
        assert self.jsonLogFileEqualityChecked.update({"unknownOnly": 123}) == False

        self.jsonLogFileEqualityChecked._readOnly = True
        assert self.jsonLogFileEqualityChecked.update(updateData) == False
        self.jsonLogFileEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileEqualityChecked, 'check_conformity', return_value=False):
            assert self.jsonLogFileEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.jsonLogFileEqualityChecked.from_dict(data) == True
        assert self.jsonLogFileEqualityChecked.isEqual == True

        assert self.jsonLogFileEqualityChecked.from_dict(False) == False
        assert self.jsonLogFileEqualityChecked.from_dict({"bad": "dict"}) == False

        self.jsonLogFileEqualityChecked._readOnly = True
        assert self.jsonLogFileEqualityChecked.from_dict(data) == False
        self.jsonLogFileEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.jsonLogFileEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileEqualityChecked) == "class not conform"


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

        for setTarget in (self.jsonLogFileEqualityChecked.set_target_from_file, self.jsonLogFileEqualityChecked.set_target_from_instance):
            self.jsonLogFileEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileEqualityChecked.targetId == 55
            assert self.jsonLogFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileEqualityChecked.targetClassName == "CustomFile"
            assert self.jsonLogFileEqualityChecked.targetClassId == 12
            assert self.jsonLogFileEqualityChecked.targetClassCode == 0x120
            assert self.jsonLogFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileEqualityChecked.targetFileName == sourceFile.fileName
            assert self.jsonLogFileEqualityChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileEqualityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileEqualityChecked.targetId == 55
            assert self.jsonLogFileEqualityChecked.targetFileSize == sourceFile.fileSize

        self.jsonLogFileEqualityChecked.lock()
        assert self.jsonLogFileEqualityChecked.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileEqualityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileEqualityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileEqualityChecked.update({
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
        assert self.jsonLogFileEqualityChecked.targetFilePath == "data/updated.log"
        assert self.jsonLogFileEqualityChecked.targetFileName == "updated.log"
        assert self.jsonLogFileEqualityChecked.targetFileSize == 88
        assert self.jsonLogFileEqualityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileEqualityChecked.targetId == 43
        assert self.jsonLogFileEqualityChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonLogFileEqualityChecked.checksum

        assert self.jsonLogFileEqualityChecked.check_equality(JsonLogFile(id=9), MainClass(id=9)) == False
        assert self.jsonLogFileEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="json log file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of json log file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file equality checked event_identity",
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
                JsonLogFileEqualityChecked.__init_from_dict__(instance.to_dict()),
                JsonLogFileEqualityChecked.__init_from_json__(instance.to_json()),
                JsonLogFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileEqualityChecked, FileEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, FileEqualityChecked)
        assert isinstance(self.jsonLogFileEqualityChecked, JsonFileEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, JsonFileComparisonEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, JsonFileEqualityChecked)
        assert isinstance(self.jsonLogFileEqualityChecked, LogFileEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, LogFileComparisonEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, LogFileEqualityChecked)
        assert isinstance(self.jsonLogFileEqualityChecked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileEqualityChecked, JsonLogFileComparisonEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileEqualityChecked.set_target_from_file, self.jsonLogFileEqualityChecked.set_target_from_instance):
            self.jsonLogFileEqualityChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileEqualityChecked.targetJsonIsValid == True
            assert self.jsonLogFileEqualityChecked.targetJsonRootType == "lines"
            assert self.jsonLogFileEqualityChecked.targetJsonLength == 2

            checksum = self.jsonLogFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileEqualityChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileEqualityChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileEqualityChecked, attrName, newValue)
            assert getattr(self.jsonLogFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileEqualityChecked, attrName, badValue)

            assert getattr(self.jsonLogFileEqualityChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileEqualityChecked, attrName)
            assert getattr(self.jsonLogFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileEqualityChecked.check_attributes_conformity() == False
            assert self.jsonLogFileEqualityChecked.to_dict() == {}
            assert str(self.jsonLogFileEqualityChecked) == "class not conform"

            setattr(self.jsonLogFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.jsonLogFileEqualityChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileEqualityChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileEqualityChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileEqualityChecked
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

        for setTarget in (self.jsonLogFileEqualityChecked.set_target_from_file, self.jsonLogFileEqualityChecked.set_target_from_instance):
            self.jsonLogFileEqualityChecked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileEqualityChecked.targetLogIsValid == True
            assert self.jsonLogFileEqualityChecked.targetLogEntryCount == 2
            assert self.jsonLogFileEqualityChecked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileEqualityChecked.targetLogIsValid == False
            assert self.jsonLogFileEqualityChecked.targetLogEntryCount == 2
            assert self.jsonLogFileEqualityChecked.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileEqualityChecked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileEqualityChecked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileEqualityChecked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileEqualityChecked, attrName, newValue)
            assert getattr(self.jsonLogFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileEqualityChecked, attrName, badValue)

            assert getattr(self.jsonLogFileEqualityChecked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileEqualityChecked, attrName)
            assert getattr(self.jsonLogFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileEqualityChecked.check_attributes_conformity() == False
            assert self.jsonLogFileEqualityChecked.to_dict() == {}
            assert str(self.jsonLogFileEqualityChecked) == "class not conform"

            setattr(self.jsonLogFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.jsonLogFileEqualityChecked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileEqualityChecked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileEqualityChecked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileEqualityChecked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileEqualityChecked.to_dict()
        checksum = self.jsonLogFileEqualityChecked.checksum

        assert self.jsonLogFileEqualityChecked.update("not_a_dict") == False
        assert self.jsonLogFileEqualityChecked.update({"unknownKey": 1}) == False
        assert self.jsonLogFileEqualityChecked.from_dict("not_a_dict") == False
        assert self.jsonLogFileEqualityChecked.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileEqualityChecked.checksum == checksum

        with mock.patch.object(JsonFileEqualityChecked, "to_dict", return_value=False):
            assert self.jsonLogFileEqualityChecked.to_dict() == {}
        with mock.patch.object(JsonFileEqualityChecked, "from_dict", return_value=False):
            assert self.jsonLogFileEqualityChecked.from_dict(data) == False
        with mock.patch.object(JsonFileEqualityChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileEqualityChecked.check_attributes_conformity() == False

        self.jsonLogFileEqualityChecked.lock()
        assert self.jsonLogFileEqualityChecked.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileEqualityChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.jsonLogFileEqualityChecked.checksum

        for primary, compared in [(File(id=1), JsonLogFile(id=2)), (JsonLogFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.jsonLogFileEqualityChecked.check_equality(primary, compared) == False

        assert self.jsonLogFileEqualityChecked.checksum == checksum
        assert self.jsonLogFileEqualityChecked.check_equality(JsonLogFile(id=1), JsonLogFile(id=2)) == True
        self.jsonLogFileEqualityChecked.lock()
        assert self.jsonLogFileEqualityChecked.check_equality(JsonLogFile(id=1), JsonLogFile(id=2)) == False