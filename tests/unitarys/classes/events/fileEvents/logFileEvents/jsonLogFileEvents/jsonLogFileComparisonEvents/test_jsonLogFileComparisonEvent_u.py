"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileComparisonEvent import *

class Test_jsonLogFileComparisonEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileComparisonEvent

            attribute:
                jsonLogFileComparisonEvent: class to test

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
        self.jsonLogFileComparisonEvent = JsonLogFileComparisonEvent(
            id=1,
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
            event="json log file comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileComparisonEvent",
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
        assert isinstance(self.jsonLogFileComparisonEvent, JsonLogFileComparisonEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, ClassEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, Event)
        assert isinstance(self.jsonLogFileComparisonEvent, MainClass)
        assert isinstance(self.jsonLogFileComparisonEvent, Exception)

        assert self.jsonLogFileComparisonEvent.id == 1
        assert self.jsonLogFileComparisonEvent.comparedId == 99
        assert self.jsonLogFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.jsonLogFileComparisonEvent.comparedClassName == "TestComparedFile"
        assert self.jsonLogFileComparisonEvent.comparedClassId == 11
        assert self.jsonLogFileComparisonEvent.comparedClassCode == 0x101
        assert self.jsonLogFileComparisonEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileComparisonEvent.targetFileName == "report.log"
        assert self.jsonLogFileComparisonEvent.targetFileSize == 100
        assert self.jsonLogFileComparisonEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileComparisonEvent.targetId == 42
        assert self.jsonLogFileComparisonEvent.eventType == "jsonLogFileComparisonEvent"
        assert self.jsonLogFileComparisonEvent.classType == "JsonLogFileComparisonEvent"
        assert self.jsonLogFileComparisonEvent.className == "JsonLogFileComparisonEvent"
        assert self.jsonLogFileComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonLogFileComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonLogFileComparisonEvent"
        assert defaultEvent.event == "json log file comparison event"
        assert defaultEvent.classType == "JsonLogFileComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonLogFileComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileComparisonEvent.to_dict()
        createdEvent = JsonLogFileComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileComparisonEvent.to_json()
        createdEvent = JsonLogFileComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileComparisonEvent)
        assert createdEvent.comparedId == self.jsonLogFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.jsonLogFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileComparisonEvent.to_bytes()
        createdEvent = JsonLogFileComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileComparisonEvent)
        assert createdEvent.comparedId == self.jsonLogFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.jsonLogFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.jsonLogFileComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.jsonLogFileComparisonEvent.comparedId = 150
        assert self.jsonLogFileComparisonEvent.comparedId == 150

        self.jsonLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileComparisonEvent.comparedId = 200
        self.jsonLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.jsonLogFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.jsonLogFileComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.jsonLogFileComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.jsonLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileComparisonEvent.comparedClassUuid = "blocked"
        self.jsonLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.jsonLogFileComparisonEvent.comparedClassName == "TestComparedFile"

    def test_comparedClassName_setter(self):
        self.jsonLogFileComparisonEvent.comparedClassName = "NewComparedFile"
        assert self.jsonLogFileComparisonEvent.comparedClassName == "NewComparedFile"

        self.jsonLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileComparisonEvent.comparedClassName = "blocked"
        self.jsonLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.jsonLogFileComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.jsonLogFileComparisonEvent.comparedClassId = 22
        assert self.jsonLogFileComparisonEvent.comparedClassId == 22

        self.jsonLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileComparisonEvent.comparedClassId = 33
        self.jsonLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.jsonLogFileComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.jsonLogFileComparisonEvent.comparedClassCode = 0x202
        assert self.jsonLogFileComparisonEvent.comparedClassCode == 0x202

        self.jsonLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileComparisonEvent.comparedClassCode = 0x303
        self.jsonLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.jsonLogFileComparisonEvent.check_comparedId_conformity() == True
        assert self.jsonLogFileComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.jsonLogFileComparisonEvent.check_comparedClassName_conformity() == True
        assert self.jsonLogFileComparisonEvent.check_comparedClassId_conformity() == True
        assert self.jsonLogFileComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.jsonLogFileComparisonEvent, "_comparedId", new="bad"):
            assert self.jsonLogFileComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.jsonLogFileComparisonEvent, "_comparedClassUuid", new=123):
            assert self.jsonLogFileComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.jsonLogFileComparisonEvent, "_comparedClassName", new=123):
            assert self.jsonLogFileComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.jsonLogFileComparisonEvent, "_comparedClassId", new="bad"):
            assert self.jsonLogFileComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.jsonLogFileComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.jsonLogFileComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = JsonLogFile(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.jsonLogFileComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.jsonLogFileComparisonEvent.comparedId == 202
        assert self.jsonLogFileComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.jsonLogFileComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.jsonLogFileComparisonEvent.comparedClassId == 15
        assert self.jsonLogFileComparisonEvent.comparedClassCode == 0x150

        assert self.jsonLogFileComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.jsonLogFileComparisonEvent._readOnly = True
        assert self.jsonLogFileComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.jsonLogFileComparisonEvent._readOnly = False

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

        assert self.jsonLogFileComparisonEvent.update(updateData) == True
        assert self.jsonLogFileComparisonEvent.id == 99
        assert self.jsonLogFileComparisonEvent.comparedId == 303
        assert self.jsonLogFileComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.jsonLogFileComparisonEvent.comparedClassName == "UpdatedComparedFile"
        assert self.jsonLogFileComparisonEvent.comparedClassId == 25
        assert self.jsonLogFileComparisonEvent.comparedClassCode == 0x250
        assert self.jsonLogFileComparisonEvent.targetId == 88

        assert self.jsonLogFileComparisonEvent.update(False) == False
        assert self.jsonLogFileComparisonEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileComparisonEvent._readOnly = True
        assert self.jsonLogFileComparisonEvent.update(updateData) == False
        self.jsonLogFileComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFile"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileComparisonEvent, 'check_conformity', return_value=False):
            assert self.jsonLogFileComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFile"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.jsonLogFileComparisonEvent.from_dict(data) == True
        assert self.jsonLogFileComparisonEvent.comparedId == 404
        assert self.jsonLogFileComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.jsonLogFileComparisonEvent.comparedClassName == "FromDictComparedFile"
        assert self.jsonLogFileComparisonEvent.comparedClassId == 44
        assert self.jsonLogFileComparisonEvent.comparedClassCode == 0x440

        assert self.jsonLogFileComparisonEvent.from_dict(False) == False
        assert self.jsonLogFileComparisonEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileComparisonEvent._readOnly = True
        assert self.jsonLogFileComparisonEvent.from_dict(data) == False
        self.jsonLogFileComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFile" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.jsonLogFileComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileComparisonEvent) == "class not conform"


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

        for setTarget in (self.jsonLogFileComparisonEvent.set_target_from_file, self.jsonLogFileComparisonEvent.set_target_from_instance):
            self.jsonLogFileComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileComparisonEvent.targetId == 55
            assert self.jsonLogFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileComparisonEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileComparisonEvent.targetClassId == 12
            assert self.jsonLogFileComparisonEvent.targetClassCode == 0x120
            assert self.jsonLogFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileComparisonEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileComparisonEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileComparisonEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileComparisonEvent.targetId == 55
            assert self.jsonLogFileComparisonEvent.targetFileSize == sourceFile.fileSize

        self.jsonLogFileComparisonEvent.lock()
        assert self.jsonLogFileComparisonEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileComparisonEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileComparisonEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileComparisonEvent.update({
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
        assert self.jsonLogFileComparisonEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileComparisonEvent.targetFileName == "updated.log"
        assert self.jsonLogFileComparisonEvent.targetFileSize == 88
        assert self.jsonLogFileComparisonEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileComparisonEvent.targetId == 43
        assert self.jsonLogFileComparisonEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileComparisonEvent, attrName, new=badValue):
                assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == False
                assert self.jsonLogFileComparisonEvent.to_dict() == {}
                assert str(self.jsonLogFileComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileComparisonEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileComparisonEvent(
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
            event="json log file comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileComparisonEvent_identity",
            description="instance of json log file comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file comparison event_identity",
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
                JsonLogFileComparisonEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileComparisonEvent.__init_from_json__(instance.to_json()),
                JsonLogFileComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileComparisonEvent, FileEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, FileComparisonEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, JsonFileComparisonEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, LogFileComparisonEvent)
        assert isinstance(self.jsonLogFileComparisonEvent, JsonLogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileComparisonEvent.set_target_from_file, self.jsonLogFileComparisonEvent.set_target_from_instance):
            self.jsonLogFileComparisonEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileComparisonEvent.targetJsonIsValid == True
            assert self.jsonLogFileComparisonEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileComparisonEvent.targetJsonLength == 2

            checksum = self.jsonLogFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileComparisonEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileComparisonEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileComparisonEvent, attrName, newValue)
            assert getattr(self.jsonLogFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileComparisonEvent, attrName, badValue)

            assert getattr(self.jsonLogFileComparisonEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileComparisonEvent, attrName)
            assert getattr(self.jsonLogFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == False
            assert self.jsonLogFileComparisonEvent.to_dict() == {}
            assert str(self.jsonLogFileComparisonEvent) == "class not conform"

            setattr(self.jsonLogFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileComparisonEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileComparisonEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileComparisonEvent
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

        for setTarget in (self.jsonLogFileComparisonEvent.set_target_from_file, self.jsonLogFileComparisonEvent.set_target_from_instance):
            self.jsonLogFileComparisonEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileComparisonEvent.targetLogIsValid == True
            assert self.jsonLogFileComparisonEvent.targetLogEntryCount == 2
            assert self.jsonLogFileComparisonEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileComparisonEvent.targetLogIsValid == False
            assert self.jsonLogFileComparisonEvent.targetLogEntryCount == 2
            assert self.jsonLogFileComparisonEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileComparisonEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileComparisonEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileComparisonEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileComparisonEvent, attrName, newValue)
            assert getattr(self.jsonLogFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileComparisonEvent, attrName, badValue)

            assert getattr(self.jsonLogFileComparisonEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileComparisonEvent, attrName)
            assert getattr(self.jsonLogFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == False
            assert self.jsonLogFileComparisonEvent.to_dict() == {}
            assert str(self.jsonLogFileComparisonEvent) == "class not conform"

            setattr(self.jsonLogFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileComparisonEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileComparisonEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileComparisonEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileComparisonEvent.to_dict()
        checksum = self.jsonLogFileComparisonEvent.checksum

        assert self.jsonLogFileComparisonEvent.update("not_a_dict") == False
        assert self.jsonLogFileComparisonEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileComparisonEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileComparisonEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileComparisonEvent.checksum == checksum

        with mock.patch.object(JsonFileComparisonEvent, "to_dict", return_value=False):
            assert self.jsonLogFileComparisonEvent.to_dict() == {}
        with mock.patch.object(JsonFileComparisonEvent, "from_dict", return_value=False):
            assert self.jsonLogFileComparisonEvent.from_dict(data) == False
        with mock.patch.object(JsonFileComparisonEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileComparisonEvent.check_attributes_conformity() == False

        self.jsonLogFileComparisonEvent.lock()
        assert self.jsonLogFileComparisonEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileComparisonEvent.from_dict(data) == False