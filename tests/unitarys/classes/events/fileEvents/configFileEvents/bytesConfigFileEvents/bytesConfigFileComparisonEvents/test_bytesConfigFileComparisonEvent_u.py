"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileComparisonEvent import *

class Test_bytesConfigFileComparisonEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileComparisonEvent

            attribute:
                bytesConfigFileComparisonEvent: class to test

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
        self.bytesConfigFileComparisonEvent = BytesConfigFileComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="bytesConfigFileComparisonEvent",
            event="bytes config file comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileComparisonEvent",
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
        assert isinstance(self.bytesConfigFileComparisonEvent, BytesConfigFileComparisonEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, Event)
        assert isinstance(self.bytesConfigFileComparisonEvent, MainClass)
        assert isinstance(self.bytesConfigFileComparisonEvent, Exception)

        assert self.bytesConfigFileComparisonEvent.id == 1
        assert self.bytesConfigFileComparisonEvent.comparedId == 99
        assert self.bytesConfigFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.bytesConfigFileComparisonEvent.comparedClassName == "TestComparedFile"
        assert self.bytesConfigFileComparisonEvent.comparedClassId == 11
        assert self.bytesConfigFileComparisonEvent.comparedClassCode == 0x101
        assert self.bytesConfigFileComparisonEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileComparisonEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileComparisonEvent.targetFileSize == 100
        assert self.bytesConfigFileComparisonEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileComparisonEvent.targetId == 42
        assert self.bytesConfigFileComparisonEvent.eventType == "bytesConfigFileComparisonEvent"
        assert self.bytesConfigFileComparisonEvent.classType == "BytesConfigFileComparisonEvent"
        assert self.bytesConfigFileComparisonEvent.className == "BytesConfigFileComparisonEvent"
        assert self.bytesConfigFileComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesConfigFileComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesConfigFileComparisonEvent"
        assert defaultEvent.event == "bytes config file comparison event"
        assert defaultEvent.classType == "BytesConfigFileComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesConfigFileComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileComparisonEvent.to_dict()
        createdEvent = BytesConfigFileComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileComparisonEvent.to_json()
        createdEvent = BytesConfigFileComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileComparisonEvent)
        assert createdEvent.comparedId == self.bytesConfigFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.bytesConfigFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileComparisonEvent.to_bytes()
        createdEvent = BytesConfigFileComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileComparisonEvent)
        assert createdEvent.comparedId == self.bytesConfigFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.bytesConfigFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.bytesConfigFileComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.bytesConfigFileComparisonEvent.comparedId = 150
        assert self.bytesConfigFileComparisonEvent.comparedId == 150

        self.bytesConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileComparisonEvent.comparedId = 200
        self.bytesConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.bytesConfigFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.bytesConfigFileComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.bytesConfigFileComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.bytesConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileComparisonEvent.comparedClassUuid = "blocked"
        self.bytesConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.bytesConfigFileComparisonEvent.comparedClassName == "TestComparedFile"

    def test_comparedClassName_setter(self):
        self.bytesConfigFileComparisonEvent.comparedClassName = "NewComparedFile"
        assert self.bytesConfigFileComparisonEvent.comparedClassName == "NewComparedFile"

        self.bytesConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileComparisonEvent.comparedClassName = "blocked"
        self.bytesConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.bytesConfigFileComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.bytesConfigFileComparisonEvent.comparedClassId = 22
        assert self.bytesConfigFileComparisonEvent.comparedClassId == 22

        self.bytesConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileComparisonEvent.comparedClassId = 33
        self.bytesConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.bytesConfigFileComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.bytesConfigFileComparisonEvent.comparedClassCode = 0x202
        assert self.bytesConfigFileComparisonEvent.comparedClassCode == 0x202

        self.bytesConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileComparisonEvent.comparedClassCode = 0x303
        self.bytesConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.bytesConfigFileComparisonEvent.check_comparedId_conformity() == True
        assert self.bytesConfigFileComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.bytesConfigFileComparisonEvent.check_comparedClassName_conformity() == True
        assert self.bytesConfigFileComparisonEvent.check_comparedClassId_conformity() == True
        assert self.bytesConfigFileComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.bytesConfigFileComparisonEvent, "_comparedId", new="bad"):
            assert self.bytesConfigFileComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.bytesConfigFileComparisonEvent, "_comparedClassUuid", new=123):
            assert self.bytesConfigFileComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.bytesConfigFileComparisonEvent, "_comparedClassName", new=123):
            assert self.bytesConfigFileComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.bytesConfigFileComparisonEvent, "_comparedClassId", new="bad"):
            assert self.bytesConfigFileComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.bytesConfigFileComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.bytesConfigFileComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = BytesConfigFile(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.bytesConfigFileComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.bytesConfigFileComparisonEvent.comparedId == 202
        assert self.bytesConfigFileComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.bytesConfigFileComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.bytesConfigFileComparisonEvent.comparedClassId == 15
        assert self.bytesConfigFileComparisonEvent.comparedClassCode == 0x150

        assert self.bytesConfigFileComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.bytesConfigFileComparisonEvent._readOnly = True
        assert self.bytesConfigFileComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.bytesConfigFileComparisonEvent._readOnly = False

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

        assert self.bytesConfigFileComparisonEvent.update(updateData) == True
        assert self.bytesConfigFileComparisonEvent.id == 99
        assert self.bytesConfigFileComparisonEvent.comparedId == 303
        assert self.bytesConfigFileComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.bytesConfigFileComparisonEvent.comparedClassName == "UpdatedComparedFile"
        assert self.bytesConfigFileComparisonEvent.comparedClassId == 25
        assert self.bytesConfigFileComparisonEvent.comparedClassCode == 0x250
        assert self.bytesConfigFileComparisonEvent.targetId == 88

        assert self.bytesConfigFileComparisonEvent.update(False) == False
        assert self.bytesConfigFileComparisonEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileComparisonEvent._readOnly = True
        assert self.bytesConfigFileComparisonEvent.update(updateData) == False
        self.bytesConfigFileComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFile"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileComparisonEvent, 'check_conformity', return_value=False):
            assert self.bytesConfigFileComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFile"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.bytesConfigFileComparisonEvent.from_dict(data) == True
        assert self.bytesConfigFileComparisonEvent.comparedId == 404
        assert self.bytesConfigFileComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.bytesConfigFileComparisonEvent.comparedClassName == "FromDictComparedFile"
        assert self.bytesConfigFileComparisonEvent.comparedClassId == 44
        assert self.bytesConfigFileComparisonEvent.comparedClassCode == 0x440

        assert self.bytesConfigFileComparisonEvent.from_dict(False) == False
        assert self.bytesConfigFileComparisonEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileComparisonEvent._readOnly = True
        assert self.bytesConfigFileComparisonEvent.from_dict(data) == False
        self.bytesConfigFileComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFile" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.bytesConfigFileComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileComparisonEvent) == "class not conform"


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

        for setTarget in (self.bytesConfigFileComparisonEvent.set_target_from_file, self.bytesConfigFileComparisonEvent.set_target_from_instance):
            self.bytesConfigFileComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileComparisonEvent.targetId == 55
            assert self.bytesConfigFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileComparisonEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileComparisonEvent.targetClassId == 12
            assert self.bytesConfigFileComparisonEvent.targetClassCode == 0x120
            assert self.bytesConfigFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileComparisonEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileComparisonEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileComparisonEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileComparisonEvent.targetId == 55
            assert self.bytesConfigFileComparisonEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileComparisonEvent.lock()
        assert self.bytesConfigFileComparisonEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileComparisonEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileComparisonEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileComparisonEvent.update({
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
        assert self.bytesConfigFileComparisonEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileComparisonEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileComparisonEvent.targetFileSize == 88
        assert self.bytesConfigFileComparisonEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileComparisonEvent.targetId == 43
        assert self.bytesConfigFileComparisonEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileComparisonEvent, attrName, new=badValue):
                assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == False
                assert self.bytesConfigFileComparisonEvent.to_dict() == {}
                assert str(self.bytesConfigFileComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileComparisonEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="bytes config file comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileComparisonEvent_identity",
            description="instance of bytes config file comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file comparison event_identity",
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
                BytesConfigFileComparisonEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileComparisonEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileComparisonEvent, FileEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, FileComparisonEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, BytesFileComparisonEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, ConfigFileComparisonEvent)
        assert isinstance(self.bytesConfigFileComparisonEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileComparisonEvent.set_target_from_file, self.bytesConfigFileComparisonEvent.set_target_from_instance):
            self.bytesConfigFileComparisonEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileComparisonEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileComparisonEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileComparisonEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileComparisonEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileComparisonEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileComparisonEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileComparisonEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileComparisonEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileComparisonEvent, attrName)
            assert getattr(self.bytesConfigFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileComparisonEvent.to_dict() == {}
            assert str(self.bytesConfigFileComparisonEvent) == "class not conform"

            setattr(self.bytesConfigFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileComparisonEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileComparisonEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileComparisonEvent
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

        for setTarget in (self.bytesConfigFileComparisonEvent.set_target_from_file, self.bytesConfigFileComparisonEvent.set_target_from_instance):
            self.bytesConfigFileComparisonEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileComparisonEvent.targetConfigIsValid == True
            assert self.bytesConfigFileComparisonEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileComparisonEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileComparisonEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileComparisonEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileComparisonEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileComparisonEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileComparisonEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileComparisonEvent, attrName)
            assert getattr(self.bytesConfigFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileComparisonEvent.to_dict() == {}
            assert str(self.bytesConfigFileComparisonEvent) == "class not conform"

            setattr(self.bytesConfigFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileComparisonEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileComparisonEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileComparisonEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileComparisonEvent.to_dict()
        checksum = self.bytesConfigFileComparisonEvent.checksum

        assert self.bytesConfigFileComparisonEvent.update("not_a_dict") == False
        assert self.bytesConfigFileComparisonEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileComparisonEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileComparisonEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileComparisonEvent.checksum == checksum

        with mock.patch.object(BytesFileComparisonEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileComparisonEvent.to_dict() == {}
        with mock.patch.object(BytesFileComparisonEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileComparisonEvent.from_dict(data) == False
        with mock.patch.object(BytesFileComparisonEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileComparisonEvent.check_attributes_conformity() == False

        self.bytesConfigFileComparisonEvent.lock()
        assert self.bytesConfigFileComparisonEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileComparisonEvent.from_dict(data) == False