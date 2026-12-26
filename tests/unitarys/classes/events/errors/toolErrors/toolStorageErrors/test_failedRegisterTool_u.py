"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedRegisterTool import *

class Test_failedRegisterTool_u(unittest.TestCase):
    """
        testing class of the FailedRegisterTool

            attribute:
                failedRegisterTool: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedRegisterTool = FailedRegisterTool(
            id=1,
            storageName="core_registry",
            storageAction="register",
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system scanner",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="toolStorageError",
            event="failed register tool",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRegisterTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRegisterTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRegisterToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRegisterTool, FailedRegisterTool)
        assert isinstance(self.failedRegisterTool, ToolStorageError)
        assert isinstance(self.failedRegisterTool, ClassStorageError)
        assert isinstance(self.failedRegisterTool, ClassStorageEvent)
        assert isinstance(self.failedRegisterTool, ClassError)
        assert isinstance(self.failedRegisterTool, ToolError)
        assert isinstance(self.failedRegisterTool, ToolEvent)
        assert isinstance(self.failedRegisterTool, ClassEvent)
        assert isinstance(self.failedRegisterTool, Error)
        assert isinstance(self.failedRegisterTool, Event)
        assert isinstance(self.failedRegisterTool, MainClass)
        assert isinstance(self.failedRegisterTool, Exception)

        assert self.failedRegisterTool.id == 1
        assert self.failedRegisterTool.storageName == "core_registry"
        assert self.failedRegisterTool.storageAction == "register"
        assert self.failedRegisterTool.targetId == 42
        assert self.failedRegisterTool.eventType == "toolStorageError"
        assert self.failedRegisterTool.event == "failed register tool"
        assert self.failedRegisterTool.eventCode == 500
        assert self.failedRegisterTool.classType == "FailedRegisterTool"
        assert self.failedRegisterTool.className == "FailedRegisterTool"
        assert self.failedRegisterTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRegisterTool(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "register"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolStorageError"
        assert defaultErr.event == "failed register tool"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRegisterTool"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRegisterTool):
            raise defaultErr
        with self.assertRaises(ToolStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ToolError):
            raise defaultErr
        with self.assertRaises(ToolEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedRegisterTool(storageName=123)
        with self.assertRaises(TypeError):
            FailedRegisterTool(storageAction=123)
        with self.assertRaises(TypeError):
            FailedRegisterTool(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRegisterTool.to_dict()
        createdError = FailedRegisterTool.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRegisterTool)
        assert isinstance(createdError, ToolStorageError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "register"
        assert createdError.eventType == "toolStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterTool.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRegisterTool.to_json()
        createdError = FailedRegisterTool.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRegisterTool)
        assert isinstance(createdError, ToolStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "toolStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterTool.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterTool.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRegisterTool.to_bytes()
        createdError = FailedRegisterTool.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRegisterTool)
        assert isinstance(createdError, ToolStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "toolStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterTool.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterTool.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = Tool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.failedRegisterTool.set_target_from_tool, self.failedRegisterTool.set_target_from_instance):
            self.failedRegisterTool.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.failedRegisterTool.targetId == 55
            assert self.failedRegisterTool.targetClassUuid == sourceTool.uuid
            assert self.failedRegisterTool.targetClassName == "CustomTool"
            assert self.failedRegisterTool.targetClassId == 12
            assert self.failedRegisterTool.targetClassCode == 0x120
            assert self.failedRegisterTool.targetToolId == 77
            assert self.failedRegisterTool.targetToolType == "customTool"
            assert self.failedRegisterTool.targetToolName == "custom scanner"
            assert self.failedRegisterTool.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.failedRegisterTool.targetId == 55
            assert self.failedRegisterTool.targetToolId == 77

        self.failedRegisterTool.lock()
        assert self.failedRegisterTool.set_target_from_tool(sourceTool) == False
        assert self.failedRegisterTool.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.failedRegisterTool.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = FailedRegisterTool(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.failedRegisterTool.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedRegisterTool.targetToolId == 88
        assert self.failedRegisterTool.targetToolType == "updatedTool"
        assert self.failedRegisterTool.targetToolName == "updated name"
        assert self.failedRegisterTool.targetToolVersion == "2.0.4"
        assert self.failedRegisterTool.targetId == 43
        assert self.failedRegisterTool.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRegisterTool(
            storageName="_identity",
            storageAction="register_identity",
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="toolStorageError_identity",
            event="failed register tool_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRegisterTool_identity",
            description="instance of failed register tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRegisterTool_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed register tool error_identity",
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
                FailedRegisterTool.__init_from_dict__(instance.to_dict()),
                FailedRegisterTool.__init_from_json__(instance.to_json()),
                FailedRegisterTool.__init_from_bytes__(instance.to_bytes())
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
