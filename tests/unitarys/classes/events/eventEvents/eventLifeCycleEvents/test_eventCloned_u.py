"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventCloned import *

class Test_eventCloned_u(unittest.TestCase):
    """
        testing class of the EventCloned

            attribute:
                eventCloned: class to test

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

                target event:
                    set_target_from_event
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventCloned = EventCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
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
            eventType="eventLifeCycleEvent",
            event="event cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventCloned, EventCloned)
        assert isinstance(self.eventCloned, EventLifeCycleEvent)
        assert isinstance(self.eventCloned, ClassLifeCycleEvent)
        assert isinstance(self.eventCloned, EventEvent)
        assert isinstance(self.eventCloned, ClassEvent)
        assert isinstance(self.eventCloned, Event)
        assert isinstance(self.eventCloned, MainClass)
        assert isinstance(self.eventCloned, Exception)

        assert self.eventCloned.id == 1
        assert self.eventCloned.cloneId == 99
        assert self.eventCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.eventCloned.targetEventId == 100
        assert self.eventCloned.targetEventType == "systemEvent"
        assert self.eventCloned.targetEventName == "system boot"
        assert self.eventCloned.targetEventCode == 201
        assert self.eventCloned.targetId == 42
        assert self.eventCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.eventCloned.targetClassName == "TestTargetEvent"
        assert self.eventCloned.targetClassId == 10
        assert self.eventCloned.targetClassCode == 0x100
        assert self.eventCloned.eventType == "eventLifeCycleEvent"
        assert self.eventCloned.event == "event cloned"
        assert self.eventCloned.classType == "EventCloned"
        assert self.eventCloned.className == "EventCloned"
        assert self.eventCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventCloned = EventCloned(readOnly=False)
        assert defaultEventCloned.id == 0
        assert defaultEventCloned.cloneId == 0
        assert defaultEventCloned.cloneUuid == ""
        assert defaultEventCloned.targetId == 0
        assert defaultEventCloned.targetClassUuid == ""
        assert defaultEventCloned.eventType == "eventLifeCycleEvent"
        assert defaultEventCloned.event == "event cloned"
        assert defaultEventCloned.classType == "EventCloned"
        assert defaultEventCloned.className == "EventCloned"
        assert defaultEventCloned.isConform == True

        with self.assertRaises(EventCloned):
            raise defaultEventCloned
        with self.assertRaises(EventLifeCycleEvent):
            raise defaultEventCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEventCloned
        with self.assertRaises(EventEvent):
            raise defaultEventCloned
        with self.assertRaises(ClassEvent):
            raise defaultEventCloned
        with self.assertRaises(Event):
            raise defaultEventCloned

        with self.assertRaises(TypeError):
            EventCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            EventCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            EventCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventCloned.to_dict()
        createdEvent = EventCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventCloned)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "eventLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventCloned.to_json()
        createdEvent = EventCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventCloned)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert createdEvent.id == self.eventCloned.id
        assert createdEvent.cloneId == self.eventCloned.cloneId
        assert createdEvent.cloneUuid == self.eventCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventCloned.to_bytes()
        createdEvent = EventCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventCloned)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert createdEvent.id == self.eventCloned.id
        assert createdEvent.cloneId == self.eventCloned.cloneId
        assert createdEvent.cloneUuid == self.eventCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.eventCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.eventCloned.cloneId = 150
        assert self.eventCloned.cloneId == 150

        self.eventCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventCloned.cloneId = 200
        self.eventCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.eventCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.eventCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.eventCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.eventCloned.cloneUuid == "new-clone-uuid-9999"

        self.eventCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventCloned.cloneUuid = "blocked"
        self.eventCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.eventCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.eventCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.eventCloned, "_cloneId", new="bad"):
            assert self.eventCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.eventCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.eventCloned, "_cloneUuid", new=123):
            assert self.eventCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventCloned.check_attributes_conformity() == True

        with patch.object(EventLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventCloned.check_attributes_conformity() == False

        with patch.object(self.eventCloned, 'check_cloneId_conformity', return_value=False):
            assert self.eventCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = Event(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.eventCloned.set_clone_from_instance(clonedObj) == True
        assert self.eventCloned.cloneId == 202
        assert self.eventCloned.cloneUuid == clonedObj.uuid

        assert self.eventCloned.set_clone_from_instance("not_a_mainclass") == False

        self.eventCloned._readOnly = True
        assert self.eventCloned.set_clone_from_instance(clonedObj) == False
        self.eventCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventCloned.update(updateData) == True
        assert self.eventCloned.id == 99
        assert self.eventCloned.cloneId == 303
        assert self.eventCloned.cloneUuid == "updated-clone-uuid"
        assert self.eventCloned.targetId == 88

        assert self.eventCloned.update(False) == False
        assert self.eventCloned.update({"unknownOnly": 123}) == False

        self.eventCloned._readOnly = True
        assert self.eventCloned.update(updateData) == False
        self.eventCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.eventCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventCloned, 'check_conformity', return_value=False):
            assert self.eventCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.eventCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.eventCloned.from_dict(data) == True
        assert self.eventCloned.cloneId == 404
        assert self.eventCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.eventCloned.from_dict(False) == False
        assert self.eventCloned.from_dict({"bad": "dict"}) == False

        self.eventCloned._readOnly = True
        assert self.eventCloned.from_dict(data) == False
        self.eventCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.eventCloned, 'check_conformity', return_value=False):
            assert str(self.eventCloned) == "class not conform"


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

        for setTarget in (self.eventCloned.set_target_from_event, self.eventCloned.set_target_from_instance):
            self.eventCloned.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventCloned.targetId == 55
            assert self.eventCloned.targetClassUuid == sourceEvent.uuid
            assert self.eventCloned.targetClassName == "CustomEvent"
            assert self.eventCloned.targetClassId == 12
            assert self.eventCloned.targetClassCode == 0x120
            assert self.eventCloned.targetEventId == 77
            assert self.eventCloned.targetEventType == "customEvent"
            assert self.eventCloned.targetEventName == "custom triggered"
            assert self.eventCloned.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventCloned.targetId == 55
            assert self.eventCloned.targetEventId == 77

        self.eventCloned.lock()
        assert self.eventCloned.set_target_from_event(sourceEvent) == False
        assert self.eventCloned.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventCloned.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventCloned.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventCloned.targetEventId == 88
        assert self.eventCloned.targetEventType == "updatedEvent"
        assert self.eventCloned.targetEventName == "updated name"
        assert self.eventCloned.targetEventCode == 204
        assert self.eventCloned.targetId == 43
        assert self.eventCloned.readOnly == True


    def test_not_event_instance_is_refused(self):
        checksum = self.eventCloned.checksum

        assert self.eventCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.eventCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            eventType="eventLifeCycleEvent_identity",
            event="event cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventCloned_identity",
            description="instance of event cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event cloned event_identity",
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
                EventCloned.__init_from_dict__(instance.to_dict()),
                EventCloned.__init_from_json__(instance.to_json()),
                EventCloned.__init_from_bytes__(instance.to_bytes())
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
