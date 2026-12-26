"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassPriority import *

class Test_failedChangeClassPriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeClassPriority

            attribute:
                failedChangeClassPriority: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.failedChangeClassPriority = FailedChangeClassPriority(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateError",
            event="failed change class priority",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeClassPriority",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeClassPriority",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeClassPriorityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeClassPriority, FailedChangeClassPriority)
        assert isinstance(self.failedChangeClassPriority, ClassStateError)
        assert isinstance(self.failedChangeClassPriority, ClassStateEvent)
        assert isinstance(self.failedChangeClassPriority, ClassError)
        assert isinstance(self.failedChangeClassPriority, ClassEvent)
        assert isinstance(self.failedChangeClassPriority, Error)
        assert isinstance(self.failedChangeClassPriority, Event)
        assert isinstance(self.failedChangeClassPriority, MainClass)
        assert isinstance(self.failedChangeClassPriority, Exception)

        assert self.failedChangeClassPriority.id == 1
        assert self.failedChangeClassPriority.stateName == "priority"
        assert self.failedChangeClassPriority.oldState == "1"
        assert self.failedChangeClassPriority.newState == "3"
        assert self.failedChangeClassPriority.targetId == 42
        assert self.failedChangeClassPriority.eventType == "classStateError"
        assert self.failedChangeClassPriority.event == "failed change class priority"
        assert self.failedChangeClassPriority.eventCode == 500
        assert self.failedChangeClassPriority.classType == "FailedChangeClassPriority"
        assert self.failedChangeClassPriority.className == "FailedChangeClassPriority"
        assert self.failedChangeClassPriority.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeClassPriority(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "1"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "failed change class priority"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeClassPriority"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeClassPriority):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedChangeClassPriority(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeClassPriority(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeClassPriority(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeClassPriority(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeClassPriority.to_dict()
        createdError = FailedChangeClassPriority.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeClassPriority)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeClassPriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassPriority.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeClassPriority.to_json()
        createdError = FailedChangeClassPriority.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeClassPriority)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeClassPriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassPriority.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeClassPriority.to_bytes()
        createdError = FailedChangeClassPriority.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeClassPriority)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeClassPriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassPriority.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeClassPriority(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStateError_identity",
            event="failed change class priority_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeClassPriority_identity",
            description="instance of failed change class priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeClassPriority_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change class priority error_identity",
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
                FailedChangeClassPriority.__init_from_dict__(instance.to_dict()),
                FailedChangeClassPriority.__init_from_json__(instance.to_json()),
                FailedChangeClassPriority.__init_from_bytes__(instance.to_bytes())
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
