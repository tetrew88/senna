"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileStateEvent import *

class Test_fileStateEvent_u(unittest.TestCase):
    """
        testing class of the FileStateEvent

            attribute:
                fileStateEvent: class to test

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
        self.fileStateEvent = FileStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileStateEvent",
            event="file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileStateEvent",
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
        assert isinstance(self.fileStateEvent, FileStateEvent)
        assert isinstance(self.fileStateEvent, ClassStateEvent)
        assert isinstance(self.fileStateEvent, FileEvent)
        assert isinstance(self.fileStateEvent, ClassEvent)
        assert isinstance(self.fileStateEvent, Event)
        assert isinstance(self.fileStateEvent, MainClass)
        assert isinstance(self.fileStateEvent, Exception)

        assert self.fileStateEvent.id == 1
        assert self.fileStateEvent.stateName == "isActive"
        assert self.fileStateEvent.oldState == "False"
        assert self.fileStateEvent.newState == "True"
        assert self.fileStateEvent.targetFilePath == "data/report.txt"
        assert self.fileStateEvent.targetFileName == "report.txt"
        assert self.fileStateEvent.targetFileSize == 100
        assert self.fileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileStateEvent.targetId == 42
        assert self.fileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileStateEvent.eventType == "fileStateEvent"
        assert self.fileStateEvent.classType == "FileStateEvent"
        assert self.fileStateEvent.className == "FileStateEvent"
        assert self.fileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "fileStateEvent"
        assert defaultEvent.event == "file state event"
        assert defaultEvent.classType == "FileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(FileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            FileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            FileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            FileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileStateEvent.to_dict()
        createdEvent = FileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileStateEvent.to_json()
        createdEvent = FileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.stateName == self.fileStateEvent.stateName
        assert createdEvent.oldState == self.fileStateEvent.oldState
        assert createdEvent.newState == self.fileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileStateEvent.to_bytes()
        createdEvent = FileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.stateName == self.fileStateEvent.stateName
        assert createdEvent.oldState == self.fileStateEvent.oldState
        assert createdEvent.newState == self.fileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.fileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.fileStateEvent.stateName = "readOnly"
        assert self.fileStateEvent.stateName == "readOnly"

        self.fileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileStateEvent.stateName = "blocked"
        self.fileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.fileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.fileStateEvent.oldState = "1"
        assert self.fileStateEvent.oldState == "1"

        self.fileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileStateEvent.oldState = "blocked"
        self.fileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileStateEvent.oldState = 123

    def test_newState(self):
        assert self.fileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.fileStateEvent.newState = "3"
        assert self.fileStateEvent.newState == "3"

        self.fileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileStateEvent.newState = "blocked"
        self.fileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.fileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.fileStateEvent, "_stateName", new=123):
            assert self.fileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.fileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.fileStateEvent, "_oldState", new=123):
            assert self.fileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.fileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.fileStateEvent, "_newState", new=123):
            assert self.fileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileStateEvent.check_attributes_conformity() == False

        with patch.object(self.fileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.fileStateEvent.check_attributes_conformity() == False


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

        assert self.fileStateEvent.update(updateData) == True
        assert self.fileStateEvent.id == 99
        assert self.fileStateEvent.stateName == "classLevel"
        assert self.fileStateEvent.oldState == "1"
        assert self.fileStateEvent.newState == "3"
        assert self.fileStateEvent.targetId == 88

        assert self.fileStateEvent.update(False) == False
        assert self.fileStateEvent.update({"unknownOnly": 123}) == False

        self.fileStateEvent._readOnly = True
        assert self.fileStateEvent.update(updateData) == False
        self.fileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.fileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.fileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileStateEvent, 'check_conformity', return_value=False):
            assert self.fileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.fileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.fileStateEvent.from_dict(data) == True
        assert self.fileStateEvent.stateName == "priority"
        assert self.fileStateEvent.oldState == "0"
        assert self.fileStateEvent.newState == "2"

        assert self.fileStateEvent.from_dict(False) == False
        assert self.fileStateEvent.from_dict({"bad": "dict"}) == False

        self.fileStateEvent._readOnly = True
        assert self.fileStateEvent.from_dict(data) == False
        self.fileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.fileStateEvent, 'check_conformity', return_value=False):
            assert str(self.fileStateEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileStateEvent.set_target_from_file, self.fileStateEvent.set_target_from_instance):
            self.fileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileStateEvent.targetId == 55
            assert self.fileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.fileStateEvent.targetClassName == "CustomFile"
            assert self.fileStateEvent.targetClassId == 12
            assert self.fileStateEvent.targetClassCode == 0x120
            assert self.fileStateEvent.targetFilePath == sourceFile.filePath
            assert self.fileStateEvent.targetFileName == sourceFile.fileName
            assert self.fileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.fileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileStateEvent.targetId == 55
            assert self.fileStateEvent.targetFileSize == sourceFile.fileSize

        self.fileStateEvent.lock()
        assert self.fileStateEvent.set_target_from_file(sourceFile) == False
        assert self.fileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileStateEvent.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileStateEvent.targetFilePath == "data/updated.txt"
        assert self.fileStateEvent.targetFileName == "updated.txt"
        assert self.fileStateEvent.targetFileSize == 88
        assert self.fileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileStateEvent.targetId == 43
        assert self.fileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            FileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileStateEvent, attrName, new=badValue):
                assert self.fileStateEvent.check_attributes_conformity() == False
                assert self.fileStateEvent.to_dict() == {}
                assert str(self.fileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileStateEvent)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file state event_identity",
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
                FileStateEvent.__init_from_dict__(instance.to_dict()),
                FileStateEvent.__init_from_json__(instance.to_json()),
                FileStateEvent.__init_from_bytes__(instance.to_bytes())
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
