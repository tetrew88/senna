"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileChecksumVerified import *

class Test_jsonConfigFileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileChecksumVerified

            attribute:
                jsonConfigFileChecksumVerified: class to test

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
        self.jsonConfigFileChecksumVerified = JsonConfigFileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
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
            eventType="jsonConfigFileAccessEvent",
            event="json config file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileChecksumVerified",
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
        assert isinstance(self.jsonConfigFileChecksumVerified, JsonConfigFileChecksumVerified)
        assert isinstance(self.jsonConfigFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, ClassEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, Event)
        assert isinstance(self.jsonConfigFileChecksumVerified, MainClass)
        assert isinstance(self.jsonConfigFileChecksumVerified, Exception)

        assert self.jsonConfigFileChecksumVerified.id == 1
        assert self.jsonConfigFileChecksumVerified.isValid == False
        assert self.jsonConfigFileChecksumVerified.accessorName == "integrity_checker"
        assert self.jsonConfigFileChecksumVerified.accessType == "verify"
        assert self.jsonConfigFileChecksumVerified.targetFilePath == "data/report.json"
        assert self.jsonConfigFileChecksumVerified.targetFileName == "report.json"
        assert self.jsonConfigFileChecksumVerified.targetFileSize == 100
        assert self.jsonConfigFileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileChecksumVerified.targetId == 42
        assert self.jsonConfigFileChecksumVerified.eventType == "jsonConfigFileAccessEvent"
        assert self.jsonConfigFileChecksumVerified.classType == "JsonConfigFileChecksumVerified"
        assert self.jsonConfigFileChecksumVerified.className == "JsonConfigFileChecksumVerified"
        assert self.jsonConfigFileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileAccessEvent"
        assert defaultEvt.event == "json config file checksum verified"
        assert defaultEvt.classType == "JsonConfigFileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileChecksumVerified.to_dict()
        createdEvent = JsonConfigFileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileChecksumVerified.to_json()
        createdEvent = JsonConfigFileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileChecksumVerified)
        assert createdEvent.isValid == self.jsonConfigFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.jsonConfigFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileChecksumVerified.to_bytes()
        createdEvent = JsonConfigFileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileChecksumVerified)
        assert createdEvent.isValid == self.jsonConfigFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.jsonConfigFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.jsonConfigFileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.jsonConfigFileChecksumVerified.isValid = True
        assert self.jsonConfigFileChecksumVerified.isValid == True

        self.jsonConfigFileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileChecksumVerified.isValid = False
        self.jsonConfigFileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.jsonConfigFileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.jsonConfigFileChecksumVerified, "_isValid", new="bad"):
            assert self.jsonConfigFileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.jsonConfigFileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = JsonConfigFile(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.jsonConfigFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.jsonConfigFileChecksumVerified.targetId == 202
        assert self.jsonConfigFileChecksumVerified.isValid == True

        assert self.jsonConfigFileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.jsonConfigFileChecksumVerified.isValid == False

        assert self.jsonConfigFileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.jsonConfigFileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.jsonConfigFileChecksumVerified._readOnly = True
        assert self.jsonConfigFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.jsonConfigFileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileChecksumVerified.update(updateData) == True
        assert self.jsonConfigFileChecksumVerified.id == 99
        assert self.jsonConfigFileChecksumVerified.isValid == True
        assert self.jsonConfigFileChecksumVerified.accessorName == "security_guard"

        assert self.jsonConfigFileChecksumVerified.update(False) == False
        assert self.jsonConfigFileChecksumVerified.update({"unknownOnly": 123}) == False

        self.jsonConfigFileChecksumVerified._readOnly = True
        assert self.jsonConfigFileChecksumVerified.update(updateData) == False
        self.jsonConfigFileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileChecksumVerified, 'check_conformity', return_value=False):
            assert self.jsonConfigFileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.jsonConfigFileChecksumVerified.from_dict(data) == True
        assert self.jsonConfigFileChecksumVerified.isValid == True

        assert self.jsonConfigFileChecksumVerified.from_dict(False) == False
        assert self.jsonConfigFileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileChecksumVerified._readOnly = True
        assert self.jsonConfigFileChecksumVerified.from_dict(data) == False
        self.jsonConfigFileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.jsonConfigFileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileChecksumVerified) == "class not conform"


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

        for setTarget in (self.jsonConfigFileChecksumVerified.set_target_from_file, self.jsonConfigFileChecksumVerified.set_target_from_instance):
            self.jsonConfigFileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileChecksumVerified.targetId == 55
            assert self.jsonConfigFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileChecksumVerified.targetClassName == "CustomFile"
            assert self.jsonConfigFileChecksumVerified.targetClassId == 12
            assert self.jsonConfigFileChecksumVerified.targetClassCode == 0x120
            assert self.jsonConfigFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileChecksumVerified.targetId == 55
            assert self.jsonConfigFileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileChecksumVerified.lock()
        assert self.jsonConfigFileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileChecksumVerified.update({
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
        assert self.jsonConfigFileChecksumVerified.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileChecksumVerified.targetFileName == "updated.json"
        assert self.jsonConfigFileChecksumVerified.targetFileSize == 88
        assert self.jsonConfigFileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileChecksumVerified.targetId == 43
        assert self.jsonConfigFileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonConfigFileChecksumVerified.checksum

        assert self.jsonConfigFileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.jsonConfigFileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="fileAccessEvent_identity",
            event="json config file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of json config file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file checksum verified event_identity",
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
                JsonConfigFileChecksumVerified.__init_from_dict__(instance.to_dict()),
                JsonConfigFileChecksumVerified.__init_from_json__(instance.to_json()),
                JsonConfigFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileChecksumVerified, FileEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.jsonConfigFileChecksumVerified, JsonFileEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, JsonFileAccessEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, JsonFileChecksumVerified)
        assert isinstance(self.jsonConfigFileChecksumVerified, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, ConfigFileAccessEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, ConfigFileChecksumVerified)
        assert isinstance(self.jsonConfigFileChecksumVerified, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileChecksumVerified, JsonConfigFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileChecksumVerified.set_target_from_file, self.jsonConfigFileChecksumVerified.set_target_from_instance):
            self.jsonConfigFileChecksumVerified.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileChecksumVerified.targetJsonIsValid == True
            assert self.jsonConfigFileChecksumVerified.targetJsonRootType == "object"
            assert self.jsonConfigFileChecksumVerified.targetJsonLength == 2

            checksum = self.jsonConfigFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileChecksumVerified.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileChecksumVerified()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileChecksumVerified, attrName, newValue)
            assert getattr(self.jsonConfigFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileChecksumVerified, attrName, badValue)

            assert getattr(self.jsonConfigFileChecksumVerified, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileChecksumVerified, attrName)
            assert getattr(self.jsonConfigFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileChecksumVerified.check_attributes_conformity() == False
            assert self.jsonConfigFileChecksumVerified.to_dict() == {}
            assert str(self.jsonConfigFileChecksumVerified) == "class not conform"

            setattr(self.jsonConfigFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.jsonConfigFileChecksumVerified.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileChecksumVerified.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileChecksumVerified.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileChecksumVerified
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

        for setTarget in (self.jsonConfigFileChecksumVerified.set_target_from_file, self.jsonConfigFileChecksumVerified.set_target_from_instance):
            self.jsonConfigFileChecksumVerified.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileChecksumVerified.targetConfigIsValid == True
            assert self.jsonConfigFileChecksumVerified.targetConfigFormat == "json"
            assert self.jsonConfigFileChecksumVerified.targetConfigIsComplete == True

            checksum = self.jsonConfigFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileChecksumVerified.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileChecksumVerified()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileChecksumVerified(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileChecksumVerified, attrName, newValue)
            assert getattr(self.jsonConfigFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileChecksumVerified, attrName, badValue)

            assert getattr(self.jsonConfigFileChecksumVerified, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileChecksumVerified, attrName)
            assert getattr(self.jsonConfigFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileChecksumVerified.check_attributes_conformity() == False
            assert self.jsonConfigFileChecksumVerified.to_dict() == {}
            assert str(self.jsonConfigFileChecksumVerified) == "class not conform"

            setattr(self.jsonConfigFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.jsonConfigFileChecksumVerified.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileChecksumVerified.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileChecksumVerified.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileChecksumVerified
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileChecksumVerified.to_dict()
        checksum = self.jsonConfigFileChecksumVerified.checksum

        assert self.jsonConfigFileChecksumVerified.update("not_a_dict") == False
        assert self.jsonConfigFileChecksumVerified.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileChecksumVerified.from_dict("not_a_dict") == False
        assert self.jsonConfigFileChecksumVerified.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileChecksumVerified.checksum == checksum

        with mock.patch.object(JsonFileChecksumVerified, "to_dict", return_value=False):
            assert self.jsonConfigFileChecksumVerified.to_dict() == {}
        with mock.patch.object(JsonFileChecksumVerified, "from_dict", return_value=False):
            assert self.jsonConfigFileChecksumVerified.from_dict(data) == False
        with mock.patch.object(JsonFileChecksumVerified, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileChecksumVerified.check_attributes_conformity() == False

        self.jsonConfigFileChecksumVerified.lock()
        assert self.jsonConfigFileChecksumVerified.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileChecksumVerified.from_dict(data) == False