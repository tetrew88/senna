"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileChecksumVerified import *

class Test_jsonFileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the JsonFileChecksumVerified

            attribute:
                jsonFileChecksumVerified: class to test

            test list:
                class conformity
                creation

                properties:
                    isValid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isValid_conformity
                        check_attributes_conformity

                    verify methods:
                        verify_instance_checksum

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileChecksumVerified = JsonFileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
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
            eventType="jsonFileAccessEvent",
            event="json file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileChecksumVerified, JsonFileChecksumVerified)
        assert isinstance(self.jsonFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.jsonFileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.jsonFileChecksumVerified, JsonFileEvent)
        assert isinstance(self.jsonFileChecksumVerified, ClassEvent)
        assert isinstance(self.jsonFileChecksumVerified, Event)
        assert isinstance(self.jsonFileChecksumVerified, MainClass)
        assert isinstance(self.jsonFileChecksumVerified, Exception)

        assert self.jsonFileChecksumVerified.id == 1
        assert self.jsonFileChecksumVerified.isValid == False
        assert self.jsonFileChecksumVerified.accessorName == "integrity_checker"
        assert self.jsonFileChecksumVerified.accessType == "verify"
        assert self.jsonFileChecksumVerified.targetFilePath == "data/report.json"
        assert self.jsonFileChecksumVerified.targetFileName == "report.json"
        assert self.jsonFileChecksumVerified.targetFileSize == 100
        assert self.jsonFileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileChecksumVerified.targetId == 42
        assert self.jsonFileChecksumVerified.eventType == "jsonFileAccessEvent"
        assert self.jsonFileChecksumVerified.classType == "JsonFileChecksumVerified"
        assert self.jsonFileChecksumVerified.className == "JsonFileChecksumVerified"
        assert self.jsonFileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileAccessEvent"
        assert defaultEvt.event == "json file checksum verified"
        assert defaultEvt.classType == "JsonFileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            JsonFileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            JsonFileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileChecksumVerified.to_dict()
        createdEvent = JsonFileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileChecksumVerified.to_json()
        createdEvent = JsonFileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileChecksumVerified)
        assert createdEvent.isValid == self.jsonFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.jsonFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileChecksumVerified.to_bytes()
        createdEvent = JsonFileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileChecksumVerified)
        assert createdEvent.isValid == self.jsonFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.jsonFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.jsonFileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.jsonFileChecksumVerified.isValid = True
        assert self.jsonFileChecksumVerified.isValid == True

        self.jsonFileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileChecksumVerified.isValid = False
        self.jsonFileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.jsonFileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.jsonFileChecksumVerified, "_isValid", new="bad"):
            assert self.jsonFileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.jsonFileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.jsonFileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = JsonFile(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.jsonFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.jsonFileChecksumVerified.targetId == 202
        assert self.jsonFileChecksumVerified.isValid == True

        assert self.jsonFileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.jsonFileChecksumVerified.isValid == False

        assert self.jsonFileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.jsonFileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.jsonFileChecksumVerified._readOnly = True
        assert self.jsonFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.jsonFileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.jsonFileChecksumVerified.update(updateData) == True
        assert self.jsonFileChecksumVerified.id == 99
        assert self.jsonFileChecksumVerified.isValid == True
        assert self.jsonFileChecksumVerified.accessorName == "security_guard"

        assert self.jsonFileChecksumVerified.update(False) == False
        assert self.jsonFileChecksumVerified.update({"unknownOnly": 123}) == False

        self.jsonFileChecksumVerified._readOnly = True
        assert self.jsonFileChecksumVerified.update(updateData) == False
        self.jsonFileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.jsonFileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileChecksumVerified, 'check_conformity', return_value=False):
            assert self.jsonFileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.jsonFileChecksumVerified.from_dict(data) == True
        assert self.jsonFileChecksumVerified.isValid == True

        assert self.jsonFileChecksumVerified.from_dict(False) == False
        assert self.jsonFileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.jsonFileChecksumVerified._readOnly = True
        assert self.jsonFileChecksumVerified.from_dict(data) == False
        self.jsonFileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.jsonFileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.jsonFileChecksumVerified) == "class not conform"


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

        for setTarget in (self.jsonFileChecksumVerified.set_target_from_file, self.jsonFileChecksumVerified.set_target_from_instance):
            self.jsonFileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileChecksumVerified.targetId == 55
            assert self.jsonFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.jsonFileChecksumVerified.targetClassName == "CustomFile"
            assert self.jsonFileChecksumVerified.targetClassId == 12
            assert self.jsonFileChecksumVerified.targetClassCode == 0x120
            assert self.jsonFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.jsonFileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.jsonFileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.jsonFileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileChecksumVerified.targetId == 55
            assert self.jsonFileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.jsonFileChecksumVerified.lock()
        assert self.jsonFileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.jsonFileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileChecksumVerified.update({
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
        assert self.jsonFileChecksumVerified.targetFilePath == "data/updated.json"
        assert self.jsonFileChecksumVerified.targetFileName == "updated.json"
        assert self.jsonFileChecksumVerified.targetFileSize == 88
        assert self.jsonFileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileChecksumVerified.targetId == 43
        assert self.jsonFileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonFileChecksumVerified.checksum

        assert self.jsonFileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.jsonFileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="fileAccessEvent_identity",
            event="json file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of json file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file checksum verified event_identity",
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
                JsonFileChecksumVerified.__init_from_dict__(instance.to_dict()),
                JsonFileChecksumVerified.__init_from_json__(instance.to_json()),
                JsonFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileChecksumVerified, FileEvent)
        assert isinstance(self.jsonFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.jsonFileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.jsonFileChecksumVerified, JsonFileEvent)
        assert isinstance(self.jsonFileChecksumVerified, JsonFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileChecksumVerified.set_target_from_file, self.jsonFileChecksumVerified.set_target_from_instance):
            self.jsonFileChecksumVerified.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.jsonFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.jsonFileChecksumVerified.targetJsonIsValid == True
            assert self.jsonFileChecksumVerified.targetJsonRootType == "object"
            assert self.jsonFileChecksumVerified.targetJsonLength == 2

            checksum = self.jsonFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileChecksumVerified.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileChecksumVerified()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileChecksumVerified(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileChecksumVerified(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileChecksumVerified(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileChecksumVerified, attrName, newValue)
            assert getattr(self.jsonFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileChecksumVerified, attrName, badValue)

            assert getattr(self.jsonFileChecksumVerified, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileChecksumVerified, attrName)
            assert getattr(self.jsonFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.jsonFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.jsonFileChecksumVerified.check_attributes_conformity() == False
            assert self.jsonFileChecksumVerified.to_dict() == {}
            assert str(self.jsonFileChecksumVerified) == "class not conform"

            setattr(self.jsonFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.jsonFileChecksumVerified.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileChecksumVerified.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileChecksumVerified.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileChecksumVerified
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileChecksumVerified.to_dict()
        checksum = self.jsonFileChecksumVerified.checksum

        assert self.jsonFileChecksumVerified.update("not_a_dict") == False
        assert self.jsonFileChecksumVerified.update({"unknownKey": 1}) == False
        assert self.jsonFileChecksumVerified.from_dict("not_a_dict") == False
        assert self.jsonFileChecksumVerified.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileChecksumVerified.checksum == checksum

        with mock.patch.object(FileChecksumVerified, "to_dict", return_value=False):
            assert self.jsonFileChecksumVerified.to_dict() == {}
        with mock.patch.object(FileChecksumVerified, "from_dict", return_value=False):
            assert self.jsonFileChecksumVerified.from_dict(data) == False
        with mock.patch.object(FileChecksumVerified, "check_attributes_conformity", return_value=False):
            assert self.jsonFileChecksumVerified.check_attributes_conformity() == False

        self.jsonFileChecksumVerified.lock()
        assert self.jsonFileChecksumVerified.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileChecksumVerified.from_dict(data) == False
