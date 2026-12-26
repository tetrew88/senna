"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileMetadataEvent import *

class Test_logFileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the LogFileMetadataEvent

            attribute:
                logFileMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
                        check_attributes_conformity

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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.logFileMetadataEvent = LogFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="logFileMetadataEvent",
            event="log file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileMetadataEvent, LogFileMetadataEvent)
        assert isinstance(self.logFileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.logFileMetadataEvent, LogFileEvent)
        assert isinstance(self.logFileMetadataEvent, ClassEvent)
        assert isinstance(self.logFileMetadataEvent, Event)
        assert isinstance(self.logFileMetadataEvent, MainClass)
        assert isinstance(self.logFileMetadataEvent, Exception)

        assert self.logFileMetadataEvent.id == 1
        assert self.logFileMetadataEvent.metadataField == "extraData"
        assert self.logFileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.logFileMetadataEvent.targetFilePath == "data/report.log"
        assert self.logFileMetadataEvent.targetFileName == "report.log"
        assert self.logFileMetadataEvent.targetFileSize == 100
        assert self.logFileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileMetadataEvent.targetId == 42
        assert self.logFileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileMetadataEvent.eventType == "logFileMetadataEvent"
        assert self.logFileMetadataEvent.classType == "LogFileMetadataEvent"
        assert self.logFileMetadataEvent.className == "LogFileMetadataEvent"
        assert self.logFileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = LogFileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "logFileMetadataEvent"
        assert defaultEvent.event == "log file metadata event"
        assert defaultEvent.classType == "LogFileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(LogFileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(LogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            LogFileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            LogFileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            LogFileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileMetadataEvent.to_dict()
        createdEvent = LogFileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileMetadataEvent.to_json()
        createdEvent = LogFileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileMetadataEvent)
        assert createdEvent.metadataField == self.logFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.logFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileMetadataEvent.to_bytes()
        createdEvent = LogFileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileMetadataEvent)
        assert createdEvent.metadataField == self.logFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.logFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.logFileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.logFileMetadataEvent.metadataField = "description"
        assert self.logFileMetadataEvent.metadataField == "description"

        self.logFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileMetadataEvent.metadataField = "blocked"
        self.logFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.logFileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.logFileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.logFileMetadataEvent.modifiedKeys == ["host", "port"]

        self.logFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileMetadataEvent.modifiedKeys = ["blocked"]
        self.logFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.logFileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.logFileMetadataEvent, "_metadataField", new=123):
            assert self.logFileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.logFileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.logFileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.logFileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.logFileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.logFileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.logFileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.logFileMetadataEvent.update(updateData) == True
        assert self.logFileMetadataEvent.id == 99
        assert self.logFileMetadataEvent.metadataField == "sourceName"
        assert self.logFileMetadataEvent.modifiedKeys == ["origin"]
        assert self.logFileMetadataEvent.targetId == 88

        assert self.logFileMetadataEvent.update(False) == False
        assert self.logFileMetadataEvent.update({"unknownOnly": 123}) == False

        self.logFileMetadataEvent._readOnly = True
        assert self.logFileMetadataEvent.update(updateData) == False
        self.logFileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.logFileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.logFileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.logFileMetadataEvent, 'check_conformity', return_value=False):
            assert self.logFileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.logFileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.logFileMetadataEvent.from_dict(data) == True
        assert self.logFileMetadataEvent.metadataField == "description"
        assert self.logFileMetadataEvent.modifiedKeys == ["summary"]

        assert self.logFileMetadataEvent.from_dict(False) == False
        assert self.logFileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.logFileMetadataEvent._readOnly = True
        assert self.logFileMetadataEvent.from_dict(data) == False
        self.logFileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.logFileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.logFileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.logFileMetadataEvent) == "class not conform"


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

        for setTarget in (self.logFileMetadataEvent.set_target_from_file, self.logFileMetadataEvent.set_target_from_instance):
            self.logFileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileMetadataEvent.targetId == 55
            assert self.logFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileMetadataEvent.targetClassName == "CustomFile"
            assert self.logFileMetadataEvent.targetClassId == 12
            assert self.logFileMetadataEvent.targetClassCode == 0x120
            assert self.logFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.logFileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.logFileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.logFileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileMetadataEvent.targetId == 55
            assert self.logFileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.logFileMetadataEvent.lock()
        assert self.logFileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.logFileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileMetadataEvent.update({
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
        assert self.logFileMetadataEvent.targetFilePath == "data/updated.log"
        assert self.logFileMetadataEvent.targetFileName == "updated.log"
        assert self.logFileMetadataEvent.targetFileSize == 88
        assert self.logFileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileMetadataEvent.targetId == 43
        assert self.logFileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            LogFileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            LogFileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            LogFileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.logFileMetadataEvent, attrName, new=badValue):
                assert self.logFileMetadataEvent.check_attributes_conformity() == False
                assert self.logFileMetadataEvent.to_dict() == {}
                assert str(self.logFileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.logFileMetadataEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataEvent_identity",
            event="log file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of log file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file metadata event_identity",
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
                LogFileMetadataEvent.__init_from_dict__(instance.to_dict()),
                LogFileMetadataEvent.__init_from_json__(instance.to_json()),
                LogFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = LogFileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileMetadataEvent, FileEvent)
        assert isinstance(self.logFileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.logFileMetadataEvent, LogFileEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileMetadataEvent.set_target_from_file, self.logFileMetadataEvent.set_target_from_instance):
            self.logFileMetadataEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.logFileMetadataEvent.targetLogIsValid == True
            assert self.logFileMetadataEvent.targetLogEntryCount == 2
            assert self.logFileMetadataEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileMetadataEvent.targetLogIsValid == False
            assert self.logFileMetadataEvent.targetLogEntryCount == 2
            assert self.logFileMetadataEvent.targetLogDamagedLineCount == 1

            checksum = self.logFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.logFileMetadataEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileMetadataEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileMetadataEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileMetadataEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileMetadataEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileMetadataEvent, attrName, newValue)
            assert getattr(self.logFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileMetadataEvent, attrName, badValue)

            assert getattr(self.logFileMetadataEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileMetadataEvent, attrName)
            assert getattr(self.logFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.logFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.logFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.logFileMetadataEvent.check_attributes_conformity() == False
            assert self.logFileMetadataEvent.to_dict() == {}
            assert str(self.logFileMetadataEvent) == "class not conform"

            setattr(self.logFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.logFileMetadataEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileMetadataEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileMetadataEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileMetadataEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileMetadataEvent.to_dict()
        checksum = self.logFileMetadataEvent.checksum

        assert self.logFileMetadataEvent.update("not_a_dict") == False
        assert self.logFileMetadataEvent.update({"unknownKey": 1}) == False
        assert self.logFileMetadataEvent.from_dict("not_a_dict") == False
        assert self.logFileMetadataEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileMetadataEvent.checksum == checksum

        with mock.patch.object(FileMetadataEvent, "to_dict", return_value=False):
            assert self.logFileMetadataEvent.to_dict() == {}
        with mock.patch.object(FileMetadataEvent, "from_dict", return_value=False):
            assert self.logFileMetadataEvent.from_dict(data) == False
        with mock.patch.object(FileMetadataEvent, "check_attributes_conformity", return_value=False):
            assert self.logFileMetadataEvent.check_attributes_conformity() == False

        self.logFileMetadataEvent.lock()
        assert self.logFileMetadataEvent.update({"targetLogIsValid": False}) == False
        assert self.logFileMetadataEvent.from_dict(data) == False