"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileDiffChecked import *

class Test_jsonLogFileDiffChecked_u(unittest.TestCase):
    """
        testing class of the JsonLogFileDiffChecked

            attribute:
                jsonLogFileDiffChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    differences
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_differences_conformity
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        compare_instances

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
        self.jsonLogFileDiffChecked = JsonLogFileDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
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
            event="json log file diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDiffCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileDiffChecked, JsonLogFileDiffChecked)
        assert isinstance(self.jsonLogFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.jsonLogFileDiffChecked, ClassComparisonEvent)
        assert isinstance(self.jsonLogFileDiffChecked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileDiffChecked, ClassEvent)
        assert isinstance(self.jsonLogFileDiffChecked, Event)
        assert isinstance(self.jsonLogFileDiffChecked, MainClass)
        assert isinstance(self.jsonLogFileDiffChecked, Exception)

        assert self.jsonLogFileDiffChecked.id == 1
        assert self.jsonLogFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.jsonLogFileDiffChecked.isEqual == False
        assert self.jsonLogFileDiffChecked.comparedId == 99
        assert self.jsonLogFileDiffChecked.targetFilePath == "data/report.log"
        assert self.jsonLogFileDiffChecked.targetFileName == "report.log"
        assert self.jsonLogFileDiffChecked.targetFileSize == 100
        assert self.jsonLogFileDiffChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileDiffChecked.targetId == 42
        assert self.jsonLogFileDiffChecked.eventType == "jsonLogFileComparisonEvent"
        assert self.jsonLogFileDiffChecked.classType == "JsonLogFileDiffChecked"
        assert self.jsonLogFileDiffChecked.className == "JsonLogFileDiffChecked"
        assert self.jsonLogFileDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileComparisonEvent"
        assert defaultEvt.event == "json log file diff checked"
        assert defaultEvt.classType == "JsonLogFileDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileDiffChecked):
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
            JsonLogFileDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileDiffChecked.to_dict()
        createdEvent = JsonLogFileDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileDiffChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileDiffChecked.to_json()
        createdEvent = JsonLogFileDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileDiffChecked)
        assert createdEvent.differences == self.jsonLogFileDiffChecked.differences
        assert createdEvent.isEqual == self.jsonLogFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileDiffChecked.to_bytes()
        createdEvent = JsonLogFileDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileDiffChecked)
        assert createdEvent.differences == self.jsonLogFileDiffChecked.differences
        assert createdEvent.isEqual == self.jsonLogFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.jsonLogFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.jsonLogFileDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.jsonLogFileDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.jsonLogFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileDiffChecked.differences = {}
        self.jsonLogFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.jsonLogFileDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.jsonLogFileDiffChecked.isEqual = True
        assert self.jsonLogFileDiffChecked.isEqual == True

        self.jsonLogFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileDiffChecked.isEqual = False
        self.jsonLogFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.jsonLogFileDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.jsonLogFileDiffChecked, "_differences", new="bad"):
            assert self.jsonLogFileDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.jsonLogFileDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.jsonLogFileDiffChecked, "_isEqual", new="bad"):
            assert self.jsonLogFileDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileDiffChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileDiffChecked.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.jsonLogFileDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = JsonLogFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = JsonLogFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.jsonLogFileDiffChecked.compare_instances(inst1, inst2) == True
        assert self.jsonLogFileDiffChecked.targetId == 10
        assert self.jsonLogFileDiffChecked.comparedId == 20
        assert self.jsonLogFileDiffChecked.isEqual == False
        assert self.jsonLogFileDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.jsonLogFileDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.jsonLogFileDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.jsonLogFileDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.jsonLogFileDiffChecked._readOnly = True
        assert self.jsonLogFileDiffChecked.compare_instances(inst1, inst2) == False
        self.jsonLogFileDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileDiffChecked.update(updateData) == True
        assert self.jsonLogFileDiffChecked.id == 99
        assert self.jsonLogFileDiffChecked.differences == {}
        assert self.jsonLogFileDiffChecked.isEqual == True
        assert self.jsonLogFileDiffChecked.comparedId == 88

        assert self.jsonLogFileDiffChecked.update(False) == False
        assert self.jsonLogFileDiffChecked.update({"unknownOnly": 123}) == False

        self.jsonLogFileDiffChecked._readOnly = True
        assert self.jsonLogFileDiffChecked.update(updateData) == False
        self.jsonLogFileDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileDiffChecked, 'check_conformity', return_value=False):
            assert self.jsonLogFileDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.jsonLogFileDiffChecked.from_dict(data) == True
        assert self.jsonLogFileDiffChecked.differences == {}
        assert self.jsonLogFileDiffChecked.isEqual == True

        assert self.jsonLogFileDiffChecked.from_dict(False) == False
        assert self.jsonLogFileDiffChecked.from_dict({"bad": "dict"}) == False

        self.jsonLogFileDiffChecked._readOnly = True
        assert self.jsonLogFileDiffChecked.from_dict(data) == False
        self.jsonLogFileDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.jsonLogFileDiffChecked, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileDiffChecked) == "class not conform"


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

        for setTarget in (self.jsonLogFileDiffChecked.set_target_from_file, self.jsonLogFileDiffChecked.set_target_from_instance):
            self.jsonLogFileDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDiffChecked.targetId == 55
            assert self.jsonLogFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDiffChecked.targetClassName == "CustomFile"
            assert self.jsonLogFileDiffChecked.targetClassId == 12
            assert self.jsonLogFileDiffChecked.targetClassCode == 0x120
            assert self.jsonLogFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDiffChecked.targetFileName == sourceFile.fileName
            assert self.jsonLogFileDiffChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileDiffChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileDiffChecked.targetId == 55
            assert self.jsonLogFileDiffChecked.targetFileSize == sourceFile.fileSize

        self.jsonLogFileDiffChecked.lock()
        assert self.jsonLogFileDiffChecked.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileDiffChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileDiffChecked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileDiffChecked.update({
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
        assert self.jsonLogFileDiffChecked.targetFilePath == "data/updated.log"
        assert self.jsonLogFileDiffChecked.targetFileName == "updated.log"
        assert self.jsonLogFileDiffChecked.targetFileSize == 88
        assert self.jsonLogFileDiffChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileDiffChecked.targetId == 43
        assert self.jsonLogFileDiffChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonLogFileDiffChecked.checksum

        assert self.jsonLogFileDiffChecked.compare_instances(JsonLogFile(id=9), MainClass(id=9)) == False
        assert self.jsonLogFileDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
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
            event="json log file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of json log file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file diff checked event_identity",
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
                JsonLogFileDiffChecked.__init_from_dict__(instance.to_dict()),
                JsonLogFileDiffChecked.__init_from_json__(instance.to_json()),
                JsonLogFileDiffChecked.__init_from_bytes__(instance.to_bytes())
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

        assert instance.differences is instance.differences
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_differences(self):
        data = {"audit": {"history": [1]}}
        instance = JsonLogFileDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonLogFileDiffChecked, FileEvent)
        assert isinstance(self.jsonLogFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.jsonLogFileDiffChecked, FileDiffChecked)
        assert isinstance(self.jsonLogFileDiffChecked, JsonFileEvent)
        assert isinstance(self.jsonLogFileDiffChecked, JsonFileComparisonEvent)
        assert isinstance(self.jsonLogFileDiffChecked, JsonFileDiffChecked)
        assert isinstance(self.jsonLogFileDiffChecked, LogFileEvent)
        assert isinstance(self.jsonLogFileDiffChecked, LogFileComparisonEvent)
        assert isinstance(self.jsonLogFileDiffChecked, LogFileDiffChecked)
        assert isinstance(self.jsonLogFileDiffChecked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileDiffChecked, JsonLogFileComparisonEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileDiffChecked.set_target_from_file, self.jsonLogFileDiffChecked.set_target_from_instance):
            self.jsonLogFileDiffChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDiffChecked.targetJsonIsValid == True
            assert self.jsonLogFileDiffChecked.targetJsonRootType == "lines"
            assert self.jsonLogFileDiffChecked.targetJsonLength == 2

            checksum = self.jsonLogFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileDiffChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileDiffChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileDiffChecked, attrName, newValue)
            assert getattr(self.jsonLogFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileDiffChecked, attrName, badValue)

            assert getattr(self.jsonLogFileDiffChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileDiffChecked, attrName)
            assert getattr(self.jsonLogFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileDiffChecked.check_attributes_conformity() == False
            assert self.jsonLogFileDiffChecked.to_dict() == {}
            assert str(self.jsonLogFileDiffChecked) == "class not conform"

            setattr(self.jsonLogFileDiffChecked, f"_{attrName}", goodValue)
            assert self.jsonLogFileDiffChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileDiffChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileDiffChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileDiffChecked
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

        for setTarget in (self.jsonLogFileDiffChecked.set_target_from_file, self.jsonLogFileDiffChecked.set_target_from_instance):
            self.jsonLogFileDiffChecked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDiffChecked.targetLogIsValid == True
            assert self.jsonLogFileDiffChecked.targetLogEntryCount == 2
            assert self.jsonLogFileDiffChecked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileDiffChecked.targetLogIsValid == False
            assert self.jsonLogFileDiffChecked.targetLogEntryCount == 2
            assert self.jsonLogFileDiffChecked.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileDiffChecked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileDiffChecked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileDiffChecked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileDiffChecked, attrName, newValue)
            assert getattr(self.jsonLogFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileDiffChecked, attrName, badValue)

            assert getattr(self.jsonLogFileDiffChecked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileDiffChecked, attrName)
            assert getattr(self.jsonLogFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileDiffChecked.check_attributes_conformity() == False
            assert self.jsonLogFileDiffChecked.to_dict() == {}
            assert str(self.jsonLogFileDiffChecked) == "class not conform"

            setattr(self.jsonLogFileDiffChecked, f"_{attrName}", goodValue)
            assert self.jsonLogFileDiffChecked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileDiffChecked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileDiffChecked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileDiffChecked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileDiffChecked.to_dict()
        checksum = self.jsonLogFileDiffChecked.checksum

        assert self.jsonLogFileDiffChecked.update("not_a_dict") == False
        assert self.jsonLogFileDiffChecked.update({"unknownKey": 1}) == False
        assert self.jsonLogFileDiffChecked.from_dict("not_a_dict") == False
        assert self.jsonLogFileDiffChecked.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileDiffChecked.checksum == checksum

        with mock.patch.object(JsonFileDiffChecked, "to_dict", return_value=False):
            assert self.jsonLogFileDiffChecked.to_dict() == {}
        with mock.patch.object(JsonFileDiffChecked, "from_dict", return_value=False):
            assert self.jsonLogFileDiffChecked.from_dict(data) == False
        with mock.patch.object(JsonFileDiffChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileDiffChecked.check_attributes_conformity() == False

        self.jsonLogFileDiffChecked.lock()
        assert self.jsonLogFileDiffChecked.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileDiffChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.jsonLogFileDiffChecked.checksum

        for primary, compared in [(File(id=1), JsonLogFile(id=2)), (JsonLogFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.jsonLogFileDiffChecked.compare_instances(primary, compared) == False

        assert self.jsonLogFileDiffChecked.checksum == checksum
        assert self.jsonLogFileDiffChecked.compare_instances(JsonLogFile(id=1), JsonLogFile(id=2)) == True
        self.jsonLogFileDiffChecked.lock()
        assert self.jsonLogFileDiffChecked.compare_instances(JsonLogFile(id=1), JsonLogFile(id=2)) == False