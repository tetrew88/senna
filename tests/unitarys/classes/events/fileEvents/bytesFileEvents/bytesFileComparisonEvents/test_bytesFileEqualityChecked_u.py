"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileEqualityChecked import *

class Test_bytesFileEqualityChecked_u(unittest.TestCase):
    """
        testing class of the BytesFileEqualityChecked

            attribute:
                bytesFileEqualityChecked: class to test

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
        self.bytesFileEqualityChecked = BytesFileEqualityChecked(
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
            eventType="bytesFileComparisonEvent",
            event="bytes file equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileEqualityChecked",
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
        assert isinstance(self.bytesFileEqualityChecked, BytesFileEqualityChecked)
        assert isinstance(self.bytesFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.bytesFileEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.bytesFileEqualityChecked, BytesFileEvent)
        assert isinstance(self.bytesFileEqualityChecked, ClassEvent)
        assert isinstance(self.bytesFileEqualityChecked, Event)
        assert isinstance(self.bytesFileEqualityChecked, MainClass)
        assert isinstance(self.bytesFileEqualityChecked, Exception)

        assert self.bytesFileEqualityChecked.id == 1
        assert self.bytesFileEqualityChecked.isEqual == False
        assert self.bytesFileEqualityChecked.comparedId == 99
        assert self.bytesFileEqualityChecked.targetFilePath == "data/report.bin"
        assert self.bytesFileEqualityChecked.targetFileName == "report.bin"
        assert self.bytesFileEqualityChecked.targetFileSize == 100
        assert self.bytesFileEqualityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileEqualityChecked.targetId == 42
        assert self.bytesFileEqualityChecked.eventType == "bytesFileComparisonEvent"
        assert self.bytesFileEqualityChecked.classType == "BytesFileEqualityChecked"
        assert self.bytesFileEqualityChecked.className == "BytesFileEqualityChecked"
        assert self.bytesFileEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileComparisonEvent"
        assert defaultEvt.event == "bytes file equality checked"
        assert defaultEvt.classType == "BytesFileEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileEqualityChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            BytesFileEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            BytesFileEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileEqualityChecked.to_dict()
        createdEvent = BytesFileEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileEqualityChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileEqualityChecked.to_json()
        createdEvent = BytesFileEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileEqualityChecked)
        assert createdEvent.isEqual == self.bytesFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.bytesFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileEqualityChecked.to_bytes()
        createdEvent = BytesFileEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileEqualityChecked)
        assert createdEvent.isEqual == self.bytesFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.bytesFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.bytesFileEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.bytesFileEqualityChecked.isEqual = True
        assert self.bytesFileEqualityChecked.isEqual == True

        self.bytesFileEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileEqualityChecked.isEqual = False
        self.bytesFileEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.bytesFileEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.bytesFileEqualityChecked, "_isEqual", new="bad"):
            assert self.bytesFileEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileEqualityChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.bytesFileEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.bytesFileEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = BytesFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = BytesFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.bytesFileEqualityChecked.check_equality(inst1, inst2) == True
        assert self.bytesFileEqualityChecked.targetId == 10
        assert self.bytesFileEqualityChecked.comparedId == 20
        assert self.bytesFileEqualityChecked.isEqual == False

        assert self.bytesFileEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.bytesFileEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.bytesFileEqualityChecked._readOnly = True
        assert self.bytesFileEqualityChecked.check_equality(inst1, inst2) == False
        self.bytesFileEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileEqualityChecked.update(updateData) == True
        assert self.bytesFileEqualityChecked.id == 99
        assert self.bytesFileEqualityChecked.isEqual == True
        assert self.bytesFileEqualityChecked.comparedId == 88

        assert self.bytesFileEqualityChecked.update(False) == False
        assert self.bytesFileEqualityChecked.update({"unknownOnly": 123}) == False

        self.bytesFileEqualityChecked._readOnly = True
        assert self.bytesFileEqualityChecked.update(updateData) == False
        self.bytesFileEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.bytesFileEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileEqualityChecked, 'check_conformity', return_value=False):
            assert self.bytesFileEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.bytesFileEqualityChecked.from_dict(data) == True
        assert self.bytesFileEqualityChecked.isEqual == True

        assert self.bytesFileEqualityChecked.from_dict(False) == False
        assert self.bytesFileEqualityChecked.from_dict({"bad": "dict"}) == False

        self.bytesFileEqualityChecked._readOnly = True
        assert self.bytesFileEqualityChecked.from_dict(data) == False
        self.bytesFileEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.bytesFileEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.bytesFileEqualityChecked) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileEqualityChecked.set_target_from_file, self.bytesFileEqualityChecked.set_target_from_instance):
            self.bytesFileEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileEqualityChecked.targetId == 55
            assert self.bytesFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesFileEqualityChecked.targetClassName == "CustomFile"
            assert self.bytesFileEqualityChecked.targetClassId == 12
            assert self.bytesFileEqualityChecked.targetClassCode == 0x120
            assert self.bytesFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesFileEqualityChecked.targetFileName == sourceFile.fileName
            assert self.bytesFileEqualityChecked.targetFileSize == sourceFile.fileSize
            assert self.bytesFileEqualityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileEqualityChecked.targetId == 55
            assert self.bytesFileEqualityChecked.targetFileSize == sourceFile.fileSize

        self.bytesFileEqualityChecked.lock()
        assert self.bytesFileEqualityChecked.set_target_from_file(sourceFile) == False
        assert self.bytesFileEqualityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileEqualityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileEqualityChecked.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileEqualityChecked.targetFilePath == "data/updated.bin"
        assert self.bytesFileEqualityChecked.targetFileName == "updated.bin"
        assert self.bytesFileEqualityChecked.targetFileSize == 88
        assert self.bytesFileEqualityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileEqualityChecked.targetId == 43
        assert self.bytesFileEqualityChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesFileEqualityChecked.checksum

        assert self.bytesFileEqualityChecked.check_equality(BytesFile(id=9), MainClass(id=9)) == False
        assert self.bytesFileEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of bytes file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file equality checked event_identity",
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
                BytesFileEqualityChecked.__init_from_dict__(instance.to_dict()),
                BytesFileEqualityChecked.__init_from_json__(instance.to_json()),
                BytesFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileEqualityChecked, FileEvent)
        assert isinstance(self.bytesFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.bytesFileEqualityChecked, FileEqualityChecked)
        assert isinstance(self.bytesFileEqualityChecked, BytesFileEvent)
        assert isinstance(self.bytesFileEqualityChecked, BytesFileComparisonEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileEqualityChecked.set_target_from_file, self.bytesFileEqualityChecked.set_target_from_instance):
            self.bytesFileEqualityChecked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesFileEqualityChecked.targetBytesIsAnalyzed == True
            assert self.bytesFileEqualityChecked.targetBytesFormat == "png"
            assert self.bytesFileEqualityChecked.targetBytesIsBinary == True

            checksum = self.bytesFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileEqualityChecked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileEqualityChecked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileEqualityChecked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileEqualityChecked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileEqualityChecked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileEqualityChecked, attrName, newValue)
            assert getattr(self.bytesFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileEqualityChecked, attrName, badValue)

            assert getattr(self.bytesFileEqualityChecked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileEqualityChecked, attrName)
            assert getattr(self.bytesFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesFileEqualityChecked.check_attributes_conformity() == False
            assert self.bytesFileEqualityChecked.to_dict() == {}
            assert str(self.bytesFileEqualityChecked) == "class not conform"

            setattr(self.bytesFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.bytesFileEqualityChecked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileEqualityChecked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileEqualityChecked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileEqualityChecked
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileEqualityChecked.to_dict()
        checksum = self.bytesFileEqualityChecked.checksum

        assert self.bytesFileEqualityChecked.update("not_a_dict") == False
        assert self.bytesFileEqualityChecked.update({"unknownKey": 1}) == False
        assert self.bytesFileEqualityChecked.from_dict("not_a_dict") == False
        assert self.bytesFileEqualityChecked.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileEqualityChecked.checksum == checksum

        with mock.patch.object(FileEqualityChecked, "to_dict", return_value=False):
            assert self.bytesFileEqualityChecked.to_dict() == {}
        with mock.patch.object(FileEqualityChecked, "from_dict", return_value=False):
            assert self.bytesFileEqualityChecked.from_dict(data) == False
        with mock.patch.object(FileEqualityChecked, "check_attributes_conformity", return_value=False):
            assert self.bytesFileEqualityChecked.check_attributes_conformity() == False

        self.bytesFileEqualityChecked.lock()
        assert self.bytesFileEqualityChecked.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileEqualityChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.bytesFileEqualityChecked.checksum

        for primary, compared in [(File(id=1), BytesFile(id=2)), (BytesFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.bytesFileEqualityChecked.check_equality(primary, compared) == False

        assert self.bytesFileEqualityChecked.checksum == checksum
        assert self.bytesFileEqualityChecked.check_equality(BytesFile(id=1), BytesFile(id=2)) == True
        self.bytesFileEqualityChecked.lock()
        assert self.bytesFileEqualityChecked.check_equality(BytesFile(id=1), BytesFile(id=2)) == False
