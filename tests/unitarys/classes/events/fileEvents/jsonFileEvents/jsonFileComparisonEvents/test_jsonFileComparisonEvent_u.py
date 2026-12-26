"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileComparisonEvent import *

class Test_jsonFileComparisonEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileComparisonEvent

            attribute:
                jsonFileComparisonEvent: class to test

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
        self.jsonFileComparisonEvent = JsonFileComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileComparisonEvent",
            event="json file comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileComparisonEvent",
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
        assert isinstance(self.jsonFileComparisonEvent, JsonFileComparisonEvent)
        assert isinstance(self.jsonFileComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.jsonFileComparisonEvent, JsonFileEvent)
        assert isinstance(self.jsonFileComparisonEvent, ClassEvent)
        assert isinstance(self.jsonFileComparisonEvent, Event)
        assert isinstance(self.jsonFileComparisonEvent, MainClass)
        assert isinstance(self.jsonFileComparisonEvent, Exception)

        assert self.jsonFileComparisonEvent.id == 1
        assert self.jsonFileComparisonEvent.comparedId == 99
        assert self.jsonFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.jsonFileComparisonEvent.comparedClassName == "TestComparedFile"
        assert self.jsonFileComparisonEvent.comparedClassId == 11
        assert self.jsonFileComparisonEvent.comparedClassCode == 0x101
        assert self.jsonFileComparisonEvent.targetFilePath == "data/report.json"
        assert self.jsonFileComparisonEvent.targetFileName == "report.json"
        assert self.jsonFileComparisonEvent.targetFileSize == 100
        assert self.jsonFileComparisonEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileComparisonEvent.targetId == 42
        assert self.jsonFileComparisonEvent.eventType == "jsonFileComparisonEvent"
        assert self.jsonFileComparisonEvent.classType == "JsonFileComparisonEvent"
        assert self.jsonFileComparisonEvent.className == "JsonFileComparisonEvent"
        assert self.jsonFileComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonFileComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonFileComparisonEvent"
        assert defaultEvent.event == "json file comparison event"
        assert defaultEvent.classType == "JsonFileComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonFileComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(JsonFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileComparisonEvent.to_dict()
        createdEvent = JsonFileComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileComparisonEvent.to_json()
        createdEvent = JsonFileComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileComparisonEvent)
        assert createdEvent.comparedId == self.jsonFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.jsonFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileComparisonEvent.to_bytes()
        createdEvent = JsonFileComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileComparisonEvent)
        assert createdEvent.comparedId == self.jsonFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.jsonFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.jsonFileComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.jsonFileComparisonEvent.comparedId = 150
        assert self.jsonFileComparisonEvent.comparedId == 150

        self.jsonFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileComparisonEvent.comparedId = 200
        self.jsonFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.jsonFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.jsonFileComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.jsonFileComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.jsonFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileComparisonEvent.comparedClassUuid = "blocked"
        self.jsonFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.jsonFileComparisonEvent.comparedClassName == "TestComparedFile"

    def test_comparedClassName_setter(self):
        self.jsonFileComparisonEvent.comparedClassName = "NewComparedFile"
        assert self.jsonFileComparisonEvent.comparedClassName == "NewComparedFile"

        self.jsonFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileComparisonEvent.comparedClassName = "blocked"
        self.jsonFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.jsonFileComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.jsonFileComparisonEvent.comparedClassId = 22
        assert self.jsonFileComparisonEvent.comparedClassId == 22

        self.jsonFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileComparisonEvent.comparedClassId = 33
        self.jsonFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.jsonFileComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.jsonFileComparisonEvent.comparedClassCode = 0x202
        assert self.jsonFileComparisonEvent.comparedClassCode == 0x202

        self.jsonFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileComparisonEvent.comparedClassCode = 0x303
        self.jsonFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.jsonFileComparisonEvent.check_comparedId_conformity() == True
        assert self.jsonFileComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.jsonFileComparisonEvent.check_comparedClassName_conformity() == True
        assert self.jsonFileComparisonEvent.check_comparedClassId_conformity() == True
        assert self.jsonFileComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.jsonFileComparisonEvent, "_comparedId", new="bad"):
            assert self.jsonFileComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.jsonFileComparisonEvent, "_comparedClassUuid", new=123):
            assert self.jsonFileComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.jsonFileComparisonEvent, "_comparedClassName", new=123):
            assert self.jsonFileComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.jsonFileComparisonEvent, "_comparedClassId", new="bad"):
            assert self.jsonFileComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.jsonFileComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.jsonFileComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.jsonFileComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.jsonFileComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = JsonFile(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.jsonFileComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.jsonFileComparisonEvent.comparedId == 202
        assert self.jsonFileComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.jsonFileComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.jsonFileComparisonEvent.comparedClassId == 15
        assert self.jsonFileComparisonEvent.comparedClassCode == 0x150

        assert self.jsonFileComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.jsonFileComparisonEvent._readOnly = True
        assert self.jsonFileComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.jsonFileComparisonEvent._readOnly = False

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

        assert self.jsonFileComparisonEvent.update(updateData) == True
        assert self.jsonFileComparisonEvent.id == 99
        assert self.jsonFileComparisonEvent.comparedId == 303
        assert self.jsonFileComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.jsonFileComparisonEvent.comparedClassName == "UpdatedComparedFile"
        assert self.jsonFileComparisonEvent.comparedClassId == 25
        assert self.jsonFileComparisonEvent.comparedClassCode == 0x250
        assert self.jsonFileComparisonEvent.targetId == 88

        assert self.jsonFileComparisonEvent.update(False) == False
        assert self.jsonFileComparisonEvent.update({"unknownOnly": 123}) == False

        self.jsonFileComparisonEvent._readOnly = True
        assert self.jsonFileComparisonEvent.update(updateData) == False
        self.jsonFileComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFile"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.jsonFileComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileComparisonEvent, 'check_conformity', return_value=False):
            assert self.jsonFileComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFile"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.jsonFileComparisonEvent.from_dict(data) == True
        assert self.jsonFileComparisonEvent.comparedId == 404
        assert self.jsonFileComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.jsonFileComparisonEvent.comparedClassName == "FromDictComparedFile"
        assert self.jsonFileComparisonEvent.comparedClassId == 44
        assert self.jsonFileComparisonEvent.comparedClassCode == 0x440

        assert self.jsonFileComparisonEvent.from_dict(False) == False
        assert self.jsonFileComparisonEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileComparisonEvent._readOnly = True
        assert self.jsonFileComparisonEvent.from_dict(data) == False
        self.jsonFileComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFile" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.jsonFileComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.jsonFileComparisonEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileComparisonEvent.set_target_from_file, self.jsonFileComparisonEvent.set_target_from_instance):
            self.jsonFileComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileComparisonEvent.targetId == 55
            assert self.jsonFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileComparisonEvent.targetClassName == "CustomFile"
            assert self.jsonFileComparisonEvent.targetClassId == 12
            assert self.jsonFileComparisonEvent.targetClassCode == 0x120
            assert self.jsonFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileComparisonEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileComparisonEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileComparisonEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileComparisonEvent.targetId == 55
            assert self.jsonFileComparisonEvent.targetFileSize == sourceFile.fileSize

        self.jsonFileComparisonEvent.lock()
        assert self.jsonFileComparisonEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileComparisonEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileComparisonEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileComparisonEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileComparisonEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileComparisonEvent.targetFileName == "updated.json"
        assert self.jsonFileComparisonEvent.targetFileSize == 88
        assert self.jsonFileComparisonEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileComparisonEvent.targetId == 43
        assert self.jsonFileComparisonEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileComparisonEvent, attrName, new=badValue):
                assert self.jsonFileComparisonEvent.check_attributes_conformity() == False
                assert self.jsonFileComparisonEvent.to_dict() == {}
                assert str(self.jsonFileComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileComparisonEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileComparisonEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileComparisonEvent_identity",
            description="instance of json file comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file comparison event_identity",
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
                JsonFileComparisonEvent.__init_from_dict__(instance.to_dict()),
                JsonFileComparisonEvent.__init_from_json__(instance.to_json()),
                JsonFileComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileComparisonEvent, FileEvent)
        assert isinstance(self.jsonFileComparisonEvent, FileComparisonEvent)
        assert isinstance(self.jsonFileComparisonEvent, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileComparisonEvent.set_target_from_file, self.jsonFileComparisonEvent.set_target_from_instance):
            self.jsonFileComparisonEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileComparisonEvent.targetJsonIsValid == True
            assert self.jsonFileComparisonEvent.targetJsonRootType == "object"
            assert self.jsonFileComparisonEvent.targetJsonLength == 2

            checksum = self.jsonFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileComparisonEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileComparisonEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileComparisonEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileComparisonEvent, attrName, newValue)
            assert getattr(self.jsonFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileComparisonEvent, attrName, badValue)

            assert getattr(self.jsonFileComparisonEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileComparisonEvent, attrName)
            assert getattr(self.jsonFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileComparisonEvent.check_attributes_conformity() == False
            assert self.jsonFileComparisonEvent.to_dict() == {}
            assert str(self.jsonFileComparisonEvent) == "class not conform"

            setattr(self.jsonFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.jsonFileComparisonEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileComparisonEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileComparisonEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileComparisonEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileComparisonEvent.to_dict()
        checksum = self.jsonFileComparisonEvent.checksum

        assert self.jsonFileComparisonEvent.update("not_a_dict") == False
        assert self.jsonFileComparisonEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileComparisonEvent.from_dict("not_a_dict") == False
        assert self.jsonFileComparisonEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileComparisonEvent.checksum == checksum

        with mock.patch.object(FileComparisonEvent, "to_dict", return_value=False):
            assert self.jsonFileComparisonEvent.to_dict() == {}
        with mock.patch.object(FileComparisonEvent, "from_dict", return_value=False):
            assert self.jsonFileComparisonEvent.from_dict(data) == False
        with mock.patch.object(FileComparisonEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileComparisonEvent.check_attributes_conformity() == False

        self.jsonFileComparisonEvent.lock()
        assert self.jsonFileComparisonEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileComparisonEvent.from_dict(data) == False
