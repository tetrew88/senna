"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileCloned import *

class Test_fileCloned_u(unittest.TestCase):
    """
        testing class of the FileCloned

            attribute:
                fileCloned: class to test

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
        self.fileCloned = FileCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileLifeCycleEvent",
            event="file cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileCloned",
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
        assert isinstance(self.fileCloned, FileCloned)
        assert isinstance(self.fileCloned, FileLifeCycleEvent)
        assert isinstance(self.fileCloned, ClassLifeCycleEvent)
        assert isinstance(self.fileCloned, FileEvent)
        assert isinstance(self.fileCloned, ClassEvent)
        assert isinstance(self.fileCloned, Event)
        assert isinstance(self.fileCloned, MainClass)
        assert isinstance(self.fileCloned, Exception)

        assert self.fileCloned.id == 1
        assert self.fileCloned.cloneId == 99
        assert self.fileCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.fileCloned.targetFilePath == "data/report.txt"
        assert self.fileCloned.targetFileName == "report.txt"
        assert self.fileCloned.targetFileSize == 100
        assert self.fileCloned.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileCloned.targetId == 42
        assert self.fileCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.fileCloned.targetClassName == "TestTargetFile"
        assert self.fileCloned.targetClassId == 10
        assert self.fileCloned.targetClassCode == 0x100
        assert self.fileCloned.eventType == "fileLifeCycleEvent"
        assert self.fileCloned.event == "file cloned"
        assert self.fileCloned.classType == "FileCloned"
        assert self.fileCloned.className == "FileCloned"
        assert self.fileCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCloned = FileCloned(readOnly=False)
        assert defaultFileCloned.id == 0
        assert defaultFileCloned.cloneId == 0
        assert defaultFileCloned.cloneUuid == ""
        assert defaultFileCloned.targetId == 0
        assert defaultFileCloned.targetClassUuid == ""
        assert defaultFileCloned.eventType == "fileLifeCycleEvent"
        assert defaultFileCloned.event == "file cloned"
        assert defaultFileCloned.classType == "FileCloned"
        assert defaultFileCloned.className == "FileCloned"
        assert defaultFileCloned.isConform == True

        with self.assertRaises(FileCloned):
            raise defaultFileCloned
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(FileEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassEvent):
            raise defaultFileCloned
        with self.assertRaises(Event):
            raise defaultFileCloned

        with self.assertRaises(TypeError):
            FileCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            FileCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            FileCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileCloned.to_dict()
        createdEvent = FileCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "fileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileCloned.to_json()
        createdEvent = FileCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.fileCloned.id
        assert createdEvent.cloneId == self.fileCloned.cloneId
        assert createdEvent.cloneUuid == self.fileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileCloned.to_bytes()
        createdEvent = FileCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.fileCloned.id
        assert createdEvent.cloneId == self.fileCloned.cloneId
        assert createdEvent.cloneUuid == self.fileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.fileCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.fileCloned.cloneId = 150
        assert self.fileCloned.cloneId == 150

        self.fileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileCloned.cloneId = 200
        self.fileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.fileCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.fileCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.fileCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.fileCloned.cloneUuid == "new-clone-uuid-9999"

        self.fileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileCloned.cloneUuid = "blocked"
        self.fileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.fileCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.fileCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.fileCloned, "_cloneId", new="bad"):
            assert self.fileCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.fileCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.fileCloned, "_cloneUuid", new=123):
            assert self.fileCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileCloned.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileCloned.check_attributes_conformity() == False

        with patch.object(self.fileCloned, 'check_cloneId_conformity', return_value=False):
            assert self.fileCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = File(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.fileCloned.set_clone_from_instance(clonedObj) == True
        assert self.fileCloned.cloneId == 202
        assert self.fileCloned.cloneUuid == clonedObj.uuid

        assert self.fileCloned.set_clone_from_instance("not_a_mainclass") == False

        self.fileCloned._readOnly = True
        assert self.fileCloned.set_clone_from_instance(clonedObj) == False
        self.fileCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileCloned.update(updateData) == True
        assert self.fileCloned.id == 99
        assert self.fileCloned.cloneId == 303
        assert self.fileCloned.cloneUuid == "updated-clone-uuid"
        assert self.fileCloned.targetId == 88

        assert self.fileCloned.update(False) == False
        assert self.fileCloned.update({"unknownOnly": 123}) == False

        self.fileCloned._readOnly = True
        assert self.fileCloned.update(updateData) == False
        self.fileCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.fileCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileCloned, 'check_conformity', return_value=False):
            assert self.fileCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.fileCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.fileCloned.from_dict(data) == True
        assert self.fileCloned.cloneId == 404
        assert self.fileCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.fileCloned.from_dict(False) == False
        assert self.fileCloned.from_dict({"bad": "dict"}) == False

        self.fileCloned._readOnly = True
        assert self.fileCloned.from_dict(data) == False
        self.fileCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.fileCloned, 'check_conformity', return_value=False):
            assert str(self.fileCloned) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileCloned.set_target_from_file, self.fileCloned.set_target_from_instance):
            self.fileCloned.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileCloned.targetId == 55
            assert self.fileCloned.targetClassUuid == sourceFile.uuid
            assert self.fileCloned.targetClassName == "CustomFile"
            assert self.fileCloned.targetClassId == 12
            assert self.fileCloned.targetClassCode == 0x120
            assert self.fileCloned.targetFilePath == sourceFile.filePath
            assert self.fileCloned.targetFileName == sourceFile.fileName
            assert self.fileCloned.targetFileSize == sourceFile.fileSize
            assert self.fileCloned.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileCloned.targetId == 55
            assert self.fileCloned.targetFileSize == sourceFile.fileSize

        self.fileCloned.lock()
        assert self.fileCloned.set_target_from_file(sourceFile) == False
        assert self.fileCloned.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileCloned.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileCloned.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileCloned.targetFilePath == "data/updated.txt"
        assert self.fileCloned.targetFileName == "updated.txt"
        assert self.fileCloned.targetFileSize == 88
        assert self.fileCloned.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileCloned.targetId == 43
        assert self.fileCloned.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.fileCloned.checksum

        assert self.fileCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.fileCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            event="file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file cloned event_identity",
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
                FileCloned.__init_from_dict__(instance.to_dict()),
                FileCloned.__init_from_json__(instance.to_json()),
                FileCloned.__init_from_bytes__(instance.to_bytes())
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
