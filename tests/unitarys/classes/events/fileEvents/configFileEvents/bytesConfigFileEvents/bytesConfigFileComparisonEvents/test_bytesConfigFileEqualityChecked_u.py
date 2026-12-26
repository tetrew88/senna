"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileEqualityChecked import *

class Test_bytesConfigFileEqualityChecked_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileEqualityChecked

            attribute:
                bytesConfigFileEqualityChecked: class to test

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
        self.bytesConfigFileEqualityChecked = BytesConfigFileEqualityChecked(
            id=1,
            isEqual=False,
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
            event="bytes config file equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileEqualityChecked",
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
        assert isinstance(self.bytesConfigFileEqualityChecked, BytesConfigFileEqualityChecked)
        assert isinstance(self.bytesConfigFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, ClassEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, Event)
        assert isinstance(self.bytesConfigFileEqualityChecked, MainClass)
        assert isinstance(self.bytesConfigFileEqualityChecked, Exception)

        assert self.bytesConfigFileEqualityChecked.id == 1
        assert self.bytesConfigFileEqualityChecked.isEqual == False
        assert self.bytesConfigFileEqualityChecked.comparedId == 99
        assert self.bytesConfigFileEqualityChecked.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileEqualityChecked.targetFileName == "report.bin"
        assert self.bytesConfigFileEqualityChecked.targetFileSize == 100
        assert self.bytesConfigFileEqualityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileEqualityChecked.targetId == 42
        assert self.bytesConfigFileEqualityChecked.eventType == "bytesConfigFileComparisonEvent"
        assert self.bytesConfigFileEqualityChecked.classType == "BytesConfigFileEqualityChecked"
        assert self.bytesConfigFileEqualityChecked.className == "BytesConfigFileEqualityChecked"
        assert self.bytesConfigFileEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileComparisonEvent"
        assert defaultEvt.event == "bytes config file equality checked"
        assert defaultEvt.classType == "BytesConfigFileEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileEqualityChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileEqualityChecked.to_dict()
        createdEvent = BytesConfigFileEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileEqualityChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileEqualityChecked.to_json()
        createdEvent = BytesConfigFileEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileEqualityChecked)
        assert createdEvent.isEqual == self.bytesConfigFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.bytesConfigFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileEqualityChecked.to_bytes()
        createdEvent = BytesConfigFileEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileEqualityChecked)
        assert createdEvent.isEqual == self.bytesConfigFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.bytesConfigFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.bytesConfigFileEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.bytesConfigFileEqualityChecked.isEqual = True
        assert self.bytesConfigFileEqualityChecked.isEqual == True

        self.bytesConfigFileEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileEqualityChecked.isEqual = False
        self.bytesConfigFileEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.bytesConfigFileEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.bytesConfigFileEqualityChecked, "_isEqual", new="bad"):
            assert self.bytesConfigFileEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileEqualityChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.bytesConfigFileEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = BytesConfigFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = BytesConfigFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.bytesConfigFileEqualityChecked.check_equality(inst1, inst2) == True
        assert self.bytesConfigFileEqualityChecked.targetId == 10
        assert self.bytesConfigFileEqualityChecked.comparedId == 20
        assert self.bytesConfigFileEqualityChecked.isEqual == False

        assert self.bytesConfigFileEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.bytesConfigFileEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.bytesConfigFileEqualityChecked._readOnly = True
        assert self.bytesConfigFileEqualityChecked.check_equality(inst1, inst2) == False
        self.bytesConfigFileEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileEqualityChecked.update(updateData) == True
        assert self.bytesConfigFileEqualityChecked.id == 99
        assert self.bytesConfigFileEqualityChecked.isEqual == True
        assert self.bytesConfigFileEqualityChecked.comparedId == 88

        assert self.bytesConfigFileEqualityChecked.update(False) == False
        assert self.bytesConfigFileEqualityChecked.update({"unknownOnly": 123}) == False

        self.bytesConfigFileEqualityChecked._readOnly = True
        assert self.bytesConfigFileEqualityChecked.update(updateData) == False
        self.bytesConfigFileEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileEqualityChecked, 'check_conformity', return_value=False):
            assert self.bytesConfigFileEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.bytesConfigFileEqualityChecked.from_dict(data) == True
        assert self.bytesConfigFileEqualityChecked.isEqual == True

        assert self.bytesConfigFileEqualityChecked.from_dict(False) == False
        assert self.bytesConfigFileEqualityChecked.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileEqualityChecked._readOnly = True
        assert self.bytesConfigFileEqualityChecked.from_dict(data) == False
        self.bytesConfigFileEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.bytesConfigFileEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileEqualityChecked) == "class not conform"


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

        for setTarget in (self.bytesConfigFileEqualityChecked.set_target_from_file, self.bytesConfigFileEqualityChecked.set_target_from_instance):
            self.bytesConfigFileEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileEqualityChecked.targetId == 55
            assert self.bytesConfigFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileEqualityChecked.targetClassName == "CustomFile"
            assert self.bytesConfigFileEqualityChecked.targetClassId == 12
            assert self.bytesConfigFileEqualityChecked.targetClassCode == 0x120
            assert self.bytesConfigFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileEqualityChecked.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileEqualityChecked.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileEqualityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileEqualityChecked.targetId == 55
            assert self.bytesConfigFileEqualityChecked.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileEqualityChecked.lock()
        assert self.bytesConfigFileEqualityChecked.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileEqualityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileEqualityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileEqualityChecked.update({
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
        assert self.bytesConfigFileEqualityChecked.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileEqualityChecked.targetFileName == "updated.bin"
        assert self.bytesConfigFileEqualityChecked.targetFileSize == 88
        assert self.bytesConfigFileEqualityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileEqualityChecked.targetId == 43
        assert self.bytesConfigFileEqualityChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesConfigFileEqualityChecked.checksum

        assert self.bytesConfigFileEqualityChecked.check_equality(BytesConfigFile(id=9), MainClass(id=9)) == False
        assert self.bytesConfigFileEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileEqualityChecked(
            isEqual=False,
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
            event="bytes config file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of bytes config file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file equality checked event_identity",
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
                BytesConfigFileEqualityChecked.__init_from_dict__(instance.to_dict()),
                BytesConfigFileEqualityChecked.__init_from_json__(instance.to_json()),
                BytesConfigFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileEqualityChecked, FileEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, FileEqualityChecked)
        assert isinstance(self.bytesConfigFileEqualityChecked, BytesFileEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, BytesFileComparisonEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, BytesFileEqualityChecked)
        assert isinstance(self.bytesConfigFileEqualityChecked, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, ConfigFileComparisonEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, ConfigFileEqualityChecked)
        assert isinstance(self.bytesConfigFileEqualityChecked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileEqualityChecked, BytesConfigFileComparisonEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileEqualityChecked.set_target_from_file, self.bytesConfigFileEqualityChecked.set_target_from_instance):
            self.bytesConfigFileEqualityChecked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileEqualityChecked.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileEqualityChecked.targetBytesFormat == "png"
            assert self.bytesConfigFileEqualityChecked.targetBytesIsBinary == True

            checksum = self.bytesConfigFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileEqualityChecked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileEqualityChecked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileEqualityChecked, attrName, newValue)
            assert getattr(self.bytesConfigFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileEqualityChecked, attrName, badValue)

            assert getattr(self.bytesConfigFileEqualityChecked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileEqualityChecked, attrName)
            assert getattr(self.bytesConfigFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileEqualityChecked.check_attributes_conformity() == False
            assert self.bytesConfigFileEqualityChecked.to_dict() == {}
            assert str(self.bytesConfigFileEqualityChecked) == "class not conform"

            setattr(self.bytesConfigFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileEqualityChecked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileEqualityChecked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileEqualityChecked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileEqualityChecked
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

        for setTarget in (self.bytesConfigFileEqualityChecked.set_target_from_file, self.bytesConfigFileEqualityChecked.set_target_from_instance):
            self.bytesConfigFileEqualityChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileEqualityChecked.targetConfigIsValid == True
            assert self.bytesConfigFileEqualityChecked.targetConfigFormat == "bytes"
            assert self.bytesConfigFileEqualityChecked.targetConfigIsComplete == True

            checksum = self.bytesConfigFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileEqualityChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileEqualityChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileEqualityChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileEqualityChecked, attrName, newValue)
            assert getattr(self.bytesConfigFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileEqualityChecked, attrName, badValue)

            assert getattr(self.bytesConfigFileEqualityChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileEqualityChecked, attrName)
            assert getattr(self.bytesConfigFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileEqualityChecked.check_attributes_conformity() == False
            assert self.bytesConfigFileEqualityChecked.to_dict() == {}
            assert str(self.bytesConfigFileEqualityChecked) == "class not conform"

            setattr(self.bytesConfigFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileEqualityChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileEqualityChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileEqualityChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileEqualityChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileEqualityChecked.to_dict()
        checksum = self.bytesConfigFileEqualityChecked.checksum

        assert self.bytesConfigFileEqualityChecked.update("not_a_dict") == False
        assert self.bytesConfigFileEqualityChecked.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileEqualityChecked.from_dict("not_a_dict") == False
        assert self.bytesConfigFileEqualityChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileEqualityChecked.checksum == checksum

        with mock.patch.object(BytesFileEqualityChecked, "to_dict", return_value=False):
            assert self.bytesConfigFileEqualityChecked.to_dict() == {}
        with mock.patch.object(BytesFileEqualityChecked, "from_dict", return_value=False):
            assert self.bytesConfigFileEqualityChecked.from_dict(data) == False
        with mock.patch.object(BytesFileEqualityChecked, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileEqualityChecked.check_attributes_conformity() == False

        self.bytesConfigFileEqualityChecked.lock()
        assert self.bytesConfigFileEqualityChecked.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileEqualityChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.bytesConfigFileEqualityChecked.checksum

        for primary, compared in [(File(id=1), BytesConfigFile(id=2)), (BytesConfigFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.bytesConfigFileEqualityChecked.check_equality(primary, compared) == False

        assert self.bytesConfigFileEqualityChecked.checksum == checksum
        assert self.bytesConfigFileEqualityChecked.check_equality(BytesConfigFile(id=1), BytesConfigFile(id=2)) == True
        self.bytesConfigFileEqualityChecked.lock()
        assert self.bytesConfigFileEqualityChecked.check_equality(BytesConfigFile(id=1), BytesConfigFile(id=2)) == False