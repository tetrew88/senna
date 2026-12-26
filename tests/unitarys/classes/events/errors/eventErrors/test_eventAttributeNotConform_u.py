"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventAttributeNotConform import *

class Test_eventAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the EventAttributeNotConform

            attribute:
                eventAttributeNotConform: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_attributeName_conformity
                        check_expectedType_conformity
                        check_attributes_conformity
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__

                target event:
                    set_target_from_event
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventAttributeNotConform = EventAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetEvent",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="eventError",
            event="event attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventAttributeNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventAttributeNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventAttributeNotConform, EventAttributeNotConform)
        assert isinstance(self.eventAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.eventAttributeNotConform, EventError)
        assert isinstance(self.eventAttributeNotConform, EventEvent)
        assert isinstance(self.eventAttributeNotConform, ClassError)
        assert isinstance(self.eventAttributeNotConform, ClassEvent)
        assert isinstance(self.eventAttributeNotConform, Error)
        assert isinstance(self.eventAttributeNotConform, Event)
        assert isinstance(self.eventAttributeNotConform, MainClass)
        assert isinstance(self.eventAttributeNotConform, Exception)

        assert self.eventAttributeNotConform.attributeName == "priority"
        assert self.eventAttributeNotConform.expectedType == "int"
        assert self.eventAttributeNotConform.eventType == "eventError"
        assert self.eventAttributeNotConform.eventCode == 422
        assert self.eventAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "eventError"
        assert defaultErr.event == "event attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(EventAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(EventError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            EventAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            EventAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.eventAttributeNotConform.attributeName = "timeToLive"
        assert self.eventAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.eventAttributeNotConform.attributeName = 123

        self.eventAttributeNotConform.expectedType = "str"
        assert self.eventAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.eventAttributeNotConform.expectedType = 123

        self.eventAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.eventAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.eventAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventAttributeNotConform.to_dict()
        createdError = EventAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, EventAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, EventError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = EventAttributeNotConform.__init_from_json__(self.eventAttributeNotConform.to_json())
        assert isinstance(createdError, EventAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            EventAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = EventAttributeNotConform.__init_from_bytes__(self.eventAttributeNotConform.to_bytes())
        assert isinstance(createdError, EventAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            EventAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.eventAttributeNotConform.check_attributeName_conformity() == True
        assert self.eventAttributeNotConform.check_expectedType_conformity() == True
        assert self.eventAttributeNotConform.check_attributes_conformity() == True

        assert self.eventAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.eventAttributeNotConform.attributeName == "tags"
        assert self.eventAttributeNotConform.expectedType == "list"

        assert self.eventAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.eventAttributeNotConform.subEvent == "parentUpdated"

        exported = self.eventAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = EventAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.eventAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.eventAttributeNotConform)
        self.eventAttributeNotConform._attributeName = 123
        assert self.eventAttributeNotConform.check_attributeName_conformity() == False
        assert self.eventAttributeNotConform.check_attributes_conformity() == False
        assert str(self.eventAttributeNotConform) == "class not conform"


    """target event tests"""
    def test_set_target_from_event(self):
        sourceEvent = Event(
            id=55,
            className="CustomEvent",
            classId=12,
            classCode=0x120,
            eventId=77,
            eventType="customEvent",
            event="custom triggered",
            eventCode=202
        )

        for setTarget in (self.eventAttributeNotConform.set_target_from_event, self.eventAttributeNotConform.set_target_from_instance):
            self.eventAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventAttributeNotConform.targetId == 55
            assert self.eventAttributeNotConform.targetClassUuid == sourceEvent.uuid
            assert self.eventAttributeNotConform.targetClassName == "CustomEvent"
            assert self.eventAttributeNotConform.targetClassId == 12
            assert self.eventAttributeNotConform.targetClassCode == 0x120
            assert self.eventAttributeNotConform.targetEventId == 77
            assert self.eventAttributeNotConform.targetEventType == "customEvent"
            assert self.eventAttributeNotConform.targetEventName == "custom triggered"
            assert self.eventAttributeNotConform.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventAttributeNotConform.targetId == 55
            assert self.eventAttributeNotConform.targetEventId == 77

        self.eventAttributeNotConform.lock()
        assert self.eventAttributeNotConform.set_target_from_event(sourceEvent) == False
        assert self.eventAttributeNotConform.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventAttributeNotConform.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventAttributeNotConform.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventAttributeNotConform.targetEventId == 88
        assert self.eventAttributeNotConform.targetEventType == "updatedEvent"
        assert self.eventAttributeNotConform.targetEventName == "updated name"
        assert self.eventAttributeNotConform.targetEventCode == 204
        assert self.eventAttributeNotConform.targetId == 43
        assert self.eventAttributeNotConform.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventAttributeNotConform(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventAttributeNotConform(targetEventType=123)
        with self.assertRaises(TypeError):
            EventAttributeNotConform(targetEventName=123)
        with self.assertRaises(TypeError):
            EventAttributeNotConform(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventAttributeNotConform, attrName, new=badValue):
                assert self.eventAttributeNotConform.check_attributes_conformity() == False
                assert self.eventAttributeNotConform.to_dict() == {}
                assert str(self.eventAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.eventAttributeNotConform.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventAttributeNotConform)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.eventAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.eventAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.eventAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.eventAttributeNotConform.check_attributes_conformity() == False
                assert self.eventAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.eventAttributeNotConform.to_dict()
        checksum = self.eventAttributeNotConform.checksum

        assert self.eventAttributeNotConform.update(False) == False
        assert self.eventAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.eventAttributeNotConform.from_dict(False) == False

        with patch.object(ClassAttributeNotConform, 'from_dict', return_value=False):
            assert self.eventAttributeNotConform.from_dict(data) == False

        with patch.object(ClassAttributeNotConform, 'to_dict', return_value=False):
            assert self.eventAttributeNotConform.to_dict() == {}

        assert self.eventAttributeNotConform.checksum == checksum

        self.eventAttributeNotConform.lock()
        checksum = self.eventAttributeNotConform.checksum
        assert self.eventAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.eventAttributeNotConform.from_dict(data) == False
        assert self.eventAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
            targetEventId=1,
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="eventError_identity",
            event="event attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventAttributeNotConform_identity",
            description="instance of event attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event attribute not conform error_identity",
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
                EventAttributeNotConform.__init_from_dict__(instance.to_dict()),
                EventAttributeNotConform.__init_from_json__(instance.to_json()),
                EventAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
