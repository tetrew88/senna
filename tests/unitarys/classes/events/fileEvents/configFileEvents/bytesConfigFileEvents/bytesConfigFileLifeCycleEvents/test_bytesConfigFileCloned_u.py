"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileCloned import *

class Test_bytesConfigFileCloned_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileCloned

            attribute:
                bytesConfigFileCloned: class to test

            test list:
                class conformity
                creation

                properties:
                    cloneId
                    cloneUuid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_cloneId_conformity
                        check_cloneUuid_conformity
                        check_attributes_conformity

                    set methods:
                        set_clone_from_instance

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
        self.bytesConfigFileCloned = BytesConfigFileCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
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
            eventType="bytesConfigFileLifeCycleEvent",
            event="bytes config file cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileCloned, BytesConfigFileCloned)
        assert isinstance(self.bytesConfigFileCloned, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileCloned, ClassLifeCycleEvent)
        assert isinstance(self.bytesConfigFileCloned, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileCloned, ClassEvent)
        assert isinstance(self.bytesConfigFileCloned, Event)
        assert isinstance(self.bytesConfigFileCloned, MainClass)
        assert isinstance(self.bytesConfigFileCloned, Exception)

        assert self.bytesConfigFileCloned.id == 1
        assert self.bytesConfigFileCloned.cloneId == 99
        assert self.bytesConfigFileCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.bytesConfigFileCloned.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileCloned.targetFileName == "report.bin"
        assert self.bytesConfigFileCloned.targetFileSize == 100
        assert self.bytesConfigFileCloned.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileCloned.targetId == 42
        assert self.bytesConfigFileCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileCloned.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileCloned.targetClassId == 10
        assert self.bytesConfigFileCloned.targetClassCode == 0x100
        assert self.bytesConfigFileCloned.eventType == "bytesConfigFileLifeCycleEvent"
        assert self.bytesConfigFileCloned.event == "bytes config file cloned"
        assert self.bytesConfigFileCloned.classType == "BytesConfigFileCloned"
        assert self.bytesConfigFileCloned.className == "BytesConfigFileCloned"
        assert self.bytesConfigFileCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCloned = BytesConfigFileCloned(readOnly=False)
        assert defaultFileCloned.id == 0
        assert defaultFileCloned.cloneId == 0
        assert defaultFileCloned.cloneUuid == ""
        assert defaultFileCloned.targetId == 0
        assert defaultFileCloned.targetClassUuid == ""
        assert defaultFileCloned.eventType == "bytesConfigFileLifeCycleEvent"
        assert defaultFileCloned.event == "bytes config file cloned"
        assert defaultFileCloned.classType == "BytesConfigFileCloned"
        assert defaultFileCloned.className == "BytesConfigFileCloned"
        assert defaultFileCloned.isConform == True

        with self.assertRaises(BytesConfigFileCloned):
            raise defaultFileCloned
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassEvent):
            raise defaultFileCloned
        with self.assertRaises(Event):
            raise defaultFileCloned

        with self.assertRaises(TypeError):
            BytesConfigFileCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileCloned.to_dict()
        createdEvent = BytesConfigFileCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesConfigFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileCloned.to_json()
        createdEvent = BytesConfigFileCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesConfigFileCloned.id
        assert createdEvent.cloneId == self.bytesConfigFileCloned.cloneId
        assert createdEvent.cloneUuid == self.bytesConfigFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileCloned.to_bytes()
        createdEvent = BytesConfigFileCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesConfigFileCloned.id
        assert createdEvent.cloneId == self.bytesConfigFileCloned.cloneId
        assert createdEvent.cloneUuid == self.bytesConfigFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.bytesConfigFileCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.bytesConfigFileCloned.cloneId = 150
        assert self.bytesConfigFileCloned.cloneId == 150

        self.bytesConfigFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileCloned.cloneId = 200
        self.bytesConfigFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.bytesConfigFileCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.bytesConfigFileCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.bytesConfigFileCloned.cloneUuid == "new-clone-uuid-9999"

        self.bytesConfigFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileCloned.cloneUuid = "blocked"
        self.bytesConfigFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.bytesConfigFileCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.bytesConfigFileCloned, "_cloneId", new="bad"):
            assert self.bytesConfigFileCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.bytesConfigFileCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.bytesConfigFileCloned, "_cloneUuid", new=123):
            assert self.bytesConfigFileCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileCloned.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileCloned.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileCloned, 'check_cloneId_conformity', return_value=False):
            assert self.bytesConfigFileCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = BytesConfigFile(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.bytesConfigFileCloned.set_clone_from_instance(clonedObj) == True
        assert self.bytesConfigFileCloned.cloneId == 202
        assert self.bytesConfigFileCloned.cloneUuid == clonedObj.uuid

        assert self.bytesConfigFileCloned.set_clone_from_instance("not_a_mainclass") == False

        self.bytesConfigFileCloned._readOnly = True
        assert self.bytesConfigFileCloned.set_clone_from_instance(clonedObj) == False
        self.bytesConfigFileCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileCloned.update(updateData) == True
        assert self.bytesConfigFileCloned.id == 99
        assert self.bytesConfigFileCloned.cloneId == 303
        assert self.bytesConfigFileCloned.cloneUuid == "updated-clone-uuid"
        assert self.bytesConfigFileCloned.targetId == 88

        assert self.bytesConfigFileCloned.update(False) == False
        assert self.bytesConfigFileCloned.update({"unknownOnly": 123}) == False

        self.bytesConfigFileCloned._readOnly = True
        assert self.bytesConfigFileCloned.update(updateData) == False
        self.bytesConfigFileCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileCloned, 'check_conformity', return_value=False):
            assert self.bytesConfigFileCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.bytesConfigFileCloned.from_dict(data) == True
        assert self.bytesConfigFileCloned.cloneId == 404
        assert self.bytesConfigFileCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.bytesConfigFileCloned.from_dict(False) == False
        assert self.bytesConfigFileCloned.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileCloned._readOnly = True
        assert self.bytesConfigFileCloned.from_dict(data) == False
        self.bytesConfigFileCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesConfigFileCloned, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileCloned) == "class not conform"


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

        for setTarget in (self.bytesConfigFileCloned.set_target_from_file, self.bytesConfigFileCloned.set_target_from_instance):
            self.bytesConfigFileCloned.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCloned.targetId == 55
            assert self.bytesConfigFileCloned.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCloned.targetClassName == "CustomFile"
            assert self.bytesConfigFileCloned.targetClassId == 12
            assert self.bytesConfigFileCloned.targetClassCode == 0x120
            assert self.bytesConfigFileCloned.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCloned.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileCloned.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileCloned.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileCloned.targetId == 55
            assert self.bytesConfigFileCloned.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileCloned.lock()
        assert self.bytesConfigFileCloned.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileCloned.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileCloned.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileCloned.update({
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
        assert self.bytesConfigFileCloned.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileCloned.targetFileName == "updated.bin"
        assert self.bytesConfigFileCloned.targetFileSize == 88
        assert self.bytesConfigFileCloned.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileCloned.targetId == 43
        assert self.bytesConfigFileCloned.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesConfigFileCloned.checksum

        assert self.bytesConfigFileCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.bytesConfigFileCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            eventType="fileLifeCycleEvent_identity",
            event="bytes config file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of bytes config file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file cloned event_identity",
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
                BytesConfigFileCloned.__init_from_dict__(instance.to_dict()),
                BytesConfigFileCloned.__init_from_json__(instance.to_json()),
                BytesConfigFileCloned.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileCloned, FileEvent)
        assert isinstance(self.bytesConfigFileCloned, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileCloned, FileCloned)
        assert isinstance(self.bytesConfigFileCloned, BytesFileEvent)
        assert isinstance(self.bytesConfigFileCloned, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileCloned, BytesFileCloned)
        assert isinstance(self.bytesConfigFileCloned, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileCloned, ConfigFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileCloned, ConfigFileCloned)
        assert isinstance(self.bytesConfigFileCloned, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileCloned, BytesConfigFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileCloned.set_target_from_file, self.bytesConfigFileCloned.set_target_from_instance):
            self.bytesConfigFileCloned.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCloned.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCloned.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCloned.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileCloned.targetBytesFormat == "png"
            assert self.bytesConfigFileCloned.targetBytesIsBinary == True

            checksum = self.bytesConfigFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileCloned.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileCloned()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileCloned(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileCloned(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCloned(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileCloned, attrName, newValue)
            assert getattr(self.bytesConfigFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileCloned, attrName, badValue)

            assert getattr(self.bytesConfigFileCloned, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileCloned, attrName)
            assert getattr(self.bytesConfigFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileCloned, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileCloned, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileCloned.check_attributes_conformity() == False
            assert self.bytesConfigFileCloned.to_dict() == {}
            assert str(self.bytesConfigFileCloned) == "class not conform"

            setattr(self.bytesConfigFileCloned, f"_{attrName}", goodValue)
            assert self.bytesConfigFileCloned.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileCloned.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileCloned.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileCloned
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

        for setTarget in (self.bytesConfigFileCloned.set_target_from_file, self.bytesConfigFileCloned.set_target_from_instance):
            self.bytesConfigFileCloned.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCloned.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCloned.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCloned.targetConfigIsValid == True
            assert self.bytesConfigFileCloned.targetConfigFormat == "bytes"
            assert self.bytesConfigFileCloned.targetConfigIsComplete == True

            checksum = self.bytesConfigFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileCloned.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileCloned()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileCloned(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileCloned(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCloned(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileCloned, attrName, newValue)
            assert getattr(self.bytesConfigFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileCloned, attrName, badValue)

            assert getattr(self.bytesConfigFileCloned, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileCloned, attrName)
            assert getattr(self.bytesConfigFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileCloned, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileCloned, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileCloned.check_attributes_conformity() == False
            assert self.bytesConfigFileCloned.to_dict() == {}
            assert str(self.bytesConfigFileCloned) == "class not conform"

            setattr(self.bytesConfigFileCloned, f"_{attrName}", goodValue)
            assert self.bytesConfigFileCloned.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileCloned.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileCloned.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileCloned
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileCloned.to_dict()
        checksum = self.bytesConfigFileCloned.checksum

        assert self.bytesConfigFileCloned.update("not_a_dict") == False
        assert self.bytesConfigFileCloned.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileCloned.from_dict("not_a_dict") == False
        assert self.bytesConfigFileCloned.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileCloned.checksum == checksum

        with mock.patch.object(BytesFileCloned, "to_dict", return_value=False):
            assert self.bytesConfigFileCloned.to_dict() == {}
        with mock.patch.object(BytesFileCloned, "from_dict", return_value=False):
            assert self.bytesConfigFileCloned.from_dict(data) == False
        with mock.patch.object(BytesFileCloned, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileCloned.check_attributes_conformity() == False

        self.bytesConfigFileCloned.lock()
        assert self.bytesConfigFileCloned.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileCloned.from_dict(data) == False


    def test_basic_file_clone_is_refused(self):
        checksum = self.bytesConfigFileCloned.checksum
        assert self.bytesConfigFileCloned.set_clone_from_instance(File(id=2)) == False
        assert self.bytesConfigFileCloned.checksum == checksum

        assert self.bytesConfigFileCloned.set_clone_from_instance(BytesConfigFile(id=2)) == True
        assert self.bytesConfigFileCloned.cloneId == 2
        self.bytesConfigFileCloned.lock()
        assert self.bytesConfigFileCloned.set_clone_from_instance(BytesConfigFile(id=3)) == False