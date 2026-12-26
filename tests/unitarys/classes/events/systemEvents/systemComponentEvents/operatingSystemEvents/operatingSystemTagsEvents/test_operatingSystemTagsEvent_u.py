"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsEvent import *

class Test_operatingSystemTagsEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemTagsEvent

            attribute:
                operatingSystemTagsEvent: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_operatingSystemTagsEvent(self, readOnly: bool = False):
        return OperatingSystemTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemTagsEvent",
            event="operating system tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.operatingSystemTagsEvent = self.build_operatingSystemTagsEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemTagsEvent, OperatingSystemTagsEvent)
        assert isinstance(self.operatingSystemTagsEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemTagsEvent, SystemComponentTagsEvent)
        assert isinstance(self.operatingSystemTagsEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemTagsEvent, ClassTagsEvent)
        assert isinstance(self.operatingSystemTagsEvent, ClassEvent)
        assert isinstance(self.operatingSystemTagsEvent, Event)
        assert isinstance(self.operatingSystemTagsEvent, MainClass)
        assert isinstance(self.operatingSystemTagsEvent, Exception)

        assert self.operatingSystemTagsEvent.id == 1
        assert self.operatingSystemTagsEvent.tagAction == "added"
        assert self.operatingSystemTagsEvent.targetTag == "office"
        assert self.operatingSystemTagsEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemTagsEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemTagsEvent.targetComponentName == "test component"
        assert self.operatingSystemTagsEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemTagsEvent.targetSystemId == 7
        assert self.operatingSystemTagsEvent.targetId == 42
        assert self.operatingSystemTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemTagsEvent.targetClassName == "TestTarget"
        assert self.operatingSystemTagsEvent.targetClassId == 10
        assert self.operatingSystemTagsEvent.targetClassCode == 256
        assert self.operatingSystemTagsEvent.eventType == "operatingSystemTagsEvent"
        assert self.operatingSystemTagsEvent.event == "operating system tags event"
        assert self.operatingSystemTagsEvent.classType == "OperatingSystemTagsEvent"
        assert self.operatingSystemTagsEvent.className == "OperatingSystemTagsEvent"
        assert self.operatingSystemTagsEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemTagsEvent = OperatingSystemTagsEvent()
        assert defaultOperatingSystemTagsEvent.id == 0
        assert defaultOperatingSystemTagsEvent.readOnly == True
        assert defaultOperatingSystemTagsEvent.tagAction == ""
        assert defaultOperatingSystemTagsEvent.targetTag == ""
        assert defaultOperatingSystemTagsEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemTagsEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemTagsEvent.targetComponentName == ""
        assert defaultOperatingSystemTagsEvent.targetComponentType == ""
        assert defaultOperatingSystemTagsEvent.targetSystemId == 0
        assert defaultOperatingSystemTagsEvent.targetId == 0
        assert defaultOperatingSystemTagsEvent.targetClassUuid == ""
        assert defaultOperatingSystemTagsEvent.targetClassName == ""
        assert defaultOperatingSystemTagsEvent.targetClassId == 0
        assert defaultOperatingSystemTagsEvent.targetClassCode == 0
        assert defaultOperatingSystemTagsEvent.eventType == "operatingSystemTagsEvent"
        assert defaultOperatingSystemTagsEvent.event == "operating system tags event"
        assert defaultOperatingSystemTagsEvent.eventCode == 0
        assert defaultOperatingSystemTagsEvent.eventLevel == 0
        assert defaultOperatingSystemTagsEvent.classType == "OperatingSystemTagsEvent"
        assert defaultOperatingSystemTagsEvent.className == "OperatingSystemTagsEvent"
        assert defaultOperatingSystemTagsEvent.isConform == True

        with self.assertRaises(OperatingSystemTagsEvent):
            raise defaultOperatingSystemTagsEvent
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemTagsEvent
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultOperatingSystemTagsEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise defaultOperatingSystemTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemTagsEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemTagsEvent

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                OperatingSystemTagsEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemTagsEvent.to_dict()
        createdOperatingSystemTagsEvent = OperatingSystemTagsEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemTagsEvent, OperatingSystemTagsEvent)
        assert createdOperatingSystemTagsEvent == self.operatingSystemTagsEvent
        assert createdOperatingSystemTagsEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemTagsEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemTagsEvent = OperatingSystemTagsEvent.__init_from_json__(self.operatingSystemTagsEvent.to_json())
        assert isinstance(createdOperatingSystemTagsEvent, OperatingSystemTagsEvent)
        assert createdOperatingSystemTagsEvent == self.operatingSystemTagsEvent

        with self.assertRaises(TypeError):
            OperatingSystemTagsEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemTagsEvent = OperatingSystemTagsEvent.__init_from_bytes__(self.operatingSystemTagsEvent.to_bytes())
        assert isinstance(createdOperatingSystemTagsEvent, OperatingSystemTagsEvent)
        assert createdOperatingSystemTagsEvent == self.operatingSystemTagsEvent

        with self.assertRaises(TypeError):
            OperatingSystemTagsEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemTagsEvent, attributeName, newValue)
            assert getattr(self.operatingSystemTagsEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemTagsEvent, attributeName, badValue)
            assert getattr(self.operatingSystemTagsEvent, attributeName) == newValue

            self.operatingSystemTagsEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemTagsEvent, attributeName, newValue)
            self.operatingSystemTagsEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemTagsEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemTagsEvent, attributeName)
            setattr(self.operatingSystemTagsEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemTagsEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemTagsEvent.check_attributes_conformity() == False
            assert self.operatingSystemTagsEvent.isConform == False
            assert str(self.operatingSystemTagsEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemTagsEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemTagsEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemTagsEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemTagsEvent.set_target_from_instance(source) == True
        assert self.operatingSystemTagsEvent.targetId == 55
        assert self.operatingSystemTagsEvent.targetClassUuid == source.uuid
        assert self.operatingSystemTagsEvent.targetClassName == source.className
        assert self.operatingSystemTagsEvent.targetClassId == 12
        assert self.operatingSystemTagsEvent.targetClassCode == 0x120
        assert self.operatingSystemTagsEvent.targetComponentName == source.componentName
        assert self.operatingSystemTagsEvent.targetComponentType == source.componentType
        assert self.operatingSystemTagsEvent.targetSystemId == source.systemId
        assert self.operatingSystemTagsEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagsEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemTagsEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagsEvent.set_target_from_instance(source) == False

        self.operatingSystemTagsEvent.lock()
        assert self.operatingSystemTagsEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemTagsEvent.set_target_from_component(source) == True
        assert self.operatingSystemTagsEvent.targetId == 55
        assert self.operatingSystemTagsEvent.targetClassUuid == source.uuid
        assert self.operatingSystemTagsEvent.targetClassName == source.className
        assert self.operatingSystemTagsEvent.targetClassId == 12
        assert self.operatingSystemTagsEvent.targetClassCode == 0x120
        assert self.operatingSystemTagsEvent.targetComponentName == source.componentName
        assert self.operatingSystemTagsEvent.targetComponentType == source.componentType
        assert self.operatingSystemTagsEvent.targetSystemId == source.systemId
        assert self.operatingSystemTagsEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagsEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemTagsEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagsEvent.set_target_from_component(source) == False

        self.operatingSystemTagsEvent.lock()
        assert self.operatingSystemTagsEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "home",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.operatingSystemTagsEvent.tagAction == "removed"
        assert self.operatingSystemTagsEvent.targetTag == "home"
        assert self.operatingSystemTagsEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemTagsEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemTagsEvent.targetComponentName == "new component"
        assert self.operatingSystemTagsEvent.targetComponentType == "soundCard"
        assert self.operatingSystemTagsEvent.targetSystemId == 8
        assert self.operatingSystemTagsEvent.targetId == 43
        assert self.operatingSystemTagsEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemTagsEvent.targetClassName == "NewTarget"
        assert self.operatingSystemTagsEvent.targetClassId == 11
        assert self.operatingSystemTagsEvent.targetClassCode == 257
        assert self.operatingSystemTagsEvent.description == "updated"

        assert self.operatingSystemTagsEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemTagsEvent.update("not_a_dict") == False
        assert self.operatingSystemTagsEvent.update({"readOnly": True}) == True
        assert self.operatingSystemTagsEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemTagsEvent.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemTagsEvent.checksum
        assert "checksum" not in self.operatingSystemTagsEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemTagsEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemTagsEvent.to_dict()) == True
        assert target == self.operatingSystemTagsEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemTagsEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemTagsEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemTagsEvent)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.operatingSystemTagsEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemTagsEvent.uuid == "restored-uuid"
        assert self.operatingSystemTagsEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemTagsEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemTagsEvent.checksum
        assert self.operatingSystemTagsEvent.restore_identity({}) == False
        assert self.operatingSystemTagsEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemTagsEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemTagsEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemTagsEvent.clone()
            assert clone.uuid != self.operatingSystemTagsEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemTagsEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemTagsEvent = self.build_operatingSystemTagsEvent(readOnly=True)
        assert lockedOperatingSystemTagsEvent.unlock() == True
        assert lockedOperatingSystemTagsEvent.instanceVersion == 2
        assert lockedOperatingSystemTagsEvent.unlock() == False
        assert lockedOperatingSystemTagsEvent.instanceVersion == 2
