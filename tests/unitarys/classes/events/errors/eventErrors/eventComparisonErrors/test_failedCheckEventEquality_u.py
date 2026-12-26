"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.failedCheckEventEquality import *

class Test_failedCheckEventEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckEventEquality

            attribute:
                failedCheckEventEquality: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target event:
                    set_target_from_event
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedCheckEventEquality = FailedCheckEventEquality(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetEvent",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="eventComparisonError",
            event="failed check event equality",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckEventEquality",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckEventEquality",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckEventEqualityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckEventEquality, FailedCheckEventEquality)
        assert isinstance(self.failedCheckEventEquality, EventComparisonError)
        assert isinstance(self.failedCheckEventEquality, ClassComparisonError)
        assert isinstance(self.failedCheckEventEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckEventEquality, ClassError)
        assert isinstance(self.failedCheckEventEquality, EventError)
        assert isinstance(self.failedCheckEventEquality, EventEvent)
        assert isinstance(self.failedCheckEventEquality, ClassEvent)
        assert isinstance(self.failedCheckEventEquality, Error)
        assert isinstance(self.failedCheckEventEquality, Event)
        assert isinstance(self.failedCheckEventEquality, MainClass)
        assert isinstance(self.failedCheckEventEquality, Exception)

        assert self.failedCheckEventEquality.id == 1
        assert self.failedCheckEventEquality.comparedId == 99
        assert self.failedCheckEventEquality.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckEventEquality.targetId == 42
        assert self.failedCheckEventEquality.eventType == "eventComparisonError"
        assert self.failedCheckEventEquality.event == "failed check event equality"
        assert self.failedCheckEventEquality.eventCode == 500
        assert self.failedCheckEventEquality.classType == "FailedCheckEventEquality"
        assert self.failedCheckEventEquality.className == "FailedCheckEventEquality"
        assert self.failedCheckEventEquality.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckEventEquality(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventComparisonError"
        assert defaultErr.event == "failed check event equality"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckEventEquality"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckEventEquality):
            raise defaultErr
        with self.assertRaises(EventComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(EventError):
            raise defaultErr
        with self.assertRaises(EventEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedCheckEventEquality(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckEventEquality(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckEventEquality(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckEventEquality.to_dict()
        createdError = FailedCheckEventEquality.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckEventEquality)
        assert isinstance(createdError, EventComparisonError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "eventComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckEventEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckEventEquality.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckEventEquality.to_json()
        createdError = FailedCheckEventEquality.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckEventEquality)
        assert isinstance(createdError, EventComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "eventComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckEventEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckEventEquality.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckEventEquality.to_bytes()
        createdError = FailedCheckEventEquality.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckEventEquality)
        assert isinstance(createdError, EventComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "eventComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckEventEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckEventEquality.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckEventEquality.set_target_from_event, self.failedCheckEventEquality.set_target_from_instance):
            self.failedCheckEventEquality.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedCheckEventEquality.targetId == 55
            assert self.failedCheckEventEquality.targetClassUuid == sourceEvent.uuid
            assert self.failedCheckEventEquality.targetClassName == "CustomEvent"
            assert self.failedCheckEventEquality.targetClassId == 12
            assert self.failedCheckEventEquality.targetClassCode == 0x120
            assert self.failedCheckEventEquality.targetEventId == 77
            assert self.failedCheckEventEquality.targetEventType == "customEvent"
            assert self.failedCheckEventEquality.targetEventName == "custom triggered"
            assert self.failedCheckEventEquality.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedCheckEventEquality.targetId == 55
            assert self.failedCheckEventEquality.targetEventId == 77

        self.failedCheckEventEquality.lock()
        assert self.failedCheckEventEquality.set_target_from_event(sourceEvent) == False
        assert self.failedCheckEventEquality.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedCheckEventEquality.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedCheckEventEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedCheckEventEquality.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCheckEventEquality.targetEventId == 88
        assert self.failedCheckEventEquality.targetEventType == "updatedEvent"
        assert self.failedCheckEventEquality.targetEventName == "updated name"
        assert self.failedCheckEventEquality.targetEventCode == 204
        assert self.failedCheckEventEquality.targetId == 43
        assert self.failedCheckEventEquality.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckEventEquality(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="eventComparisonError_identity",
            event="failed check event equality_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckEventEquality_identity",
            description="instance of failed check event equality error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckEventEquality_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check event equality error_identity",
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
                FailedCheckEventEquality.__init_from_dict__(instance.to_dict()),
                FailedCheckEventEquality.__init_from_json__(instance.to_json()),
                FailedCheckEventEquality.__init_from_bytes__(instance.to_bytes())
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
