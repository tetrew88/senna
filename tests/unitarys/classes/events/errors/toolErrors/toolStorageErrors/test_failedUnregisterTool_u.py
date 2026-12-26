"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedUnregisterTool import *

class Test_failedUnregisterTool_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterTool

            attribute:
                failedUnregisterTool: class to test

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
        self.failedUnregisterTool = FailedUnregisterTool(
            id=1,
            storageName="core_registry",
            storageAction="unregister",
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
            event="failed unregister tool",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUnregisterTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUnregisterTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUnregisterToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterTool, FailedUnregisterTool)
        assert isinstance(self.failedUnregisterTool, ToolStorageError)
        assert isinstance(self.failedUnregisterTool, ClassStorageError)
        assert isinstance(self.failedUnregisterTool, ClassStorageEvent)
        assert isinstance(self.failedUnregisterTool, ClassError)
        assert isinstance(self.failedUnregisterTool, ToolError)
        assert isinstance(self.failedUnregisterTool, ToolEvent)
        assert isinstance(self.failedUnregisterTool, ClassEvent)
        assert isinstance(self.failedUnregisterTool, Error)
        assert isinstance(self.failedUnregisterTool, Event)
        assert isinstance(self.failedUnregisterTool, MainClass)
        assert isinstance(self.failedUnregisterTool, Exception)

        assert self.failedUnregisterTool.id == 1
        assert self.failedUnregisterTool.storageName == "core_registry"
        assert self.failedUnregisterTool.storageAction == "unregister"
        assert self.failedUnregisterTool.targetId == 42
        assert self.failedUnregisterTool.eventType == "toolStorageError"
        assert self.failedUnregisterTool.event == "failed unregister tool"
        assert self.failedUnregisterTool.eventCode == 500
        assert self.failedUnregisterTool.classType == "FailedUnregisterTool"
        assert self.failedUnregisterTool.className == "FailedUnregisterTool"
        assert self.failedUnregisterTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUnregisterTool(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "unregister"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolStorageError"
        assert defaultErr.event == "failed unregister tool"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUnregisterTool"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUnregisterTool):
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
            FailedUnregisterTool(storageName=123)
        with self.assertRaises(TypeError):
            FailedUnregisterTool(storageAction=123)
        with self.assertRaises(TypeError):
            FailedUnregisterTool(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterTool.to_dict()
        createdError = FailedUnregisterTool.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUnregisterTool)
        assert isinstance(createdError, ToolStorageError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "unregister"
        assert createdError.eventType == "toolStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterTool.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUnregisterTool.to_json()
        createdError = FailedUnregisterTool.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUnregisterTool)
        assert isinstance(createdError, ToolStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "toolStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterTool.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterTool.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUnregisterTool.to_bytes()
        createdError = FailedUnregisterTool.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUnregisterTool)
        assert isinstance(createdError, ToolStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "toolStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterTool.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterTool.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUnregisterTool.set_target_from_tool, self.failedUnregisterTool.set_target_from_instance):
            self.failedUnregisterTool.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.failedUnregisterTool.targetId == 55
            assert self.failedUnregisterTool.targetClassUuid == sourceTool.uuid
            assert self.failedUnregisterTool.targetClassName == "CustomTool"
            assert self.failedUnregisterTool.targetClassId == 12
            assert self.failedUnregisterTool.targetClassCode == 0x120
            assert self.failedUnregisterTool.targetToolId == 77
            assert self.failedUnregisterTool.targetToolType == "customTool"
            assert self.failedUnregisterTool.targetToolName == "custom scanner"
            assert self.failedUnregisterTool.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.failedUnregisterTool.targetId == 55
            assert self.failedUnregisterTool.targetToolId == 77

        self.failedUnregisterTool.lock()
        assert self.failedUnregisterTool.set_target_from_tool(sourceTool) == False
        assert self.failedUnregisterTool.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.failedUnregisterTool.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = FailedUnregisterTool(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.failedUnregisterTool.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUnregisterTool.targetToolId == 88
        assert self.failedUnregisterTool.targetToolType == "updatedTool"
        assert self.failedUnregisterTool.targetToolName == "updated name"
        assert self.failedUnregisterTool.targetToolVersion == "2.0.4"
        assert self.failedUnregisterTool.targetId == 43
        assert self.failedUnregisterTool.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUnregisterTool(
            storageName="_identity",
            storageAction="unregister_identity",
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
            event="failed unregister tool_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUnregisterTool_identity",
            description="instance of failed unregister tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUnregisterTool_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed unregister tool error_identity",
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
                FailedUnregisterTool.__init_from_dict__(instance.to_dict()),
                FailedUnregisterTool.__init_from_json__(instance.to_json()),
                FailedUnregisterTool.__init_from_bytes__(instance.to_bytes())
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
