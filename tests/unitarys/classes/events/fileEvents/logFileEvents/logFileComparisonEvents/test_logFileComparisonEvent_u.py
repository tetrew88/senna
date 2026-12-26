"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileComparisonEvent import *

class Test_logFileComparisonEvent_u(unittest.TestCase):
    """
        testing class of the LogFileComparisonEvent

            attribute:
                logFileComparisonEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    comparedId
                    comparedClassUuid
                    comparedClassName
                    comparedClassId
                    comparedClassCode

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_comparedId_conformity
                        check_comparedClassUuid_conformity
                        check_comparedClassName_conformity
                        check_comparedClassId_conformity
                        check_comparedClassCode_conformity
                        check_attributes_conformity

                    set methods:
                        set_compared_from_instance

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
        self.logFileComparisonEvent = LogFileComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="logFileComparisonEvent",
            event="log file comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileComparisonEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileComparisonEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileComparisonEvent, LogFileComparisonEvent)
        assert isinstance(self.logFileComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.logFileComparisonEvent, LogFileEvent)
        assert isinstance(self.logFileComparisonEvent, ClassEvent)
        assert isinstance(self.logFileComparisonEvent, Event)
        assert isinstance(self.logFileComparisonEvent, MainClass)
        assert isinstance(self.logFileComparisonEvent, Exception)

        assert self.logFileComparisonEvent.id == 1
        assert self.logFileComparisonEvent.comparedId == 99
        assert self.logFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.logFileComparisonEvent.comparedClassName == "TestComparedFile"
        assert self.logFileComparisonEvent.comparedClassId == 11
        assert self.logFileComparisonEvent.comparedClassCode == 0x101
        assert self.logFileComparisonEvent.targetFilePath == "data/report.log"
        assert self.logFileComparisonEvent.targetFileName == "report.log"
        assert self.logFileComparisonEvent.targetFileSize == 100
        assert self.logFileComparisonEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileComparisonEvent.targetId == 42
        assert self.logFileComparisonEvent.eventType == "logFileComparisonEvent"
        assert self.logFileComparisonEvent.classType == "LogFileComparisonEvent"
        assert self.logFileComparisonEvent.className == "LogFileComparisonEvent"
        assert self.logFileComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = LogFileComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "logFileComparisonEvent"
        assert defaultEvent.event == "log file comparison event"
        assert defaultEvent.classType == "LogFileComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(LogFileComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(LogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            LogFileComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileComparisonEvent.to_dict()
        createdEvent = LogFileComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileComparisonEvent.to_json()
        createdEvent = LogFileComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileComparisonEvent)
        assert createdEvent.comparedId == self.logFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.logFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileComparisonEvent.to_bytes()
        createdEvent = LogFileComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileComparisonEvent)
        assert createdEvent.comparedId == self.logFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.logFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.logFileComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.logFileComparisonEvent.comparedId = 150
        assert self.logFileComparisonEvent.comparedId == 150

        self.logFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileComparisonEvent.comparedId = 200
        self.logFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.logFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.logFileComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.logFileComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.logFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileComparisonEvent.comparedClassUuid = "blocked"
        self.logFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.logFileComparisonEvent.comparedClassName == "TestComparedFile"

    def test_comparedClassName_setter(self):
        self.logFileComparisonEvent.comparedClassName = "NewComparedFile"
        assert self.logFileComparisonEvent.comparedClassName == "NewComparedFile"

        self.logFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileComparisonEvent.comparedClassName = "blocked"
        self.logFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.logFileComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.logFileComparisonEvent.comparedClassId = 22
        assert self.logFileComparisonEvent.comparedClassId == 22

        self.logFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileComparisonEvent.comparedClassId = 33
        self.logFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.logFileComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.logFileComparisonEvent.comparedClassCode = 0x202
        assert self.logFileComparisonEvent.comparedClassCode == 0x202

        self.logFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileComparisonEvent.comparedClassCode = 0x303
        self.logFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.logFileComparisonEvent.check_comparedId_conformity() == True
        assert self.logFileComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.logFileComparisonEvent.check_comparedClassName_conformity() == True
        assert self.logFileComparisonEvent.check_comparedClassId_conformity() == True
        assert self.logFileComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.logFileComparisonEvent, "_comparedId", new="bad"):
            assert self.logFileComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.logFileComparisonEvent, "_comparedClassUuid", new=123):
            assert self.logFileComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.logFileComparisonEvent, "_comparedClassName", new=123):
            assert self.logFileComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.logFileComparisonEvent, "_comparedClassId", new="bad"):
            assert self.logFileComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.logFileComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.logFileComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.logFileComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.logFileComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.logFileComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = LogFile(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.logFileComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.logFileComparisonEvent.comparedId == 202
        assert self.logFileComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.logFileComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.logFileComparisonEvent.comparedClassId == 15
        assert self.logFileComparisonEvent.comparedClassCode == 0x150

        assert self.logFileComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.logFileComparisonEvent._readOnly = True
        assert self.logFileComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.logFileComparisonEvent._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "comparedId": 303,
            "comparedClassUuid": "updated-compared-uuid",
            "comparedClassName": "UpdatedComparedFile",
            "comparedClassId": 25,
            "comparedClassCode": 0x250,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.logFileComparisonEvent.update(updateData) == True
        assert self.logFileComparisonEvent.id == 99
        assert self.logFileComparisonEvent.comparedId == 303
        assert self.logFileComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.logFileComparisonEvent.comparedClassName == "UpdatedComparedFile"
        assert self.logFileComparisonEvent.comparedClassId == 25
        assert self.logFileComparisonEvent.comparedClassCode == 0x250
        assert self.logFileComparisonEvent.targetId == 88

        assert self.logFileComparisonEvent.update(False) == False
        assert self.logFileComparisonEvent.update({"unknownOnly": 123}) == False

        self.logFileComparisonEvent._readOnly = True
        assert self.logFileComparisonEvent.update(updateData) == False
        self.logFileComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.logFileComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFile"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.logFileComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.logFileComparisonEvent, 'check_conformity', return_value=False):
            assert self.logFileComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.logFileComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFile"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.logFileComparisonEvent.from_dict(data) == True
        assert self.logFileComparisonEvent.comparedId == 404
        assert self.logFileComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.logFileComparisonEvent.comparedClassName == "FromDictComparedFile"
        assert self.logFileComparisonEvent.comparedClassId == 44
        assert self.logFileComparisonEvent.comparedClassCode == 0x440

        assert self.logFileComparisonEvent.from_dict(False) == False
        assert self.logFileComparisonEvent.from_dict({"bad": "dict"}) == False

        self.logFileComparisonEvent._readOnly = True
        assert self.logFileComparisonEvent.from_dict(data) == False
        self.logFileComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.logFileComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFile" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.logFileComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.logFileComparisonEvent) == "class not conform"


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

        for setTarget in (self.logFileComparisonEvent.set_target_from_file, self.logFileComparisonEvent.set_target_from_instance):
            self.logFileComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileComparisonEvent.targetId == 55
            assert self.logFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileComparisonEvent.targetClassName == "CustomFile"
            assert self.logFileComparisonEvent.targetClassId == 12
            assert self.logFileComparisonEvent.targetClassCode == 0x120
            assert self.logFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.logFileComparisonEvent.targetFileName == sourceFile.fileName
            assert self.logFileComparisonEvent.targetFileSize == sourceFile.fileSize
            assert self.logFileComparisonEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileComparisonEvent.targetId == 55
            assert self.logFileComparisonEvent.targetFileSize == sourceFile.fileSize

        self.logFileComparisonEvent.lock()
        assert self.logFileComparisonEvent.set_target_from_file(sourceFile) == False
        assert self.logFileComparisonEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileComparisonEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileComparisonEvent.update({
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
        assert self.logFileComparisonEvent.targetFilePath == "data/updated.log"
        assert self.logFileComparisonEvent.targetFileName == "updated.log"
        assert self.logFileComparisonEvent.targetFileSize == 88
        assert self.logFileComparisonEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileComparisonEvent.targetId == 43
        assert self.logFileComparisonEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.logFileComparisonEvent, attrName, new=badValue):
                assert self.logFileComparisonEvent.check_attributes_conformity() == False
                assert self.logFileComparisonEvent.to_dict() == {}
                assert str(self.logFileComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileComparisonEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.logFileComparisonEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            event="log file comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileComparisonEvent_identity",
            description="instance of log file comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file comparison event_identity",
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
                LogFileComparisonEvent.__init_from_dict__(instance.to_dict()),
                LogFileComparisonEvent.__init_from_json__(instance.to_json()),
                LogFileComparisonEvent.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileComparisonEvent, FileEvent)
        assert isinstance(self.logFileComparisonEvent, FileComparisonEvent)
        assert isinstance(self.logFileComparisonEvent, LogFileEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileComparisonEvent.set_target_from_file, self.logFileComparisonEvent.set_target_from_instance):
            self.logFileComparisonEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.logFileComparisonEvent.targetLogIsValid == True
            assert self.logFileComparisonEvent.targetLogEntryCount == 2
            assert self.logFileComparisonEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileComparisonEvent.targetLogIsValid == False
            assert self.logFileComparisonEvent.targetLogEntryCount == 2
            assert self.logFileComparisonEvent.targetLogDamagedLineCount == 1

            checksum = self.logFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.logFileComparisonEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileComparisonEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileComparisonEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileComparisonEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileComparisonEvent, attrName, newValue)
            assert getattr(self.logFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileComparisonEvent, attrName, badValue)

            assert getattr(self.logFileComparisonEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileComparisonEvent, attrName)
            assert getattr(self.logFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.logFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.logFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.logFileComparisonEvent.check_attributes_conformity() == False
            assert self.logFileComparisonEvent.to_dict() == {}
            assert str(self.logFileComparisonEvent) == "class not conform"

            setattr(self.logFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.logFileComparisonEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileComparisonEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileComparisonEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileComparisonEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileComparisonEvent.to_dict()
        checksum = self.logFileComparisonEvent.checksum

        assert self.logFileComparisonEvent.update("not_a_dict") == False
        assert self.logFileComparisonEvent.update({"unknownKey": 1}) == False
        assert self.logFileComparisonEvent.from_dict("not_a_dict") == False
        assert self.logFileComparisonEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileComparisonEvent.checksum == checksum

        with mock.patch.object(FileComparisonEvent, "to_dict", return_value=False):
            assert self.logFileComparisonEvent.to_dict() == {}
        with mock.patch.object(FileComparisonEvent, "from_dict", return_value=False):
            assert self.logFileComparisonEvent.from_dict(data) == False
        with mock.patch.object(FileComparisonEvent, "check_attributes_conformity", return_value=False):
            assert self.logFileComparisonEvent.check_attributes_conformity() == False

        self.logFileComparisonEvent.lock()
        assert self.logFileComparisonEvent.update({"targetLogIsValid": False}) == False
        assert self.logFileComparisonEvent.from_dict(data) == False