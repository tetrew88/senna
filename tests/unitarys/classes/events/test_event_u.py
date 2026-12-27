"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.event import *

class Test_event_u(unittest.TestCase):
    """
        testing class of the Event

            attribute:
                event: class to test

            test list:
                class conformity
                creation

                properties:
                    eventId
                    eventType
                    event
                    subEvent
                    eventDatetime
                    eventCode
                    eventLevel
                    processed
                    strEventDatetime
                    eventDatetimeIsoFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_eventId_conformity
                        check_eventType_conformity
                        check_event_conformity
                        check_subEvent_conformity
                        check_eventDatetime_conformity
                        check_eventCode_conformity
                        check_eventLevel_conformity
                        check_processed_conformity
                        check_strEventDatetime_conformity
                        check_eventDatetimeIsoFormat_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    gestion methods:
                        treat
                        untreat

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.event = Event(
            id=1,
            eventId=10,
            eventType="testEventType",
            event="test event message",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="Event",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="Event",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["tag1"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )


    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.event, Event)
        assert isinstance(self.event, MainClass)
        assert isinstance(self.event, Exception)

        assert self.event.id == 1
        assert self.event.eventId == 10
        assert self.event.eventType == "testEventType"
        assert self.event.event == "test event message"
        assert self.event.subEvent == "testSubEvent"
        assert self.event.eventCode == 200
        assert self.event.eventLevel == 1
        assert self.event.processed == False
        assert self.event.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = Event(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.eventId == 0
        assert defaultEvent.eventType == "event"
        assert defaultEvent.event == "event"
        assert defaultEvent.subEvent == ""
        assert defaultEvent.eventCode == 0
        assert defaultEvent.eventLevel == 0
        assert defaultEvent.processed == False
        assert defaultEvent.isConform == True

        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            Event(eventId="bad_int")
        with self.assertRaises(TypeError):
            Event(eventType=123)
        with self.assertRaises(TypeError):
            Event(event=123)
        with self.assertRaises(TypeError):
            Event(subEvent=123)
        with self.assertRaises(TypeError):
            Event(eventDatetime="bad_datetime")
        with self.assertRaises(TypeError):
            Event(eventCode="bad_int")
        with self.assertRaises(TypeError):
            Event(eventLevel="bad_int")
        with self.assertRaises(TypeError):
            Event(processed="bad_bool")


    def test_get_attributes_names(self):
        class CustomEvent(Event):
            def __init__(self, zoneName: str = "", **attributes):
                self.zoneName = zoneName
                Event.__init__(self, **attributes)

        names = Event.get_attributes_names()
        assert "self" not in names
        assert "id" in names
        assert "eventDatetime" in names
        assert len(names) == len(set(names))
        assert CustomEvent.get_attributes_names() == ["zoneName", *names]

    def test__init_from_dict__of_a_class_which_only_inherit(self):
        # a class which inherit of an event can be rebuilt without writing the static methods again
        class CustomEvent(Event):
            pass

        source = CustomEvent(id=7, event="custom", readOnly=False)

        for rebuilt in (
            CustomEvent.__init_from_dict__(source.to_dict()),
            CustomEvent.__init_from_json__(source.to_json()),
            CustomEvent.__init_from_bytes__(source.to_bytes())
        ):
            assert type(rebuilt) == CustomEvent
            assert rebuilt == source

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.event.to_dict()
        createdEvent = Event.__init_from_dict__(validDict)

        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.eventId == validDict["eventId"]
        assert createdEvent.eventType == validDict["eventType"]
        assert createdEvent.event == validDict["event"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            Event.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            Event.__init_from_dict__({"eventId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.event.to_json()
        createdEvent = Event.__init_from_json__(validJson)

        assert isinstance(createdEvent, Event)
        assert createdEvent.id == self.event.id
        assert createdEvent.eventId == self.event.eventId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            Event.__init_from_json__(False)

        with self.assertRaises(KeyError):
            Event.__init_from_json__(json.dumps({"eventId": 1}))


    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.event.to_bytes()
        createdEvent = Event.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, Event)
        assert createdEvent.id == self.event.id
        assert createdEvent.eventId == self.event.eventId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            Event.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            Event.__init_from_bytes__(json.dumps({"eventId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_eventId(self):
        assert self.event.eventId == 10

    def test_eventId_setter(self):
        self.event.eventId = 25
        assert self.event.eventId == 25

        self.event._readOnly = True
        with self.assertRaises(PermissionError):
            self.event.eventId = 30
        self.event._readOnly = False

        with self.assertRaises(TypeError):
            self.event.eventId = "invalid"

    def test_eventType(self):
        assert self.event.eventType == "testEventType"

    def test_eventType_setter(self):
        self.event.eventType = "newEventType"
        assert self.event.eventType == "newEventType"

        self.event._readOnly = True
        with self.assertRaises(PermissionError):
            self.event.eventType = "other"
        self.event._readOnly = False

        with self.assertRaises(TypeError):
            self.event.eventType = 123

    def test_event(self):
        assert self.event.event == "test event message"

    def test_event_setter(self):
        self.event.event = "updated message"
        assert self.event.event == "updated message"
        assert str(Exception.__str__(self.event)) == "updated message"

        self.event._readOnly = True
        with self.assertRaises(PermissionError):
            self.event.event = "blocked"
        self.event._readOnly = False

        with self.assertRaises(TypeError):
            self.event.event = 123

    def test_subEvent(self):
        assert self.event.subEvent == "testSubEvent"

    def test_subEvent_setter(self):
        self.event.subEvent = "newSubEvent"
        assert self.event.subEvent == "newSubEvent"

        self.event._readOnly = True
        with self.assertRaises(PermissionError):
            self.event.subEvent = "blocked"
        self.event._readOnly = False

        with self.assertRaises(TypeError):
            self.event.subEvent = 123

    def test_eventDatetime(self):
        assert isinstance(self.event.eventDatetime, datetime)

    def test_eventDatetime_is_in_utc(self):
        utcDatetime = datetime(2026, 12, 26, 13, 30, tzinfo=timezone.utc)

        with freeze_time("2026-12-26 13:30:00"):
            assert Event().eventDatetime == utcDatetime

        event = Event(eventDatetime=datetime(2026, 12, 26, 22, 30, tzinfo=timezone(timedelta(hours=9))), readOnly=False)
        assert event.eventDatetimeIsoFormat == "2026-12-26T13:30:00+00:00"

        # a datetime without timezone is in the local time of the computer, also in the data saved by the old versions of the core
        localDatetime = datetime(2026, 12, 26, 14, 30)
        localEvent = Event(eventDatetime=localDatetime)
        assert localEvent.eventDatetime == localDatetime.astimezone(timezone.utc)
        assert localEvent.strEventDatetime == "26 décembre 2026, 14:30:00"

        oldData = localEvent.to_dict()
        oldData["eventDatetimeIsoFormat"] = "2026-12-26T14:30:00"
        assert Event.__init_from_dict__(oldData).eventDatetime == localEvent.eventDatetime
        assert event.from_dict(oldData) == True
        assert event.eventDatetime == localEvent.eventDatetime

        with self.assertRaises(ValueError):
            Event(eventDatetime=datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2))))

    def test_eventDatetime_setter(self):
        with self.assertRaises(PermissionError):
            self.event.eventDatetime = datetime.now()

    def test_eventCode(self):
        assert self.event.eventCode == 200

    def test_eventCode_setter(self):
        self.event.eventCode = 404
        assert self.event.eventCode == 404

        self.event._readOnly = True
        with self.assertRaises(PermissionError):
            self.event.eventCode = 500
        self.event._readOnly = False

        with self.assertRaises(TypeError):
            self.event.eventCode = "invalid"

    def test_eventLevel(self):
        assert self.event.eventLevel == 1

    def test_eventLevel_setter(self):
        self.event.eventLevel = 3
        assert self.event.eventLevel == 3

        self.event._readOnly = True
        with self.assertRaises(PermissionError):
            self.event.eventLevel = 0
        self.event._readOnly = False

        with self.assertRaises(TypeError):
            self.event.eventLevel = "invalid"

    def test_processed(self):
        assert self.event.processed == False

    def test_processed_setter(self):
        self.event.processed = True
        assert self.event.processed == True

        self.event._readOnly = True
        with self.assertRaises(PermissionError):
            self.event.processed = False
        self.event._readOnly = False

        with self.assertRaises(TypeError):
            self.event.processed = "invalid"

    def test_strEventDatetime(self):
        assert isinstance(self.event.strEventDatetime, str)

        # local hour: it must not be written as a UTC hour ("TU" in french)
        with mock.patch.object(self.event, "_eventDatetime", new=datetime(2026, 12, 26, 14, 30)):
            assert self.event.strEventDatetime == "26 décembre 2026, 14:30:00"

    def test_strEventDatetime_setter(self):
        with self.assertRaises(PermissionError):
            self.event.strEventDatetime = "abc"

    def test_eventDatetimeIsoFormat(self):
        assert isinstance(self.event.eventDatetimeIsoFormat, str)

    def test_eventDatetimeIsoFormat_setter(self):
        with self.assertRaises(PermissionError):
            self.event.eventDatetimeIsoFormat = "abc"


    ###methods###
    """check methods"""
    def test_check_eventId_conformity(self):
        assert self.event.check_eventId_conformity() == True
        with mock.patch.object(self.event, "_eventId", new="bad"):
            assert self.event.check_eventId_conformity() == False

    def test_check_eventType_conformity(self):
        assert self.event.check_eventType_conformity() == True
        with mock.patch.object(self.event, "_eventType", new=123):
            assert self.event.check_eventType_conformity() == False

    def test_check_event_conformity(self):
        assert self.event.check_event_conformity() == True
        with mock.patch.object(self.event, "_event", new=123):
            assert self.event.check_event_conformity() == False

    def test_check_subEvent_conformity(self):
        assert self.event.check_subEvent_conformity() == True
        with mock.patch.object(self.event, "_subEvent", new=123):
            assert self.event.check_subEvent_conformity() == False

    def test_check_eventDatetime_conformity(self):
        assert self.event.check_eventDatetime_conformity() == True
        with mock.patch.object(self.event, "_eventDatetime", new="bad"):
            assert self.event.check_eventDatetime_conformity() == False

    def test_check_eventCode_conformity(self):
        assert self.event.check_eventCode_conformity() == True
        with mock.patch.object(self.event, "_eventCode", new="bad"):
            assert self.event.check_eventCode_conformity() == False

    def test_check_eventLevel_conformity(self):
        assert self.event.check_eventLevel_conformity() == True
        with mock.patch.object(self.event, "_eventLevel", new="bad"):
            assert self.event.check_eventLevel_conformity() == False

    def test_check_processed_conformity(self):
        assert self.event.check_processed_conformity() == True
        with mock.patch.object(self.event, "_processed", new="bad"):
            assert self.event.check_processed_conformity() == False

    def test_check_strEventDatetime_conformity(self):
        assert self.event.check_strEventDatetime_conformity() == True
        with patch.object(Event, 'strEventDatetime', new_callable=mock.PropertyMock, return_value=123):
            assert self.event.check_strEventDatetime_conformity() == False

    def test_check_eventDatetimeIsoFormat_conformity(self):
        assert self.event.check_eventDatetimeIsoFormat_conformity() == True
        with patch.object(Event, 'eventDatetimeIsoFormat', new_callable=mock.PropertyMock, return_value=123):
            assert self.event.check_eventDatetimeIsoFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.event.check_attributes_conformity() == True

        with patch.object(MainClass, 'check_attributes_conformity', return_value=False):
            assert self.event.check_attributes_conformity() == False

        with patch.object(self.event, 'check_eventId_conformity', return_value=False):
            assert self.event.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "eventId": 50,
            "eventType": "updatedEventType",
            "event": "updated event",
            "subEvent": "updatedSubEvent",
            "eventCode": 201,
            "eventLevel": 3,
            "processed": True,
            "unknownKey": "ignored"
        }

        assert self.event.update(updateData) == True
        assert self.event.id == 99
        assert self.event.eventId == 50
        assert self.event.eventType == "updatedEventType"
        assert self.event.event == "updated event"
        assert self.event.subEvent == "updatedSubEvent"
        assert self.event.eventCode == 201
        assert self.event.eventLevel == 3
        assert self.event.processed == True

        assert self.event.update(False) == False
        assert self.event.update({"unknownOnly": 123}) == False

        self.event._readOnly = True
        assert self.event.update(updateData) == False
        self.event._readOnly = False


    """gestion methods"""
    def test_treat(self):
        assert self.event.treat() == True
        assert self.event.processed == True

        self.event._readOnly = True
        assert self.event.treat() == False
        self.event._readOnly = False

    def test_untreat(self):
        self.event._processed = True
        assert self.event.untreat() == True
        assert self.event.processed == False

        self.event._readOnly = True
        assert self.event.untreat() == False
        self.event._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.event.to_dict()
        assert data["id"] == 1
        assert data["eventId"] == 10
        assert data["eventType"] == "testEventType"
        assert "checksum" in data

        dataNoChecksum = self.event.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.event, 'check_conformity', return_value=False):
            assert self.event.to_dict() == {}

    def test_from_dict(self):
        data = self.event.to_dict()
        data["id"] = 88
        data["eventId"] = 77
        assert self.event.from_dict(data) == True
        assert self.event.id == 88
        assert self.event.eventId == 77

        assert self.event.from_dict(False) == False
        assert self.event.from_dict({"bad": "dict"}) == False

        self.event._readOnly = True
        assert self.event.from_dict(data) == False
        self.event._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.event)
        assert "id: 1" in strOutput
        assert "eventId: 10" in strOutput
        assert "eventType: testEventType" in strOutput

        with patch.object(self.event, 'check_conformity', return_value=False):
            assert str(self.event) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return Event(
            eventId=1,
            eventType="event_identity",
            event="event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="Event_identity",
            description="instance of event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="Event_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event of the core_identity",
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
                Event.__init_from_dict__(instance.to_dict()),
                Event.__init_from_json__(instance.to_json()),
                Event.__init_from_bytes__(instance.to_bytes())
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
