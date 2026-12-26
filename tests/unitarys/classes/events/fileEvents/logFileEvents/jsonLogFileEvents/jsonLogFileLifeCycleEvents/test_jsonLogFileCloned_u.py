"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileCloned import *

class Test_jsonLogFileCloned_u(unittest.TestCase):
    """
        testing class of the JsonLogFileCloned

            attribute:
                jsonLogFileCloned: class to test

            test list:
                class conformity
                creation

                properties:
                    cloneId
                    cloneUuid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_cloneId_conformity
                        check_cloneUuid_conformity
                        check_attributes_conformity

                    set methods:
                        set_clone_from_instance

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
        self.jsonLogFileCloned = JsonLogFileCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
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
            event="json log file cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileCloned, JsonLogFileCloned)
        assert isinstance(self.jsonLogFileCloned, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileCloned, ClassLifeCycleEvent)
        assert isinstance(self.jsonLogFileCloned, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileCloned, ClassEvent)
        assert isinstance(self.jsonLogFileCloned, Event)
        assert isinstance(self.jsonLogFileCloned, MainClass)
        assert isinstance(self.jsonLogFileCloned, Exception)

        assert self.jsonLogFileCloned.id == 1
        assert self.jsonLogFileCloned.cloneId == 99
        assert self.jsonLogFileCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.jsonLogFileCloned.targetFilePath == "data/report.log"
        assert self.jsonLogFileCloned.targetFileName == "report.log"
        assert self.jsonLogFileCloned.targetFileSize == 100
        assert self.jsonLogFileCloned.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileCloned.targetId == 42
        assert self.jsonLogFileCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileCloned.targetClassName == "TestTargetFile"
        assert self.jsonLogFileCloned.targetClassId == 10
        assert self.jsonLogFileCloned.targetClassCode == 0x100
        assert self.jsonLogFileCloned.eventType == "jsonLogFileLifeCycleEvent"
        assert self.jsonLogFileCloned.event == "json log file cloned"
        assert self.jsonLogFileCloned.classType == "JsonLogFileCloned"
        assert self.jsonLogFileCloned.className == "JsonLogFileCloned"
        assert self.jsonLogFileCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCloned = JsonLogFileCloned(readOnly=False)
        assert defaultFileCloned.id == 0
        assert defaultFileCloned.cloneId == 0
        assert defaultFileCloned.cloneUuid == ""
        assert defaultFileCloned.targetId == 0
        assert defaultFileCloned.targetClassUuid == ""
        assert defaultFileCloned.eventType == "jsonLogFileLifeCycleEvent"
        assert defaultFileCloned.event == "json log file cloned"
        assert defaultFileCloned.classType == "JsonLogFileCloned"
        assert defaultFileCloned.className == "JsonLogFileCloned"
        assert defaultFileCloned.isConform == True

        with self.assertRaises(JsonLogFileCloned):
            raise defaultFileCloned
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassEvent):
            raise defaultFileCloned
        with self.assertRaises(Event):
            raise defaultFileCloned

        with self.assertRaises(TypeError):
            JsonLogFileCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            JsonLogFileCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileCloned.to_dict()
        createdEvent = JsonLogFileCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "jsonLogFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileCloned.to_json()
        createdEvent = JsonLogFileCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonLogFileCloned.id
        assert createdEvent.cloneId == self.jsonLogFileCloned.cloneId
        assert createdEvent.cloneUuid == self.jsonLogFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileCloned.to_bytes()
        createdEvent = JsonLogFileCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonLogFileCloned.id
        assert createdEvent.cloneId == self.jsonLogFileCloned.cloneId
        assert createdEvent.cloneUuid == self.jsonLogFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.jsonLogFileCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.jsonLogFileCloned.cloneId = 150
        assert self.jsonLogFileCloned.cloneId == 150

        self.jsonLogFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileCloned.cloneId = 200
        self.jsonLogFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.jsonLogFileCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.jsonLogFileCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.jsonLogFileCloned.cloneUuid == "new-clone-uuid-9999"

        self.jsonLogFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileCloned.cloneUuid = "blocked"
        self.jsonLogFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.jsonLogFileCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.jsonLogFileCloned, "_cloneId", new="bad"):
            assert self.jsonLogFileCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.jsonLogFileCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.jsonLogFileCloned, "_cloneUuid", new=123):
            assert self.jsonLogFileCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileCloned.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileCloned.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileCloned, 'check_cloneId_conformity', return_value=False):
            assert self.jsonLogFileCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = JsonLogFile(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.jsonLogFileCloned.set_clone_from_instance(clonedObj) == True
        assert self.jsonLogFileCloned.cloneId == 202
        assert self.jsonLogFileCloned.cloneUuid == clonedObj.uuid

        assert self.jsonLogFileCloned.set_clone_from_instance("not_a_mainclass") == False

        self.jsonLogFileCloned._readOnly = True
        assert self.jsonLogFileCloned.set_clone_from_instance(clonedObj) == False
        self.jsonLogFileCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileCloned.update(updateData) == True
        assert self.jsonLogFileCloned.id == 99
        assert self.jsonLogFileCloned.cloneId == 303
        assert self.jsonLogFileCloned.cloneUuid == "updated-clone-uuid"
        assert self.jsonLogFileCloned.targetId == 88

        assert self.jsonLogFileCloned.update(False) == False
        assert self.jsonLogFileCloned.update({"unknownOnly": 123}) == False

        self.jsonLogFileCloned._readOnly = True
        assert self.jsonLogFileCloned.update(updateData) == False
        self.jsonLogFileCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileCloned, 'check_conformity', return_value=False):
            assert self.jsonLogFileCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.jsonLogFileCloned.from_dict(data) == True
        assert self.jsonLogFileCloned.cloneId == 404
        assert self.jsonLogFileCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.jsonLogFileCloned.from_dict(False) == False
        assert self.jsonLogFileCloned.from_dict({"bad": "dict"}) == False

        self.jsonLogFileCloned._readOnly = True
        assert self.jsonLogFileCloned.from_dict(data) == False
        self.jsonLogFileCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonLogFileCloned, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileCloned) == "class not conform"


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

        for setTarget in (self.jsonLogFileCloned.set_target_from_file, self.jsonLogFileCloned.set_target_from_instance):
            self.jsonLogFileCloned.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCloned.targetId == 55
            assert self.jsonLogFileCloned.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCloned.targetClassName == "CustomFile"
            assert self.jsonLogFileCloned.targetClassId == 12
            assert self.jsonLogFileCloned.targetClassCode == 0x120
            assert self.jsonLogFileCloned.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCloned.targetFileName == sourceFile.fileName
            assert self.jsonLogFileCloned.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileCloned.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileCloned.targetId == 55
            assert self.jsonLogFileCloned.targetFileSize == sourceFile.fileSize

        self.jsonLogFileCloned.lock()
        assert self.jsonLogFileCloned.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileCloned.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileCloned.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileCloned.update({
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
        assert self.jsonLogFileCloned.targetFilePath == "data/updated.log"
        assert self.jsonLogFileCloned.targetFileName == "updated.log"
        assert self.jsonLogFileCloned.targetFileSize == 88
        assert self.jsonLogFileCloned.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileCloned.targetId == 43
        assert self.jsonLogFileCloned.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonLogFileCloned.checksum

        assert self.jsonLogFileCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.jsonLogFileCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            event="json log file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of json log file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file cloned event_identity",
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
                JsonLogFileCloned.__init_from_dict__(instance.to_dict()),
                JsonLogFileCloned.__init_from_json__(instance.to_json()),
                JsonLogFileCloned.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileCloned, FileEvent)
        assert isinstance(self.jsonLogFileCloned, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileCloned, FileCloned)
        assert isinstance(self.jsonLogFileCloned, JsonFileEvent)
        assert isinstance(self.jsonLogFileCloned, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileCloned, JsonFileCloned)
        assert isinstance(self.jsonLogFileCloned, LogFileEvent)
        assert isinstance(self.jsonLogFileCloned, LogFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileCloned, LogFileCloned)
        assert isinstance(self.jsonLogFileCloned, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileCloned, JsonLogFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileCloned.set_target_from_file, self.jsonLogFileCloned.set_target_from_instance):
            self.jsonLogFileCloned.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCloned.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCloned.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCloned.targetJsonIsValid == True
            assert self.jsonLogFileCloned.targetJsonRootType == "lines"
            assert self.jsonLogFileCloned.targetJsonLength == 2

            checksum = self.jsonLogFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileCloned.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileCloned()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileCloned(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileCloned(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileCloned(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileCloned, attrName, newValue)
            assert getattr(self.jsonLogFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileCloned, attrName, badValue)

            assert getattr(self.jsonLogFileCloned, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileCloned, attrName)
            assert getattr(self.jsonLogFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileCloned, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileCloned, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileCloned.check_attributes_conformity() == False
            assert self.jsonLogFileCloned.to_dict() == {}
            assert str(self.jsonLogFileCloned) == "class not conform"

            setattr(self.jsonLogFileCloned, f"_{attrName}", goodValue)
            assert self.jsonLogFileCloned.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileCloned.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileCloned.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileCloned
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

        for setTarget in (self.jsonLogFileCloned.set_target_from_file, self.jsonLogFileCloned.set_target_from_instance):
            self.jsonLogFileCloned.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileCloned.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileCloned.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileCloned.targetLogIsValid == True
            assert self.jsonLogFileCloned.targetLogEntryCount == 2
            assert self.jsonLogFileCloned.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileCloned.targetLogIsValid == False
            assert self.jsonLogFileCloned.targetLogEntryCount == 2
            assert self.jsonLogFileCloned.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileCloned.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileCloned()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileCloned(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileCloned(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileCloned(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileCloned, attrName, newValue)
            assert getattr(self.jsonLogFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileCloned, attrName, badValue)

            assert getattr(self.jsonLogFileCloned, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileCloned, attrName)
            assert getattr(self.jsonLogFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileCloned, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileCloned, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileCloned.check_attributes_conformity() == False
            assert self.jsonLogFileCloned.to_dict() == {}
            assert str(self.jsonLogFileCloned) == "class not conform"

            setattr(self.jsonLogFileCloned, f"_{attrName}", goodValue)
            assert self.jsonLogFileCloned.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileCloned.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileCloned.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileCloned
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileCloned.to_dict()
        checksum = self.jsonLogFileCloned.checksum

        assert self.jsonLogFileCloned.update("not_a_dict") == False
        assert self.jsonLogFileCloned.update({"unknownKey": 1}) == False
        assert self.jsonLogFileCloned.from_dict("not_a_dict") == False
        assert self.jsonLogFileCloned.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileCloned.checksum == checksum

        with mock.patch.object(JsonFileCloned, "to_dict", return_value=False):
            assert self.jsonLogFileCloned.to_dict() == {}
        with mock.patch.object(JsonFileCloned, "from_dict", return_value=False):
            assert self.jsonLogFileCloned.from_dict(data) == False
        with mock.patch.object(JsonFileCloned, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileCloned.check_attributes_conformity() == False

        self.jsonLogFileCloned.lock()
        assert self.jsonLogFileCloned.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileCloned.from_dict(data) == False


    def test_basic_file_clone_is_refused(self):
        checksum = self.jsonLogFileCloned.checksum
        assert self.jsonLogFileCloned.set_clone_from_instance(File(id=2)) == False
        assert self.jsonLogFileCloned.checksum == checksum

        assert self.jsonLogFileCloned.set_clone_from_instance(JsonLogFile(id=2)) == True
        assert self.jsonLogFileCloned.cloneId == 2
        self.jsonLogFileCloned.lock()
        assert self.jsonLogFileCloned.set_clone_from_instance(JsonLogFile(id=3)) == False