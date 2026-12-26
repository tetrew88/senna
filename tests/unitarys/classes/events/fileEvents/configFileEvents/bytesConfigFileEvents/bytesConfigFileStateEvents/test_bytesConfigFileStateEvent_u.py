"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileStateEvent import *

class Test_bytesConfigFileStateEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileStateEvent

            attribute:
                bytesConfigFileStateEvent: class to test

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
        self.bytesConfigFileStateEvent = BytesConfigFileStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileStateEvent",
            event="bytes config file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileStateEvent",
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
        assert isinstance(self.bytesConfigFileStateEvent, BytesConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileStateEvent, ClassStateEvent)
        assert isinstance(self.bytesConfigFileStateEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileStateEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileStateEvent, Event)
        assert isinstance(self.bytesConfigFileStateEvent, MainClass)
        assert isinstance(self.bytesConfigFileStateEvent, Exception)

        assert self.bytesConfigFileStateEvent.id == 1
        assert self.bytesConfigFileStateEvent.stateName == "isActive"
        assert self.bytesConfigFileStateEvent.oldState == "False"
        assert self.bytesConfigFileStateEvent.newState == "True"
        assert self.bytesConfigFileStateEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileStateEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileStateEvent.targetFileSize == 100
        assert self.bytesConfigFileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileStateEvent.targetId == 42
        assert self.bytesConfigFileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileStateEvent.eventType == "bytesConfigFileStateEvent"
        assert self.bytesConfigFileStateEvent.classType == "BytesConfigFileStateEvent"
        assert self.bytesConfigFileStateEvent.className == "BytesConfigFileStateEvent"
        assert self.bytesConfigFileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesConfigFileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesConfigFileStateEvent"
        assert defaultEvent.event == "bytes config file state event"
        assert defaultEvent.classType == "BytesConfigFileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesConfigFileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileStateEvent.to_dict()
        createdEvent = BytesConfigFileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileStateEvent.to_json()
        createdEvent = BytesConfigFileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileStateEvent)
        assert createdEvent.stateName == self.bytesConfigFileStateEvent.stateName
        assert createdEvent.oldState == self.bytesConfigFileStateEvent.oldState
        assert createdEvent.newState == self.bytesConfigFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileStateEvent.to_bytes()
        createdEvent = BytesConfigFileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileStateEvent)
        assert createdEvent.stateName == self.bytesConfigFileStateEvent.stateName
        assert createdEvent.oldState == self.bytesConfigFileStateEvent.oldState
        assert createdEvent.newState == self.bytesConfigFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.bytesConfigFileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.bytesConfigFileStateEvent.stateName = "readOnly"
        assert self.bytesConfigFileStateEvent.stateName == "readOnly"

        self.bytesConfigFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileStateEvent.stateName = "blocked"
        self.bytesConfigFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.bytesConfigFileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.bytesConfigFileStateEvent.oldState = "1"
        assert self.bytesConfigFileStateEvent.oldState == "1"

        self.bytesConfigFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileStateEvent.oldState = "blocked"
        self.bytesConfigFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileStateEvent.oldState = 123

    def test_newState(self):
        assert self.bytesConfigFileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.bytesConfigFileStateEvent.newState = "3"
        assert self.bytesConfigFileStateEvent.newState == "3"

        self.bytesConfigFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileStateEvent.newState = "blocked"
        self.bytesConfigFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.bytesConfigFileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.bytesConfigFileStateEvent, "_stateName", new=123):
            assert self.bytesConfigFileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.bytesConfigFileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.bytesConfigFileStateEvent, "_oldState", new=123):
            assert self.bytesConfigFileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.bytesConfigFileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.bytesConfigFileStateEvent, "_newState", new=123):
            assert self.bytesConfigFileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileStateEvent.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.bytesConfigFileStateEvent.check_attributes_conformity() == False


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

        assert self.bytesConfigFileStateEvent.update(updateData) == True
        assert self.bytesConfigFileStateEvent.id == 99
        assert self.bytesConfigFileStateEvent.stateName == "classLevel"
        assert self.bytesConfigFileStateEvent.oldState == "1"
        assert self.bytesConfigFileStateEvent.newState == "3"
        assert self.bytesConfigFileStateEvent.targetId == 88

        assert self.bytesConfigFileStateEvent.update(False) == False
        assert self.bytesConfigFileStateEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileStateEvent._readOnly = True
        assert self.bytesConfigFileStateEvent.update(updateData) == False
        self.bytesConfigFileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileStateEvent, 'check_conformity', return_value=False):
            assert self.bytesConfigFileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.bytesConfigFileStateEvent.from_dict(data) == True
        assert self.bytesConfigFileStateEvent.stateName == "priority"
        assert self.bytesConfigFileStateEvent.oldState == "0"
        assert self.bytesConfigFileStateEvent.newState == "2"

        assert self.bytesConfigFileStateEvent.from_dict(False) == False
        assert self.bytesConfigFileStateEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileStateEvent._readOnly = True
        assert self.bytesConfigFileStateEvent.from_dict(data) == False
        self.bytesConfigFileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesConfigFileStateEvent, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileStateEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesConfigFileStateEvent.set_target_from_file, self.bytesConfigFileStateEvent.set_target_from_instance):
            self.bytesConfigFileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateEvent.targetId == 55
            assert self.bytesConfigFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileStateEvent.targetClassId == 12
            assert self.bytesConfigFileStateEvent.targetClassCode == 0x120
            assert self.bytesConfigFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileStateEvent.targetId == 55
            assert self.bytesConfigFileStateEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileStateEvent.lock()
        assert self.bytesConfigFileStateEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileStateEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileStateEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileStateEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileStateEvent.targetFileSize == 88
        assert self.bytesConfigFileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileStateEvent.targetId == 43
        assert self.bytesConfigFileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileStateEvent, attrName, new=badValue):
                assert self.bytesConfigFileStateEvent.check_attributes_conformity() == False
                assert self.bytesConfigFileStateEvent.to_dict() == {}
                assert str(self.bytesConfigFileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileStateEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="bytes config file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of bytes config file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file state event_identity",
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
                BytesConfigFileStateEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileStateEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileStateEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileStateEvent, FileEvent)
        assert isinstance(self.bytesConfigFileStateEvent, FileStateEvent)
        assert isinstance(self.bytesConfigFileStateEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileStateEvent, BytesFileStateEvent)
        assert isinstance(self.bytesConfigFileStateEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileStateEvent, ConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileStateEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileStateEvent.set_target_from_file, self.bytesConfigFileStateEvent.set_target_from_instance):
            self.bytesConfigFileStateEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileStateEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileStateEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStateEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileStateEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStateEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStateEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileStateEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStateEvent, attrName)
            assert getattr(self.bytesConfigFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStateEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileStateEvent.to_dict() == {}
            assert str(self.bytesConfigFileStateEvent) == "class not conform"

            setattr(self.bytesConfigFileStateEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStateEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileStateEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileStateEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStateEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileStateEvent.set_target_from_file, self.bytesConfigFileStateEvent.set_target_from_instance):
            self.bytesConfigFileStateEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateEvent.targetConfigIsValid == True
            assert self.bytesConfigFileStateEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileStateEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStateEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileStateEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStateEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStateEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileStateEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStateEvent, attrName)
            assert getattr(self.bytesConfigFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStateEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileStateEvent.to_dict() == {}
            assert str(self.bytesConfigFileStateEvent) == "class not conform"

            setattr(self.bytesConfigFileStateEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStateEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileStateEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileStateEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStateEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileStateEvent.to_dict()
        checksum = self.bytesConfigFileStateEvent.checksum

        assert self.bytesConfigFileStateEvent.update("not_a_dict") == False
        assert self.bytesConfigFileStateEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileStateEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileStateEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStateEvent.checksum == checksum

        with mock.patch.object(BytesFileStateEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileStateEvent.to_dict() == {}
        with mock.patch.object(BytesFileStateEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileStateEvent.from_dict(data) == False
        with mock.patch.object(BytesFileStateEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileStateEvent.check_attributes_conformity() == False

        self.bytesConfigFileStateEvent.lock()
        assert self.bytesConfigFileStateEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStateEvent.from_dict(data) == False