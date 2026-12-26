"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileStateEvent import *

class Test_bytesFileStateEvent_u(unittest.TestCase):
    """
        testing class of the BytesFileStateEvent

            attribute:
                bytesFileStateEvent: class to test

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
        self.bytesFileStateEvent = BytesFileStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesFileStateEvent",
            event="bytes file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileStateEvent",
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
        assert isinstance(self.bytesFileStateEvent, BytesFileStateEvent)
        assert isinstance(self.bytesFileStateEvent, ClassStateEvent)
        assert isinstance(self.bytesFileStateEvent, BytesFileEvent)
        assert isinstance(self.bytesFileStateEvent, ClassEvent)
        assert isinstance(self.bytesFileStateEvent, Event)
        assert isinstance(self.bytesFileStateEvent, MainClass)
        assert isinstance(self.bytesFileStateEvent, Exception)

        assert self.bytesFileStateEvent.id == 1
        assert self.bytesFileStateEvent.stateName == "isActive"
        assert self.bytesFileStateEvent.oldState == "False"
        assert self.bytesFileStateEvent.newState == "True"
        assert self.bytesFileStateEvent.targetFilePath == "data/report.bin"
        assert self.bytesFileStateEvent.targetFileName == "report.bin"
        assert self.bytesFileStateEvent.targetFileSize == 100
        assert self.bytesFileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileStateEvent.targetId == 42
        assert self.bytesFileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileStateEvent.eventType == "bytesFileStateEvent"
        assert self.bytesFileStateEvent.classType == "BytesFileStateEvent"
        assert self.bytesFileStateEvent.className == "BytesFileStateEvent"
        assert self.bytesFileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesFileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesFileStateEvent"
        assert defaultEvent.event == "bytes file state event"
        assert defaultEvent.classType == "BytesFileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesFileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(BytesFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesFileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            BytesFileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileStateEvent.to_dict()
        createdEvent = BytesFileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileStateEvent.to_json()
        createdEvent = BytesFileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileStateEvent)
        assert createdEvent.stateName == self.bytesFileStateEvent.stateName
        assert createdEvent.oldState == self.bytesFileStateEvent.oldState
        assert createdEvent.newState == self.bytesFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileStateEvent.to_bytes()
        createdEvent = BytesFileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileStateEvent)
        assert createdEvent.stateName == self.bytesFileStateEvent.stateName
        assert createdEvent.oldState == self.bytesFileStateEvent.oldState
        assert createdEvent.newState == self.bytesFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.bytesFileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.bytesFileStateEvent.stateName = "readOnly"
        assert self.bytesFileStateEvent.stateName == "readOnly"

        self.bytesFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileStateEvent.stateName = "blocked"
        self.bytesFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.bytesFileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.bytesFileStateEvent.oldState = "1"
        assert self.bytesFileStateEvent.oldState == "1"

        self.bytesFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileStateEvent.oldState = "blocked"
        self.bytesFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileStateEvent.oldState = 123

    def test_newState(self):
        assert self.bytesFileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.bytesFileStateEvent.newState = "3"
        assert self.bytesFileStateEvent.newState == "3"

        self.bytesFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileStateEvent.newState = "blocked"
        self.bytesFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.bytesFileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.bytesFileStateEvent, "_stateName", new=123):
            assert self.bytesFileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.bytesFileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.bytesFileStateEvent, "_oldState", new=123):
            assert self.bytesFileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.bytesFileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.bytesFileStateEvent, "_newState", new=123):
            assert self.bytesFileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileStateEvent.check_attributes_conformity() == False

        with patch.object(self.bytesFileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.bytesFileStateEvent.check_attributes_conformity() == False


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

        assert self.bytesFileStateEvent.update(updateData) == True
        assert self.bytesFileStateEvent.id == 99
        assert self.bytesFileStateEvent.stateName == "classLevel"
        assert self.bytesFileStateEvent.oldState == "1"
        assert self.bytesFileStateEvent.newState == "3"
        assert self.bytesFileStateEvent.targetId == 88

        assert self.bytesFileStateEvent.update(False) == False
        assert self.bytesFileStateEvent.update({"unknownOnly": 123}) == False

        self.bytesFileStateEvent._readOnly = True
        assert self.bytesFileStateEvent.update(updateData) == False
        self.bytesFileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesFileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileStateEvent, 'check_conformity', return_value=False):
            assert self.bytesFileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.bytesFileStateEvent.from_dict(data) == True
        assert self.bytesFileStateEvent.stateName == "priority"
        assert self.bytesFileStateEvent.oldState == "0"
        assert self.bytesFileStateEvent.newState == "2"

        assert self.bytesFileStateEvent.from_dict(False) == False
        assert self.bytesFileStateEvent.from_dict({"bad": "dict"}) == False

        self.bytesFileStateEvent._readOnly = True
        assert self.bytesFileStateEvent.from_dict(data) == False
        self.bytesFileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesFileStateEvent, 'check_conformity', return_value=False):
            assert str(self.bytesFileStateEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileStateEvent.set_target_from_file, self.bytesFileStateEvent.set_target_from_instance):
            self.bytesFileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileStateEvent.targetId == 55
            assert self.bytesFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileStateEvent.targetClassName == "CustomFile"
            assert self.bytesFileStateEvent.targetClassId == 12
            assert self.bytesFileStateEvent.targetClassCode == 0x120
            assert self.bytesFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileStateEvent.targetFileName == sourceFile.fileName
            assert self.bytesFileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesFileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileStateEvent.targetId == 55
            assert self.bytesFileStateEvent.targetFileSize == sourceFile.fileSize

        self.bytesFileStateEvent.lock()
        assert self.bytesFileStateEvent.set_target_from_file(sourceFile) == False
        assert self.bytesFileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileStateEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileStateEvent.targetFilePath == "data/updated.bin"
        assert self.bytesFileStateEvent.targetFileName == "updated.bin"
        assert self.bytesFileStateEvent.targetFileSize == 88
        assert self.bytesFileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileStateEvent.targetId == 43
        assert self.bytesFileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileStateEvent, attrName, new=badValue):
                assert self.bytesFileStateEvent.check_attributes_conformity() == False
                assert self.bytesFileStateEvent.to_dict() == {}
                assert str(self.bytesFileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileStateEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of bytes file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file state event_identity",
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
                BytesFileStateEvent.__init_from_dict__(instance.to_dict()),
                BytesFileStateEvent.__init_from_json__(instance.to_json()),
                BytesFileStateEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileStateEvent, FileEvent)
        assert isinstance(self.bytesFileStateEvent, FileStateEvent)
        assert isinstance(self.bytesFileStateEvent, BytesFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileStateEvent.set_target_from_file, self.bytesFileStateEvent.set_target_from_instance):
            self.bytesFileStateEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileStateEvent.targetBytesIsAnalyzed == True
            assert self.bytesFileStateEvent.targetBytesFormat == "png"
            assert self.bytesFileStateEvent.targetBytesIsBinary == True

            checksum = self.bytesFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileStateEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileStateEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileStateEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileStateEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileStateEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileStateEvent, attrName, newValue)
            assert getattr(self.bytesFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileStateEvent, attrName, badValue)

            assert getattr(self.bytesFileStateEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileStateEvent, attrName)
            assert getattr(self.bytesFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesFileStateEvent.check_attributes_conformity() == False
            assert self.bytesFileStateEvent.to_dict() == {}
            assert str(self.bytesFileStateEvent) == "class not conform"

            setattr(self.bytesFileStateEvent, f"_{attrName}", goodValue)
            assert self.bytesFileStateEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileStateEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileStateEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileStateEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileStateEvent.to_dict()
        checksum = self.bytesFileStateEvent.checksum

        assert self.bytesFileStateEvent.update("not_a_dict") == False
        assert self.bytesFileStateEvent.update({"unknownKey": 1}) == False
        assert self.bytesFileStateEvent.from_dict("not_a_dict") == False
        assert self.bytesFileStateEvent.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileStateEvent.checksum == checksum

        with mock.patch.object(FileStateEvent, "to_dict", return_value=False):
            assert self.bytesFileStateEvent.to_dict() == {}
        with mock.patch.object(FileStateEvent, "from_dict", return_value=False):
            assert self.bytesFileStateEvent.from_dict(data) == False
        with mock.patch.object(FileStateEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesFileStateEvent.check_attributes_conformity() == False

        self.bytesFileStateEvent.lock()
        assert self.bytesFileStateEvent.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileStateEvent.from_dict(data) == False
