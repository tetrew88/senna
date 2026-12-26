"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileComparisonEvent import *

class Test_jsonConfigFileComparisonEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileComparisonEvent

            attribute:
                jsonConfigFileComparisonEvent: class to test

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
        self.jsonConfigFileComparisonEvent = JsonConfigFileComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileComparisonEvent",
            event="json config file comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileComparisonEvent",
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
        assert isinstance(self.jsonConfigFileComparisonEvent, JsonConfigFileComparisonEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, Event)
        assert isinstance(self.jsonConfigFileComparisonEvent, MainClass)
        assert isinstance(self.jsonConfigFileComparisonEvent, Exception)

        assert self.jsonConfigFileComparisonEvent.id == 1
        assert self.jsonConfigFileComparisonEvent.comparedId == 99
        assert self.jsonConfigFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.jsonConfigFileComparisonEvent.comparedClassName == "TestComparedFile"
        assert self.jsonConfigFileComparisonEvent.comparedClassId == 11
        assert self.jsonConfigFileComparisonEvent.comparedClassCode == 0x101
        assert self.jsonConfigFileComparisonEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileComparisonEvent.targetFileName == "report.json"
        assert self.jsonConfigFileComparisonEvent.targetFileSize == 100
        assert self.jsonConfigFileComparisonEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileComparisonEvent.targetId == 42
        assert self.jsonConfigFileComparisonEvent.eventType == "jsonConfigFileComparisonEvent"
        assert self.jsonConfigFileComparisonEvent.classType == "JsonConfigFileComparisonEvent"
        assert self.jsonConfigFileComparisonEvent.className == "JsonConfigFileComparisonEvent"
        assert self.jsonConfigFileComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonConfigFileComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonConfigFileComparisonEvent"
        assert defaultEvent.event == "json config file comparison event"
        assert defaultEvent.classType == "JsonConfigFileComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonConfigFileComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileComparisonEvent.to_dict()
        createdEvent = JsonConfigFileComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileComparisonEvent.to_json()
        createdEvent = JsonConfigFileComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileComparisonEvent)
        assert createdEvent.comparedId == self.jsonConfigFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.jsonConfigFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileComparisonEvent.to_bytes()
        createdEvent = JsonConfigFileComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileComparisonEvent)
        assert createdEvent.comparedId == self.jsonConfigFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.jsonConfigFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.jsonConfigFileComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.jsonConfigFileComparisonEvent.comparedId = 150
        assert self.jsonConfigFileComparisonEvent.comparedId == 150

        self.jsonConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileComparisonEvent.comparedId = 200
        self.jsonConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.jsonConfigFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.jsonConfigFileComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.jsonConfigFileComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.jsonConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileComparisonEvent.comparedClassUuid = "blocked"
        self.jsonConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.jsonConfigFileComparisonEvent.comparedClassName == "TestComparedFile"

    def test_comparedClassName_setter(self):
        self.jsonConfigFileComparisonEvent.comparedClassName = "NewComparedFile"
        assert self.jsonConfigFileComparisonEvent.comparedClassName == "NewComparedFile"

        self.jsonConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileComparisonEvent.comparedClassName = "blocked"
        self.jsonConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.jsonConfigFileComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.jsonConfigFileComparisonEvent.comparedClassId = 22
        assert self.jsonConfigFileComparisonEvent.comparedClassId == 22

        self.jsonConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileComparisonEvent.comparedClassId = 33
        self.jsonConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.jsonConfigFileComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.jsonConfigFileComparisonEvent.comparedClassCode = 0x202
        assert self.jsonConfigFileComparisonEvent.comparedClassCode == 0x202

        self.jsonConfigFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileComparisonEvent.comparedClassCode = 0x303
        self.jsonConfigFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.jsonConfigFileComparisonEvent.check_comparedId_conformity() == True
        assert self.jsonConfigFileComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.jsonConfigFileComparisonEvent.check_comparedClassName_conformity() == True
        assert self.jsonConfigFileComparisonEvent.check_comparedClassId_conformity() == True
        assert self.jsonConfigFileComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.jsonConfigFileComparisonEvent, "_comparedId", new="bad"):
            assert self.jsonConfigFileComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.jsonConfigFileComparisonEvent, "_comparedClassUuid", new=123):
            assert self.jsonConfigFileComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.jsonConfigFileComparisonEvent, "_comparedClassName", new=123):
            assert self.jsonConfigFileComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.jsonConfigFileComparisonEvent, "_comparedClassId", new="bad"):
            assert self.jsonConfigFileComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.jsonConfigFileComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.jsonConfigFileComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = JsonConfigFile(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.jsonConfigFileComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.jsonConfigFileComparisonEvent.comparedId == 202
        assert self.jsonConfigFileComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.jsonConfigFileComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.jsonConfigFileComparisonEvent.comparedClassId == 15
        assert self.jsonConfigFileComparisonEvent.comparedClassCode == 0x150

        assert self.jsonConfigFileComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.jsonConfigFileComparisonEvent._readOnly = True
        assert self.jsonConfigFileComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.jsonConfigFileComparisonEvent._readOnly = False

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

        assert self.jsonConfigFileComparisonEvent.update(updateData) == True
        assert self.jsonConfigFileComparisonEvent.id == 99
        assert self.jsonConfigFileComparisonEvent.comparedId == 303
        assert self.jsonConfigFileComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.jsonConfigFileComparisonEvent.comparedClassName == "UpdatedComparedFile"
        assert self.jsonConfigFileComparisonEvent.comparedClassId == 25
        assert self.jsonConfigFileComparisonEvent.comparedClassCode == 0x250
        assert self.jsonConfigFileComparisonEvent.targetId == 88

        assert self.jsonConfigFileComparisonEvent.update(False) == False
        assert self.jsonConfigFileComparisonEvent.update({"unknownOnly": 123}) == False

        self.jsonConfigFileComparisonEvent._readOnly = True
        assert self.jsonConfigFileComparisonEvent.update(updateData) == False
        self.jsonConfigFileComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFile"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileComparisonEvent, 'check_conformity', return_value=False):
            assert self.jsonConfigFileComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFile"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.jsonConfigFileComparisonEvent.from_dict(data) == True
        assert self.jsonConfigFileComparisonEvent.comparedId == 404
        assert self.jsonConfigFileComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.jsonConfigFileComparisonEvent.comparedClassName == "FromDictComparedFile"
        assert self.jsonConfigFileComparisonEvent.comparedClassId == 44
        assert self.jsonConfigFileComparisonEvent.comparedClassCode == 0x440

        assert self.jsonConfigFileComparisonEvent.from_dict(False) == False
        assert self.jsonConfigFileComparisonEvent.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileComparisonEvent._readOnly = True
        assert self.jsonConfigFileComparisonEvent.from_dict(data) == False
        self.jsonConfigFileComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFile" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.jsonConfigFileComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileComparisonEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileComparisonEvent.set_target_from_file, self.jsonConfigFileComparisonEvent.set_target_from_instance):
            self.jsonConfigFileComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileComparisonEvent.targetId == 55
            assert self.jsonConfigFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileComparisonEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileComparisonEvent.targetClassId == 12
            assert self.jsonConfigFileComparisonEvent.targetClassCode == 0x120
            assert self.jsonConfigFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileComparisonEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileComparisonEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileComparisonEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileComparisonEvent.targetId == 55
            assert self.jsonConfigFileComparisonEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileComparisonEvent.lock()
        assert self.jsonConfigFileComparisonEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileComparisonEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileComparisonEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileComparisonEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileComparisonEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileComparisonEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileComparisonEvent.targetFileSize == 88
        assert self.jsonConfigFileComparisonEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileComparisonEvent.targetId == 43
        assert self.jsonConfigFileComparisonEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileComparisonEvent, attrName, new=badValue):
                assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == False
                assert self.jsonConfigFileComparisonEvent.to_dict() == {}
                assert str(self.jsonConfigFileComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileComparisonEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json config file comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileComparisonEvent_identity",
            description="instance of json config file comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file comparison event_identity",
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
                JsonConfigFileComparisonEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileComparisonEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileComparisonEvent, FileEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, FileComparisonEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, JsonFileComparisonEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, ConfigFileComparisonEvent)
        assert isinstance(self.jsonConfigFileComparisonEvent, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileComparisonEvent.set_target_from_file, self.jsonConfigFileComparisonEvent.set_target_from_instance):
            self.jsonConfigFileComparisonEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileComparisonEvent.targetJsonIsValid == True
            assert self.jsonConfigFileComparisonEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileComparisonEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileComparisonEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileComparisonEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileComparisonEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileComparisonEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileComparisonEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileComparisonEvent, attrName)
            assert getattr(self.jsonConfigFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileComparisonEvent.to_dict() == {}
            assert str(self.jsonConfigFileComparisonEvent) == "class not conform"

            setattr(self.jsonConfigFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileComparisonEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileComparisonEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileComparisonEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileComparisonEvent.set_target_from_file, self.jsonConfigFileComparisonEvent.set_target_from_instance):
            self.jsonConfigFileComparisonEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileComparisonEvent.targetConfigIsValid == True
            assert self.jsonConfigFileComparisonEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileComparisonEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileComparisonEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileComparisonEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileComparisonEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileComparisonEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileComparisonEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileComparisonEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileComparisonEvent, attrName)
            assert getattr(self.jsonConfigFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileComparisonEvent.to_dict() == {}
            assert str(self.jsonConfigFileComparisonEvent) == "class not conform"

            setattr(self.jsonConfigFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileComparisonEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileComparisonEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileComparisonEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileComparisonEvent.to_dict()
        checksum = self.jsonConfigFileComparisonEvent.checksum

        assert self.jsonConfigFileComparisonEvent.update("not_a_dict") == False
        assert self.jsonConfigFileComparisonEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileComparisonEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileComparisonEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileComparisonEvent.checksum == checksum

        with mock.patch.object(JsonFileComparisonEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileComparisonEvent.to_dict() == {}
        with mock.patch.object(JsonFileComparisonEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileComparisonEvent.from_dict(data) == False
        with mock.patch.object(JsonFileComparisonEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileComparisonEvent.check_attributes_conformity() == False

        self.jsonConfigFileComparisonEvent.lock()
        assert self.jsonConfigFileComparisonEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileComparisonEvent.from_dict(data) == False