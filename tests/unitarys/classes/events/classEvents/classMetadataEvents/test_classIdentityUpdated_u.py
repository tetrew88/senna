"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classIdentityUpdated import *

class Test_classIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the ClassIdentityUpdated

            attribute:
                classIdentityUpdated: class to test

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
        self.classIdentityUpdated = ClassIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataEvent",
            event="class identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassIdentityUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classIdentityUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classIdentityUpdated, ClassIdentityUpdated)
        assert isinstance(self.classIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.classIdentityUpdated, ClassEvent)
        assert isinstance(self.classIdentityUpdated, Event)
        assert isinstance(self.classIdentityUpdated, MainClass)
        assert isinstance(self.classIdentityUpdated, Exception)

        assert self.classIdentityUpdated.id == 1
        assert self.classIdentityUpdated.metadataField == "identity"
        assert self.classIdentityUpdated.modifiedKeys == ["className", "classCode"]
        assert self.classIdentityUpdated.targetId == 42
        assert self.classIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.classIdentityUpdated.eventType == "classMetadataEvent"
        assert self.classIdentityUpdated.event == "class identity updated"
        assert self.classIdentityUpdated.classType == "ClassIdentityUpdated"
        assert self.classIdentityUpdated.className == "ClassIdentityUpdated"
        assert self.classIdentityUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassIdentityUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "identity"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classMetadataEvent"
        assert defaultEvt.event == "class identity updated"
        assert defaultEvt.classType == "ClassIdentityUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassIdentityUpdated):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassIdentityUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ClassIdentityUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ClassIdentityUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classIdentityUpdated.to_dict()
        createdEvent = ClassIdentityUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassIdentityUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassIdentityUpdated.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classIdentityUpdated.to_json()
        createdEvent = ClassIdentityUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassIdentityUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassIdentityUpdated.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classIdentityUpdated.to_bytes()
        createdEvent = ClassIdentityUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassIdentityUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassIdentityUpdated.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassIdentityUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="identity_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classMetadataEvent_identity",
            event="class identity updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassIdentityUpdated_identity",
            description="instance of class identity updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassIdentityUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class identity updated event_identity",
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
                ClassIdentityUpdated.__init_from_dict__(instance.to_dict()),
                ClassIdentityUpdated.__init_from_json__(instance.to_json()),
                ClassIdentityUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
