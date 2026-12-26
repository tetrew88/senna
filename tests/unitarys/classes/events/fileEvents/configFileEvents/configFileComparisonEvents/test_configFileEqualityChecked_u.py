"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileEqualityChecked import *

class Test_configFileEqualityChecked_u(unittest.TestCase):
    """
        testing class of the ConfigFileEqualityChecked

            attribute:
                configFileEqualityChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        check_equality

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
        self.configFileEqualityChecked = ConfigFileEqualityChecked(
            id=1,
            isEqual=False,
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
            event="config file equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileEqualityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileEqualityChecked, ConfigFileEqualityChecked)
        assert isinstance(self.configFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.configFileEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.configFileEqualityChecked, ConfigFileEvent)
        assert isinstance(self.configFileEqualityChecked, ClassEvent)
        assert isinstance(self.configFileEqualityChecked, Event)
        assert isinstance(self.configFileEqualityChecked, MainClass)
        assert isinstance(self.configFileEqualityChecked, Exception)

        assert self.configFileEqualityChecked.id == 1
        assert self.configFileEqualityChecked.isEqual == False
        assert self.configFileEqualityChecked.comparedId == 99
        assert self.configFileEqualityChecked.targetFilePath == "data/report.toml"
        assert self.configFileEqualityChecked.targetFileName == "report.toml"
        assert self.configFileEqualityChecked.targetFileSize == 100
        assert self.configFileEqualityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileEqualityChecked.targetId == 42
        assert self.configFileEqualityChecked.eventType == "configFileComparisonEvent"
        assert self.configFileEqualityChecked.classType == "ConfigFileEqualityChecked"
        assert self.configFileEqualityChecked.className == "ConfigFileEqualityChecked"
        assert self.configFileEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileComparisonEvent"
        assert defaultEvt.event == "config file equality checked"
        assert defaultEvt.classType == "ConfigFileEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileEqualityChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileEqualityChecked.to_dict()
        createdEvent = ConfigFileEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileEqualityChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileEqualityChecked.to_json()
        createdEvent = ConfigFileEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileEqualityChecked)
        assert createdEvent.isEqual == self.configFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.configFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileEqualityChecked.to_bytes()
        createdEvent = ConfigFileEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileEqualityChecked)
        assert createdEvent.isEqual == self.configFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.configFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.configFileEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.configFileEqualityChecked.isEqual = True
        assert self.configFileEqualityChecked.isEqual == True

        self.configFileEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileEqualityChecked.isEqual = False
        self.configFileEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.configFileEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.configFileEqualityChecked, "_isEqual", new="bad"):
            assert self.configFileEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileEqualityChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.configFileEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.configFileEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = ConfigFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = ConfigFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.configFileEqualityChecked.check_equality(inst1, inst2) == True
        assert self.configFileEqualityChecked.targetId == 10
        assert self.configFileEqualityChecked.comparedId == 20
        assert self.configFileEqualityChecked.isEqual == False

        assert self.configFileEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.configFileEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.configFileEqualityChecked._readOnly = True
        assert self.configFileEqualityChecked.check_equality(inst1, inst2) == False
        self.configFileEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileEqualityChecked.update(updateData) == True
        assert self.configFileEqualityChecked.id == 99
        assert self.configFileEqualityChecked.isEqual == True
        assert self.configFileEqualityChecked.comparedId == 88

        assert self.configFileEqualityChecked.update(False) == False
        assert self.configFileEqualityChecked.update({"unknownOnly": 123}) == False

        self.configFileEqualityChecked._readOnly = True
        assert self.configFileEqualityChecked.update(updateData) == False
        self.configFileEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.configFileEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileEqualityChecked, 'check_conformity', return_value=False):
            assert self.configFileEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.configFileEqualityChecked.from_dict(data) == True
        assert self.configFileEqualityChecked.isEqual == True

        assert self.configFileEqualityChecked.from_dict(False) == False
        assert self.configFileEqualityChecked.from_dict({"bad": "dict"}) == False

        self.configFileEqualityChecked._readOnly = True
        assert self.configFileEqualityChecked.from_dict(data) == False
        self.configFileEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.configFileEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.configFileEqualityChecked) == "class not conform"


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

        for setTarget in (self.configFileEqualityChecked.set_target_from_file, self.configFileEqualityChecked.set_target_from_instance):
            self.configFileEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileEqualityChecked.targetId == 55
            assert self.configFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.configFileEqualityChecked.targetClassName == "CustomFile"
            assert self.configFileEqualityChecked.targetClassId == 12
            assert self.configFileEqualityChecked.targetClassCode == 0x120
            assert self.configFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.configFileEqualityChecked.targetFileName == sourceFile.fileName
            assert self.configFileEqualityChecked.targetFileSize == sourceFile.fileSize
            assert self.configFileEqualityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileEqualityChecked.targetId == 55
            assert self.configFileEqualityChecked.targetFileSize == sourceFile.fileSize

        self.configFileEqualityChecked.lock()
        assert self.configFileEqualityChecked.set_target_from_file(sourceFile) == False
        assert self.configFileEqualityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileEqualityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileEqualityChecked.update({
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
        assert self.configFileEqualityChecked.targetFilePath == "data/updated.toml"
        assert self.configFileEqualityChecked.targetFileName == "updated.toml"
        assert self.configFileEqualityChecked.targetFileSize == 88
        assert self.configFileEqualityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileEqualityChecked.targetId == 43
        assert self.configFileEqualityChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.configFileEqualityChecked.checksum

        assert self.configFileEqualityChecked.check_equality(ConfigFile(id=9), MainClass(id=9)) == False
        assert self.configFileEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileEqualityChecked(
            isEqual=False,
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
            event="config file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of config file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file equality checked event_identity",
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
                ConfigFileEqualityChecked.__init_from_dict__(instance.to_dict()),
                ConfigFileEqualityChecked.__init_from_json__(instance.to_json()),
                ConfigFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileEqualityChecked, FileEvent)
        assert isinstance(self.configFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.configFileEqualityChecked, FileEqualityChecked)
        assert isinstance(self.configFileEqualityChecked, ConfigFileEvent)
        assert isinstance(self.configFileEqualityChecked, ConfigFileComparisonEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileEqualityChecked.set_target_from_file, self.configFileEqualityChecked.set_target_from_instance):
            self.configFileEqualityChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.configFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.configFileEqualityChecked.targetConfigIsValid == True
            assert self.configFileEqualityChecked.targetConfigFormat == "toml"
            assert self.configFileEqualityChecked.targetConfigIsComplete == True

            checksum = self.configFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.configFileEqualityChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileEqualityChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileEqualityChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileEqualityChecked, attrName, newValue)
            assert getattr(self.configFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileEqualityChecked, attrName, badValue)

            assert getattr(self.configFileEqualityChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileEqualityChecked, attrName)
            assert getattr(self.configFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.configFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.configFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.configFileEqualityChecked.check_attributes_conformity() == False
            assert self.configFileEqualityChecked.to_dict() == {}
            assert str(self.configFileEqualityChecked) == "class not conform"

            setattr(self.configFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.configFileEqualityChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileEqualityChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileEqualityChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileEqualityChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileEqualityChecked.to_dict()
        checksum = self.configFileEqualityChecked.checksum

        assert self.configFileEqualityChecked.update("not_a_dict") == False
        assert self.configFileEqualityChecked.update({"unknownKey": 1}) == False
        assert self.configFileEqualityChecked.from_dict("not_a_dict") == False
        assert self.configFileEqualityChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileEqualityChecked.checksum == checksum

        with mock.patch.object(FileEqualityChecked, "to_dict", return_value=False):
            assert self.configFileEqualityChecked.to_dict() == {}
        with mock.patch.object(FileEqualityChecked, "from_dict", return_value=False):
            assert self.configFileEqualityChecked.from_dict(data) == False
        with mock.patch.object(FileEqualityChecked, "check_attributes_conformity", return_value=False):
            assert self.configFileEqualityChecked.check_attributes_conformity() == False

        self.configFileEqualityChecked.lock()
        assert self.configFileEqualityChecked.update({"targetConfigIsValid": False}) == False
        assert self.configFileEqualityChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.configFileEqualityChecked.checksum

        for primary, compared in [(File(id=1), ConfigFile(id=2)), (ConfigFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.configFileEqualityChecked.check_equality(primary, compared) == False

        assert self.configFileEqualityChecked.checksum == checksum
        assert self.configFileEqualityChecked.check_equality(ConfigFile(id=1), ConfigFile(id=2)) == True
        self.configFileEqualityChecked.lock()
        assert self.configFileEqualityChecked.check_equality(ConfigFile(id=1), ConfigFile(id=2)) == False