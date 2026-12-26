"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileComparisonEvent import *

class Test_bytesLogFileComparisonEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileComparisonEvent

            attribute:
                bytesLogFileComparisonEvent: class to test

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
        self.bytesLogFileComparisonEvent = BytesLogFileComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="bytesLogFileComparisonEvent",
            event="bytes log file comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileComparisonEvent",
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
        assert isinstance(self.bytesLogFileComparisonEvent, BytesLogFileComparisonEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, ClassEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, Event)
        assert isinstance(self.bytesLogFileComparisonEvent, MainClass)
        assert isinstance(self.bytesLogFileComparisonEvent, Exception)

        assert self.bytesLogFileComparisonEvent.id == 1
        assert self.bytesLogFileComparisonEvent.comparedId == 99
        assert self.bytesLogFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.bytesLogFileComparisonEvent.comparedClassName == "TestComparedFile"
        assert self.bytesLogFileComparisonEvent.comparedClassId == 11
        assert self.bytesLogFileComparisonEvent.comparedClassCode == 0x101
        assert self.bytesLogFileComparisonEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileComparisonEvent.targetFileName == "report.log"
        assert self.bytesLogFileComparisonEvent.targetFileSize == 100
        assert self.bytesLogFileComparisonEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileComparisonEvent.targetId == 42
        assert self.bytesLogFileComparisonEvent.eventType == "bytesLogFileComparisonEvent"
        assert self.bytesLogFileComparisonEvent.classType == "BytesLogFileComparisonEvent"
        assert self.bytesLogFileComparisonEvent.className == "BytesLogFileComparisonEvent"
        assert self.bytesLogFileComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesLogFileComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesLogFileComparisonEvent"
        assert defaultEvent.event == "bytes log file comparison event"
        assert defaultEvent.classType == "BytesLogFileComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesLogFileComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileComparisonEvent.to_dict()
        createdEvent = BytesLogFileComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileComparisonEvent.to_json()
        createdEvent = BytesLogFileComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileComparisonEvent)
        assert createdEvent.comparedId == self.bytesLogFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.bytesLogFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileComparisonEvent.to_bytes()
        createdEvent = BytesLogFileComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileComparisonEvent)
        assert createdEvent.comparedId == self.bytesLogFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.bytesLogFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.bytesLogFileComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.bytesLogFileComparisonEvent.comparedId = 150
        assert self.bytesLogFileComparisonEvent.comparedId == 150

        self.bytesLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileComparisonEvent.comparedId = 200
        self.bytesLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.bytesLogFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.bytesLogFileComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.bytesLogFileComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.bytesLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileComparisonEvent.comparedClassUuid = "blocked"
        self.bytesLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.bytesLogFileComparisonEvent.comparedClassName == "TestComparedFile"

    def test_comparedClassName_setter(self):
        self.bytesLogFileComparisonEvent.comparedClassName = "NewComparedFile"
        assert self.bytesLogFileComparisonEvent.comparedClassName == "NewComparedFile"

        self.bytesLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileComparisonEvent.comparedClassName = "blocked"
        self.bytesLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.bytesLogFileComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.bytesLogFileComparisonEvent.comparedClassId = 22
        assert self.bytesLogFileComparisonEvent.comparedClassId == 22

        self.bytesLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileComparisonEvent.comparedClassId = 33
        self.bytesLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.bytesLogFileComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.bytesLogFileComparisonEvent.comparedClassCode = 0x202
        assert self.bytesLogFileComparisonEvent.comparedClassCode == 0x202

        self.bytesLogFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileComparisonEvent.comparedClassCode = 0x303
        self.bytesLogFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.bytesLogFileComparisonEvent.check_comparedId_conformity() == True
        assert self.bytesLogFileComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.bytesLogFileComparisonEvent.check_comparedClassName_conformity() == True
        assert self.bytesLogFileComparisonEvent.check_comparedClassId_conformity() == True
        assert self.bytesLogFileComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.bytesLogFileComparisonEvent, "_comparedId", new="bad"):
            assert self.bytesLogFileComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.bytesLogFileComparisonEvent, "_comparedClassUuid", new=123):
            assert self.bytesLogFileComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.bytesLogFileComparisonEvent, "_comparedClassName", new=123):
            assert self.bytesLogFileComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.bytesLogFileComparisonEvent, "_comparedClassId", new="bad"):
            assert self.bytesLogFileComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.bytesLogFileComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.bytesLogFileComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = BytesLogFile(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.bytesLogFileComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.bytesLogFileComparisonEvent.comparedId == 202
        assert self.bytesLogFileComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.bytesLogFileComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.bytesLogFileComparisonEvent.comparedClassId == 15
        assert self.bytesLogFileComparisonEvent.comparedClassCode == 0x150

        assert self.bytesLogFileComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.bytesLogFileComparisonEvent._readOnly = True
        assert self.bytesLogFileComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.bytesLogFileComparisonEvent._readOnly = False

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

        assert self.bytesLogFileComparisonEvent.update(updateData) == True
        assert self.bytesLogFileComparisonEvent.id == 99
        assert self.bytesLogFileComparisonEvent.comparedId == 303
        assert self.bytesLogFileComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.bytesLogFileComparisonEvent.comparedClassName == "UpdatedComparedFile"
        assert self.bytesLogFileComparisonEvent.comparedClassId == 25
        assert self.bytesLogFileComparisonEvent.comparedClassCode == 0x250
        assert self.bytesLogFileComparisonEvent.targetId == 88

        assert self.bytesLogFileComparisonEvent.update(False) == False
        assert self.bytesLogFileComparisonEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileComparisonEvent._readOnly = True
        assert self.bytesLogFileComparisonEvent.update(updateData) == False
        self.bytesLogFileComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFile"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileComparisonEvent, 'check_conformity', return_value=False):
            assert self.bytesLogFileComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFile"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.bytesLogFileComparisonEvent.from_dict(data) == True
        assert self.bytesLogFileComparisonEvent.comparedId == 404
        assert self.bytesLogFileComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.bytesLogFileComparisonEvent.comparedClassName == "FromDictComparedFile"
        assert self.bytesLogFileComparisonEvent.comparedClassId == 44
        assert self.bytesLogFileComparisonEvent.comparedClassCode == 0x440

        assert self.bytesLogFileComparisonEvent.from_dict(False) == False
        assert self.bytesLogFileComparisonEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileComparisonEvent._readOnly = True
        assert self.bytesLogFileComparisonEvent.from_dict(data) == False
        self.bytesLogFileComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFile" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.bytesLogFileComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileComparisonEvent) == "class not conform"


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

        for setTarget in (self.bytesLogFileComparisonEvent.set_target_from_file, self.bytesLogFileComparisonEvent.set_target_from_instance):
            self.bytesLogFileComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileComparisonEvent.targetId == 55
            assert self.bytesLogFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileComparisonEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileComparisonEvent.targetClassId == 12
            assert self.bytesLogFileComparisonEvent.targetClassCode == 0x120
            assert self.bytesLogFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileComparisonEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileComparisonEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileComparisonEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileComparisonEvent.targetId == 55
            assert self.bytesLogFileComparisonEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileComparisonEvent.lock()
        assert self.bytesLogFileComparisonEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileComparisonEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileComparisonEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileComparisonEvent.update({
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
        assert self.bytesLogFileComparisonEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileComparisonEvent.targetFileName == "updated.log"
        assert self.bytesLogFileComparisonEvent.targetFileSize == 88
        assert self.bytesLogFileComparisonEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileComparisonEvent.targetId == 43
        assert self.bytesLogFileComparisonEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileComparisonEvent, attrName, new=badValue):
                assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == False
                assert self.bytesLogFileComparisonEvent.to_dict() == {}
                assert str(self.bytesLogFileComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileComparisonEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="bytes log file comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileComparisonEvent_identity",
            description="instance of bytes log file comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file comparison event_identity",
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
                BytesLogFileComparisonEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileComparisonEvent.__init_from_json__(instance.to_json()),
                BytesLogFileComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileComparisonEvent, FileEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, FileComparisonEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, BytesFileComparisonEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, LogFileComparisonEvent)
        assert isinstance(self.bytesLogFileComparisonEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileComparisonEvent.set_target_from_file, self.bytesLogFileComparisonEvent.set_target_from_instance):
            self.bytesLogFileComparisonEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileComparisonEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileComparisonEvent.targetBytesFormat == "png"
            assert self.bytesLogFileComparisonEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileComparisonEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileComparisonEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileComparisonEvent, attrName, newValue)
            assert getattr(self.bytesLogFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileComparisonEvent, attrName, badValue)

            assert getattr(self.bytesLogFileComparisonEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileComparisonEvent, attrName)
            assert getattr(self.bytesLogFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == False
            assert self.bytesLogFileComparisonEvent.to_dict() == {}
            assert str(self.bytesLogFileComparisonEvent) == "class not conform"

            setattr(self.bytesLogFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileComparisonEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileComparisonEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileComparisonEvent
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

        for setTarget in (self.bytesLogFileComparisonEvent.set_target_from_file, self.bytesLogFileComparisonEvent.set_target_from_instance):
            self.bytesLogFileComparisonEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileComparisonEvent.targetLogIsValid == True
            assert self.bytesLogFileComparisonEvent.targetLogEntryCount == 2
            assert self.bytesLogFileComparisonEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileComparisonEvent.targetLogIsValid == False
            assert self.bytesLogFileComparisonEvent.targetLogEntryCount == 2
            assert self.bytesLogFileComparisonEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileComparisonEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileComparisonEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileComparisonEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileComparisonEvent, attrName, newValue)
            assert getattr(self.bytesLogFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileComparisonEvent, attrName, badValue)

            assert getattr(self.bytesLogFileComparisonEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileComparisonEvent, attrName)
            assert getattr(self.bytesLogFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == False
            assert self.bytesLogFileComparisonEvent.to_dict() == {}
            assert str(self.bytesLogFileComparisonEvent) == "class not conform"

            setattr(self.bytesLogFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileComparisonEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileComparisonEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileComparisonEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileComparisonEvent.to_dict()
        checksum = self.bytesLogFileComparisonEvent.checksum

        assert self.bytesLogFileComparisonEvent.update("not_a_dict") == False
        assert self.bytesLogFileComparisonEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileComparisonEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileComparisonEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileComparisonEvent.checksum == checksum

        with mock.patch.object(BytesFileComparisonEvent, "to_dict", return_value=False):
            assert self.bytesLogFileComparisonEvent.to_dict() == {}
        with mock.patch.object(BytesFileComparisonEvent, "from_dict", return_value=False):
            assert self.bytesLogFileComparisonEvent.from_dict(data) == False
        with mock.patch.object(BytesFileComparisonEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileComparisonEvent.check_attributes_conformity() == False

        self.bytesLogFileComparisonEvent.lock()
        assert self.bytesLogFileComparisonEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileComparisonEvent.from_dict(data) == False