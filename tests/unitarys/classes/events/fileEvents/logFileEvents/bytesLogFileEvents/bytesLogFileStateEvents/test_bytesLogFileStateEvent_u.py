"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileStateEvent import *

class Test_bytesLogFileStateEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileStateEvent

            attribute:
                bytesLogFileStateEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stateName
                    oldState
                    newState

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stateName_conformity
                        check_oldState_conformity
                        check_newState_conformity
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
        self.bytesLogFileStateEvent = BytesLogFileStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileStateEvent",
            event="bytes log file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileStateEvent, BytesLogFileStateEvent)
        assert isinstance(self.bytesLogFileStateEvent, ClassStateEvent)
        assert isinstance(self.bytesLogFileStateEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileStateEvent, ClassEvent)
        assert isinstance(self.bytesLogFileStateEvent, Event)
        assert isinstance(self.bytesLogFileStateEvent, MainClass)
        assert isinstance(self.bytesLogFileStateEvent, Exception)

        assert self.bytesLogFileStateEvent.id == 1
        assert self.bytesLogFileStateEvent.stateName == "isActive"
        assert self.bytesLogFileStateEvent.oldState == "False"
        assert self.bytesLogFileStateEvent.newState == "True"
        assert self.bytesLogFileStateEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileStateEvent.targetFileName == "report.log"
        assert self.bytesLogFileStateEvent.targetFileSize == 100
        assert self.bytesLogFileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileStateEvent.targetId == 42
        assert self.bytesLogFileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileStateEvent.eventType == "bytesLogFileStateEvent"
        assert self.bytesLogFileStateEvent.classType == "BytesLogFileStateEvent"
        assert self.bytesLogFileStateEvent.className == "BytesLogFileStateEvent"
        assert self.bytesLogFileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesLogFileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesLogFileStateEvent"
        assert defaultEvent.event == "bytes log file state event"
        assert defaultEvent.classType == "BytesLogFileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesLogFileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileStateEvent.to_dict()
        createdEvent = BytesLogFileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileStateEvent.to_json()
        createdEvent = BytesLogFileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileStateEvent)
        assert createdEvent.stateName == self.bytesLogFileStateEvent.stateName
        assert createdEvent.oldState == self.bytesLogFileStateEvent.oldState
        assert createdEvent.newState == self.bytesLogFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileStateEvent.to_bytes()
        createdEvent = BytesLogFileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileStateEvent)
        assert createdEvent.stateName == self.bytesLogFileStateEvent.stateName
        assert createdEvent.oldState == self.bytesLogFileStateEvent.oldState
        assert createdEvent.newState == self.bytesLogFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.bytesLogFileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.bytesLogFileStateEvent.stateName = "readOnly"
        assert self.bytesLogFileStateEvent.stateName == "readOnly"

        self.bytesLogFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileStateEvent.stateName = "blocked"
        self.bytesLogFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.bytesLogFileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.bytesLogFileStateEvent.oldState = "1"
        assert self.bytesLogFileStateEvent.oldState == "1"

        self.bytesLogFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileStateEvent.oldState = "blocked"
        self.bytesLogFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileStateEvent.oldState = 123

    def test_newState(self):
        assert self.bytesLogFileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.bytesLogFileStateEvent.newState = "3"
        assert self.bytesLogFileStateEvent.newState == "3"

        self.bytesLogFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileStateEvent.newState = "blocked"
        self.bytesLogFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.bytesLogFileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.bytesLogFileStateEvent, "_stateName", new=123):
            assert self.bytesLogFileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.bytesLogFileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.bytesLogFileStateEvent, "_oldState", new=123):
            assert self.bytesLogFileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.bytesLogFileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.bytesLogFileStateEvent, "_newState", new=123):
            assert self.bytesLogFileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileStateEvent.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.bytesLogFileStateEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stateName": "classLevel",
            "oldState": "1",
            "newState": "3",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileStateEvent.update(updateData) == True
        assert self.bytesLogFileStateEvent.id == 99
        assert self.bytesLogFileStateEvent.stateName == "classLevel"
        assert self.bytesLogFileStateEvent.oldState == "1"
        assert self.bytesLogFileStateEvent.newState == "3"
        assert self.bytesLogFileStateEvent.targetId == 88

        assert self.bytesLogFileStateEvent.update(False) == False
        assert self.bytesLogFileStateEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileStateEvent._readOnly = True
        assert self.bytesLogFileStateEvent.update(updateData) == False
        self.bytesLogFileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileStateEvent, 'check_conformity', return_value=False):
            assert self.bytesLogFileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.bytesLogFileStateEvent.from_dict(data) == True
        assert self.bytesLogFileStateEvent.stateName == "priority"
        assert self.bytesLogFileStateEvent.oldState == "0"
        assert self.bytesLogFileStateEvent.newState == "2"

        assert self.bytesLogFileStateEvent.from_dict(False) == False
        assert self.bytesLogFileStateEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileStateEvent._readOnly = True
        assert self.bytesLogFileStateEvent.from_dict(data) == False
        self.bytesLogFileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesLogFileStateEvent, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileStateEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesLogFileStateEvent.set_target_from_file, self.bytesLogFileStateEvent.set_target_from_instance):
            self.bytesLogFileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileStateEvent.targetId == 55
            assert self.bytesLogFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileStateEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileStateEvent.targetClassId == 12
            assert self.bytesLogFileStateEvent.targetClassCode == 0x120
            assert self.bytesLogFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileStateEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileStateEvent.targetId == 55
            assert self.bytesLogFileStateEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileStateEvent.lock()
        assert self.bytesLogFileStateEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileStateEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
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
        assert self.bytesLogFileStateEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileStateEvent.targetFileName == "updated.log"
        assert self.bytesLogFileStateEvent.targetFileSize == 88
        assert self.bytesLogFileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileStateEvent.targetId == 43
        assert self.bytesLogFileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileStateEvent, attrName, new=badValue):
                assert self.bytesLogFileStateEvent.check_attributes_conformity() == False
                assert self.bytesLogFileStateEvent.to_dict() == {}
                assert str(self.bytesLogFileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileStateEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes log file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of bytes log file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file state event_identity",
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
                BytesLogFileStateEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileStateEvent.__init_from_json__(instance.to_json()),
                BytesLogFileStateEvent.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileStateEvent, FileEvent)
        assert isinstance(self.bytesLogFileStateEvent, FileStateEvent)
        assert isinstance(self.bytesLogFileStateEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileStateEvent, BytesFileStateEvent)
        assert isinstance(self.bytesLogFileStateEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileStateEvent, LogFileStateEvent)
        assert isinstance(self.bytesLogFileStateEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileStateEvent.set_target_from_file, self.bytesLogFileStateEvent.set_target_from_instance):
            self.bytesLogFileStateEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileStateEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileStateEvent.targetBytesFormat == "png"
            assert self.bytesLogFileStateEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileStateEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileStateEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileStateEvent, attrName, newValue)
            assert getattr(self.bytesLogFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileStateEvent, attrName, badValue)

            assert getattr(self.bytesLogFileStateEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileStateEvent, attrName)
            assert getattr(self.bytesLogFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileStateEvent.check_attributes_conformity() == False
            assert self.bytesLogFileStateEvent.to_dict() == {}
            assert str(self.bytesLogFileStateEvent) == "class not conform"

            setattr(self.bytesLogFileStateEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileStateEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileStateEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileStateEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileStateEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.bytesLogFileStateEvent.set_target_from_file, self.bytesLogFileStateEvent.set_target_from_instance):
            self.bytesLogFileStateEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileStateEvent.targetLogIsValid == True
            assert self.bytesLogFileStateEvent.targetLogEntryCount == 2
            assert self.bytesLogFileStateEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileStateEvent.targetLogIsValid == False
            assert self.bytesLogFileStateEvent.targetLogEntryCount == 2
            assert self.bytesLogFileStateEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileStateEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileStateEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileStateEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileStateEvent, attrName, newValue)
            assert getattr(self.bytesLogFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileStateEvent, attrName, badValue)

            assert getattr(self.bytesLogFileStateEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileStateEvent, attrName)
            assert getattr(self.bytesLogFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileStateEvent.check_attributes_conformity() == False
            assert self.bytesLogFileStateEvent.to_dict() == {}
            assert str(self.bytesLogFileStateEvent) == "class not conform"

            setattr(self.bytesLogFileStateEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileStateEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileStateEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileStateEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileStateEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileStateEvent.to_dict()
        checksum = self.bytesLogFileStateEvent.checksum

        assert self.bytesLogFileStateEvent.update("not_a_dict") == False
        assert self.bytesLogFileStateEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileStateEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileStateEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileStateEvent.checksum == checksum

        with mock.patch.object(BytesFileStateEvent, "to_dict", return_value=False):
            assert self.bytesLogFileStateEvent.to_dict() == {}
        with mock.patch.object(BytesFileStateEvent, "from_dict", return_value=False):
            assert self.bytesLogFileStateEvent.from_dict(data) == False
        with mock.patch.object(BytesFileStateEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileStateEvent.check_attributes_conformity() == False

        self.bytesLogFileStateEvent.lock()
        assert self.bytesLogFileStateEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileStateEvent.from_dict(data) == False