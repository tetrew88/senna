"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolChecksumVerified import *

class Test_toolChecksumVerified_u(unittest.TestCase):
    """
        testing class of the ToolChecksumVerified

            attribute:
                toolChecksumVerified: class to test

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

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolChecksumVerified = ToolChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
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
            eventType="toolAccessEvent",
            event="tool checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolChecksumVerified, ToolChecksumVerified)
        assert isinstance(self.toolChecksumVerified, ToolAccessEvent)
        assert isinstance(self.toolChecksumVerified, ClassAccessEvent)
        assert isinstance(self.toolChecksumVerified, ToolEvent)
        assert isinstance(self.toolChecksumVerified, ClassEvent)
        assert isinstance(self.toolChecksumVerified, Event)
        assert isinstance(self.toolChecksumVerified, MainClass)
        assert isinstance(self.toolChecksumVerified, Exception)

        assert self.toolChecksumVerified.id == 1
        assert self.toolChecksumVerified.isValid == False
        assert self.toolChecksumVerified.accessorName == "integrity_checker"
        assert self.toolChecksumVerified.accessType == "verify"
        assert self.toolChecksumVerified.targetToolId == 100
        assert self.toolChecksumVerified.targetToolType == "systemTool"
        assert self.toolChecksumVerified.targetToolName == "system scanner"
        assert self.toolChecksumVerified.targetToolVersion == "2.0.1"
        assert self.toolChecksumVerified.targetId == 42
        assert self.toolChecksumVerified.eventType == "toolAccessEvent"
        assert self.toolChecksumVerified.classType == "ToolChecksumVerified"
        assert self.toolChecksumVerified.className == "ToolChecksumVerified"
        assert self.toolChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolAccessEvent"
        assert defaultEvt.event == "tool checksum verified"
        assert defaultEvt.classType == "ToolChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolChecksumVerified):
            raise defaultEvt
        with self.assertRaises(ToolAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            ToolChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            ToolChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolChecksumVerified.to_dict()
        createdEvent = ToolChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolChecksumVerified)
        assert isinstance(createdEvent, ToolAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolChecksumVerified.to_json()
        createdEvent = ToolChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolChecksumVerified)
        assert createdEvent.isValid == self.toolChecksumVerified.isValid
        assert createdEvent.accessorName == self.toolChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolChecksumVerified.to_bytes()
        createdEvent = ToolChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolChecksumVerified)
        assert createdEvent.isValid == self.toolChecksumVerified.isValid
        assert createdEvent.accessorName == self.toolChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.toolChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.toolChecksumVerified.isValid = True
        assert self.toolChecksumVerified.isValid == True

        self.toolChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolChecksumVerified.isValid = False
        self.toolChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.toolChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.toolChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.toolChecksumVerified, "_isValid", new="bad"):
            assert self.toolChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolChecksumVerified.check_attributes_conformity() == True

        with patch.object(ToolAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.toolChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.toolChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = Tool(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.toolChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.toolChecksumVerified.targetId == 202
        assert self.toolChecksumVerified.isValid == True

        assert self.toolChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.toolChecksumVerified.isValid == False

        assert self.toolChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.toolChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.toolChecksumVerified._readOnly = True
        assert self.toolChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.toolChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.toolChecksumVerified.update(updateData) == True
        assert self.toolChecksumVerified.id == 99
        assert self.toolChecksumVerified.isValid == True
        assert self.toolChecksumVerified.accessorName == "security_guard"

        assert self.toolChecksumVerified.update(False) == False
        assert self.toolChecksumVerified.update({"unknownOnly": 123}) == False

        self.toolChecksumVerified._readOnly = True
        assert self.toolChecksumVerified.update(updateData) == False
        self.toolChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.toolChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.toolChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolChecksumVerified, 'check_conformity', return_value=False):
            assert self.toolChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.toolChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.toolChecksumVerified.from_dict(data) == True
        assert self.toolChecksumVerified.isValid == True

        assert self.toolChecksumVerified.from_dict(False) == False
        assert self.toolChecksumVerified.from_dict({"bad": "dict"}) == False

        self.toolChecksumVerified._readOnly = True
        assert self.toolChecksumVerified.from_dict(data) == False
        self.toolChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.toolChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.toolChecksumVerified) == "class not conform"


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

        for setTarget in (self.toolChecksumVerified.set_target_from_tool, self.toolChecksumVerified.set_target_from_instance):
            self.toolChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolChecksumVerified.targetId == 55
            assert self.toolChecksumVerified.targetClassUuid == sourceTool.uuid
            assert self.toolChecksumVerified.targetClassName == "CustomTool"
            assert self.toolChecksumVerified.targetClassId == 12
            assert self.toolChecksumVerified.targetClassCode == 0x120
            assert self.toolChecksumVerified.targetToolId == 77
            assert self.toolChecksumVerified.targetToolType == "customTool"
            assert self.toolChecksumVerified.targetToolName == "custom scanner"
            assert self.toolChecksumVerified.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolChecksumVerified.targetId == 55
            assert self.toolChecksumVerified.targetToolId == 77

        self.toolChecksumVerified.lock()
        assert self.toolChecksumVerified.set_target_from_tool(sourceTool) == False
        assert self.toolChecksumVerified.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolChecksumVerified.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolChecksumVerified.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolChecksumVerified.targetToolId == 88
        assert self.toolChecksumVerified.targetToolType == "updatedTool"
        assert self.toolChecksumVerified.targetToolName == "updated name"
        assert self.toolChecksumVerified.targetToolVersion == "2.0.4"
        assert self.toolChecksumVerified.targetId == 43
        assert self.toolChecksumVerified.readOnly == True


    def test_not_tool_instance_is_refused(self):
        checksum = self.toolChecksumVerified.checksum

        assert self.toolChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.toolChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="toolAccessEvent_identity",
            event="tool checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolChecksumVerified_identity",
            description="instance of tool checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool checksum verified event_identity",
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
                ToolChecksumVerified.__init_from_dict__(instance.to_dict()),
                ToolChecksumVerified.__init_from_json__(instance.to_json()),
                ToolChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
