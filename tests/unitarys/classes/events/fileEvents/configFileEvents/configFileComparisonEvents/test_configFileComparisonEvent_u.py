"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileComparisonEvent import *

class Test_configFileComparisonEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileComparisonEvent

            attribute:
                configFileComparisonEvent: class to test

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
        self.configFileComparisonEvent = ConfigFileComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileComparisonEvent",
            event="config file comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileComparisonEvent",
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
        assert isinstance(self.configFileComparisonEvent, ConfigFileComparisonEvent)
        assert isinstance(self.configFileComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.configFileComparisonEvent, ConfigFileEvent)
        assert isinstance(self.configFileComparisonEvent, ClassEvent)
        assert isinstance(self.configFileComparisonEvent, Event)
        assert isinstance(self.configFileComparisonEvent, MainClass)
        assert isinstance(self.configFileComparisonEvent, Exception)

        assert self.configFileComparisonEvent.id == 1
        assert self.configFileComparisonEvent.comparedId == 99
        assert self.configFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.configFileComparisonEvent.comparedClassName == "TestComparedFile"
        assert self.configFileComparisonEvent.comparedClassId == 11
        assert self.configFileComparisonEvent.comparedClassCode == 0x101
        assert self.configFileComparisonEvent.targetFilePath == "data/report.toml"
        assert self.configFileComparisonEvent.targetFileName == "report.toml"
        assert self.configFileComparisonEvent.targetFileSize == 100
        assert self.configFileComparisonEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileComparisonEvent.targetId == 42
        assert self.configFileComparisonEvent.eventType == "configFileComparisonEvent"
        assert self.configFileComparisonEvent.classType == "ConfigFileComparisonEvent"
        assert self.configFileComparisonEvent.className == "ConfigFileComparisonEvent"
        assert self.configFileComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ConfigFileComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "configFileComparisonEvent"
        assert defaultEvent.event == "config file comparison event"
        assert defaultEvent.classType == "ConfigFileComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ConfigFileComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileComparisonEvent.to_dict()
        createdEvent = ConfigFileComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileComparisonEvent.to_json()
        createdEvent = ConfigFileComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileComparisonEvent)
        assert createdEvent.comparedId == self.configFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.configFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileComparisonEvent.to_bytes()
        createdEvent = ConfigFileComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileComparisonEvent)
        assert createdEvent.comparedId == self.configFileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.configFileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.configFileComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.configFileComparisonEvent.comparedId = 150
        assert self.configFileComparisonEvent.comparedId == 150

        self.configFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileComparisonEvent.comparedId = 200
        self.configFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.configFileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.configFileComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.configFileComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.configFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileComparisonEvent.comparedClassUuid = "blocked"
        self.configFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.configFileComparisonEvent.comparedClassName == "TestComparedFile"

    def test_comparedClassName_setter(self):
        self.configFileComparisonEvent.comparedClassName = "NewComparedFile"
        assert self.configFileComparisonEvent.comparedClassName == "NewComparedFile"

        self.configFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileComparisonEvent.comparedClassName = "blocked"
        self.configFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.configFileComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.configFileComparisonEvent.comparedClassId = 22
        assert self.configFileComparisonEvent.comparedClassId == 22

        self.configFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileComparisonEvent.comparedClassId = 33
        self.configFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.configFileComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.configFileComparisonEvent.comparedClassCode = 0x202
        assert self.configFileComparisonEvent.comparedClassCode == 0x202

        self.configFileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileComparisonEvent.comparedClassCode = 0x303
        self.configFileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.configFileComparisonEvent.check_comparedId_conformity() == True
        assert self.configFileComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.configFileComparisonEvent.check_comparedClassName_conformity() == True
        assert self.configFileComparisonEvent.check_comparedClassId_conformity() == True
        assert self.configFileComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.configFileComparisonEvent, "_comparedId", new="bad"):
            assert self.configFileComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.configFileComparisonEvent, "_comparedClassUuid", new=123):
            assert self.configFileComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.configFileComparisonEvent, "_comparedClassName", new=123):
            assert self.configFileComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.configFileComparisonEvent, "_comparedClassId", new="bad"):
            assert self.configFileComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.configFileComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.configFileComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.configFileComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.configFileComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = ConfigFile(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.configFileComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.configFileComparisonEvent.comparedId == 202
        assert self.configFileComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.configFileComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.configFileComparisonEvent.comparedClassId == 15
        assert self.configFileComparisonEvent.comparedClassCode == 0x150

        assert self.configFileComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.configFileComparisonEvent._readOnly = True
        assert self.configFileComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.configFileComparisonEvent._readOnly = False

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

        assert self.configFileComparisonEvent.update(updateData) == True
        assert self.configFileComparisonEvent.id == 99
        assert self.configFileComparisonEvent.comparedId == 303
        assert self.configFileComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.configFileComparisonEvent.comparedClassName == "UpdatedComparedFile"
        assert self.configFileComparisonEvent.comparedClassId == 25
        assert self.configFileComparisonEvent.comparedClassCode == 0x250
        assert self.configFileComparisonEvent.targetId == 88

        assert self.configFileComparisonEvent.update(False) == False
        assert self.configFileComparisonEvent.update({"unknownOnly": 123}) == False

        self.configFileComparisonEvent._readOnly = True
        assert self.configFileComparisonEvent.update(updateData) == False
        self.configFileComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFile"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.configFileComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileComparisonEvent, 'check_conformity', return_value=False):
            assert self.configFileComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFile"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.configFileComparisonEvent.from_dict(data) == True
        assert self.configFileComparisonEvent.comparedId == 404
        assert self.configFileComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.configFileComparisonEvent.comparedClassName == "FromDictComparedFile"
        assert self.configFileComparisonEvent.comparedClassId == 44
        assert self.configFileComparisonEvent.comparedClassCode == 0x440

        assert self.configFileComparisonEvent.from_dict(False) == False
        assert self.configFileComparisonEvent.from_dict({"bad": "dict"}) == False

        self.configFileComparisonEvent._readOnly = True
        assert self.configFileComparisonEvent.from_dict(data) == False
        self.configFileComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFile" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.configFileComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.configFileComparisonEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.configFileComparisonEvent.set_target_from_file, self.configFileComparisonEvent.set_target_from_instance):
            self.configFileComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileComparisonEvent.targetId == 55
            assert self.configFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileComparisonEvent.targetClassName == "CustomFile"
            assert self.configFileComparisonEvent.targetClassId == 12
            assert self.configFileComparisonEvent.targetClassCode == 0x120
            assert self.configFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.configFileComparisonEvent.targetFileName == sourceFile.fileName
            assert self.configFileComparisonEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileComparisonEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileComparisonEvent.targetId == 55
            assert self.configFileComparisonEvent.targetFileSize == sourceFile.fileSize

        self.configFileComparisonEvent.lock()
        assert self.configFileComparisonEvent.set_target_from_file(sourceFile) == False
        assert self.configFileComparisonEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileComparisonEvent.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileComparisonEvent.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.configFileComparisonEvent.targetFilePath == "data/updated.toml"
        assert self.configFileComparisonEvent.targetFileName == "updated.toml"
        assert self.configFileComparisonEvent.targetFileSize == 88
        assert self.configFileComparisonEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileComparisonEvent.targetId == 43
        assert self.configFileComparisonEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileComparisonEvent, attrName, new=badValue):
                assert self.configFileComparisonEvent.check_attributes_conformity() == False
                assert self.configFileComparisonEvent.to_dict() == {}
                assert str(self.configFileComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileComparisonEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileComparisonEvent)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            event="config file comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileComparisonEvent_identity",
            description="instance of config file comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file comparison event_identity",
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
                ConfigFileComparisonEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileComparisonEvent.__init_from_json__(instance.to_json()),
                ConfigFileComparisonEvent.__init_from_bytes__(instance.to_bytes())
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


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileComparisonEvent, FileEvent)
        assert isinstance(self.configFileComparisonEvent, FileComparisonEvent)
        assert isinstance(self.configFileComparisonEvent, ConfigFileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileComparisonEvent.set_target_from_file, self.configFileComparisonEvent.set_target_from_instance):
            self.configFileComparisonEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.configFileComparisonEvent.targetConfigIsValid == True
            assert self.configFileComparisonEvent.targetConfigFormat == "toml"
            assert self.configFileComparisonEvent.targetConfigIsComplete == True

            checksum = self.configFileComparisonEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileComparisonEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileComparisonEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileComparisonEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileComparisonEvent, attrName, newValue)
            assert getattr(self.configFileComparisonEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileComparisonEvent, attrName, badValue)

            assert getattr(self.configFileComparisonEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileComparisonEvent, attrName)
            assert getattr(self.configFileComparisonEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileComparisonEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileComparisonEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileComparisonEvent.check_attributes_conformity() == False
            assert self.configFileComparisonEvent.to_dict() == {}
            assert str(self.configFileComparisonEvent) == "class not conform"

            setattr(self.configFileComparisonEvent, f"_{attrName}", goodValue)
            assert self.configFileComparisonEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileComparisonEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileComparisonEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileComparisonEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileComparisonEvent.to_dict()
        checksum = self.configFileComparisonEvent.checksum

        assert self.configFileComparisonEvent.update("not_a_dict") == False
        assert self.configFileComparisonEvent.update({"unknownKey": 1}) == False
        assert self.configFileComparisonEvent.from_dict("not_a_dict") == False
        assert self.configFileComparisonEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileComparisonEvent.checksum == checksum

        with mock.patch.object(FileComparisonEvent, "to_dict", return_value=False):
            assert self.configFileComparisonEvent.to_dict() == {}
        with mock.patch.object(FileComparisonEvent, "from_dict", return_value=False):
            assert self.configFileComparisonEvent.from_dict(data) == False
        with mock.patch.object(FileComparisonEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileComparisonEvent.check_attributes_conformity() == False

        self.configFileComparisonEvent.lock()
        assert self.configFileComparisonEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileComparisonEvent.from_dict(data) == False