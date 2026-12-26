"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolCloned import *

class Test_toolCloned_u(unittest.TestCase):
    """
        testing class of the ToolCloned

            attribute:
                toolCloned: class to test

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

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolCloned = ToolCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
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
            eventType="toolLifeCycleEvent",
            event="tool cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolCloned, ToolCloned)
        assert isinstance(self.toolCloned, ToolLifeCycleEvent)
        assert isinstance(self.toolCloned, ClassLifeCycleEvent)
        assert isinstance(self.toolCloned, ToolEvent)
        assert isinstance(self.toolCloned, ClassEvent)
        assert isinstance(self.toolCloned, Event)
        assert isinstance(self.toolCloned, MainClass)
        assert isinstance(self.toolCloned, Exception)

        assert self.toolCloned.id == 1
        assert self.toolCloned.cloneId == 99
        assert self.toolCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.toolCloned.targetToolId == 100
        assert self.toolCloned.targetToolType == "systemTool"
        assert self.toolCloned.targetToolName == "system scanner"
        assert self.toolCloned.targetToolVersion == "2.0.1"
        assert self.toolCloned.targetId == 42
        assert self.toolCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.toolCloned.targetClassName == "TestTargetTool"
        assert self.toolCloned.targetClassId == 10
        assert self.toolCloned.targetClassCode == 0x100
        assert self.toolCloned.eventType == "toolLifeCycleEvent"
        assert self.toolCloned.event == "tool cloned"
        assert self.toolCloned.classType == "ToolCloned"
        assert self.toolCloned.className == "ToolCloned"
        assert self.toolCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolCloned = ToolCloned(readOnly=False)
        assert defaultToolCloned.id == 0
        assert defaultToolCloned.cloneId == 0
        assert defaultToolCloned.cloneUuid == ""
        assert defaultToolCloned.targetId == 0
        assert defaultToolCloned.targetClassUuid == ""
        assert defaultToolCloned.eventType == "toolLifeCycleEvent"
        assert defaultToolCloned.event == "tool cloned"
        assert defaultToolCloned.classType == "ToolCloned"
        assert defaultToolCloned.className == "ToolCloned"
        assert defaultToolCloned.isConform == True

        with self.assertRaises(ToolCloned):
            raise defaultToolCloned
        with self.assertRaises(ToolLifeCycleEvent):
            raise defaultToolCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultToolCloned
        with self.assertRaises(ToolEvent):
            raise defaultToolCloned
        with self.assertRaises(ClassEvent):
            raise defaultToolCloned
        with self.assertRaises(Event):
            raise defaultToolCloned

        with self.assertRaises(TypeError):
            ToolCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            ToolCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            ToolCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolCloned.to_dict()
        createdEvent = ToolCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolCloned)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "toolLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolCloned.to_json()
        createdEvent = ToolCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolCloned)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolCloned.id
        assert createdEvent.cloneId == self.toolCloned.cloneId
        assert createdEvent.cloneUuid == self.toolCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolCloned.to_bytes()
        createdEvent = ToolCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolCloned)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolCloned.id
        assert createdEvent.cloneId == self.toolCloned.cloneId
        assert createdEvent.cloneUuid == self.toolCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.toolCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.toolCloned.cloneId = 150
        assert self.toolCloned.cloneId == 150

        self.toolCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolCloned.cloneId = 200
        self.toolCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.toolCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.toolCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.toolCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.toolCloned.cloneUuid == "new-clone-uuid-9999"

        self.toolCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolCloned.cloneUuid = "blocked"
        self.toolCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.toolCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.toolCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.toolCloned, "_cloneId", new="bad"):
            assert self.toolCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.toolCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.toolCloned, "_cloneUuid", new=123):
            assert self.toolCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolCloned.check_attributes_conformity() == True

        with patch.object(ToolLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolCloned.check_attributes_conformity() == False

        with patch.object(self.toolCloned, 'check_cloneId_conformity', return_value=False):
            assert self.toolCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = Tool(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.toolCloned.set_clone_from_instance(clonedObj) == True
        assert self.toolCloned.cloneId == 202
        assert self.toolCloned.cloneUuid == clonedObj.uuid

        assert self.toolCloned.set_clone_from_instance("not_a_mainclass") == False

        self.toolCloned._readOnly = True
        assert self.toolCloned.set_clone_from_instance(clonedObj) == False
        self.toolCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolCloned.update(updateData) == True
        assert self.toolCloned.id == 99
        assert self.toolCloned.cloneId == 303
        assert self.toolCloned.cloneUuid == "updated-clone-uuid"
        assert self.toolCloned.targetId == 88

        assert self.toolCloned.update(False) == False
        assert self.toolCloned.update({"unknownOnly": 123}) == False

        self.toolCloned._readOnly = True
        assert self.toolCloned.update(updateData) == False
        self.toolCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.toolCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.toolCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolCloned, 'check_conformity', return_value=False):
            assert self.toolCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.toolCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.toolCloned.from_dict(data) == True
        assert self.toolCloned.cloneId == 404
        assert self.toolCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.toolCloned.from_dict(False) == False
        assert self.toolCloned.from_dict({"bad": "dict"}) == False

        self.toolCloned._readOnly = True
        assert self.toolCloned.from_dict(data) == False
        self.toolCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.toolCloned, 'check_conformity', return_value=False):
            assert str(self.toolCloned) == "class not conform"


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

        for setTarget in (self.toolCloned.set_target_from_tool, self.toolCloned.set_target_from_instance):
            self.toolCloned.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolCloned.targetId == 55
            assert self.toolCloned.targetClassUuid == sourceTool.uuid
            assert self.toolCloned.targetClassName == "CustomTool"
            assert self.toolCloned.targetClassId == 12
            assert self.toolCloned.targetClassCode == 0x120
            assert self.toolCloned.targetToolId == 77
            assert self.toolCloned.targetToolType == "customTool"
            assert self.toolCloned.targetToolName == "custom scanner"
            assert self.toolCloned.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolCloned.targetId == 55
            assert self.toolCloned.targetToolId == 77

        self.toolCloned.lock()
        assert self.toolCloned.set_target_from_tool(sourceTool) == False
        assert self.toolCloned.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolCloned.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolCloned.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolCloned.targetToolId == 88
        assert self.toolCloned.targetToolType == "updatedTool"
        assert self.toolCloned.targetToolName == "updated name"
        assert self.toolCloned.targetToolVersion == "2.0.4"
        assert self.toolCloned.targetId == 43
        assert self.toolCloned.readOnly == True


    def test_not_tool_instance_is_refused(self):
        checksum = self.toolCloned.checksum

        assert self.toolCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.toolCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            eventType="toolLifeCycleEvent_identity",
            event="tool cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolCloned_identity",
            description="instance of tool cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool cloned event_identity",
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
                ToolCloned.__init_from_dict__(instance.to_dict()),
                ToolCloned.__init_from_json__(instance.to_json()),
                ToolCloned.__init_from_bytes__(instance.to_bytes())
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
