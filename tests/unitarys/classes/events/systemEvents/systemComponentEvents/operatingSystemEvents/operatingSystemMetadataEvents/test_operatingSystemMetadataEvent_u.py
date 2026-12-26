"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemMetadataEvent import *

class Test_operatingSystemMetadataEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemMetadataEvent

            attribute:
                operatingSystemMetadataEvent: class to test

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

    def build_operatingSystemMetadataEvent(self, readOnly: bool = False):
        return OperatingSystemMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="operatingSystemMetadataEvent",
            event="operating system metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemMetadataEvent",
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
            self.operatingSystemMetadataEvent = self.build_operatingSystemMetadataEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemMetadataEvent, OperatingSystemMetadataEvent)
        assert isinstance(self.operatingSystemMetadataEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemMetadataEvent, SystemComponentMetadataEvent)
        assert isinstance(self.operatingSystemMetadataEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.operatingSystemMetadataEvent, ClassEvent)
        assert isinstance(self.operatingSystemMetadataEvent, Event)
        assert isinstance(self.operatingSystemMetadataEvent, MainClass)
        assert isinstance(self.operatingSystemMetadataEvent, Exception)

        assert self.operatingSystemMetadataEvent.id == 1
        assert self.operatingSystemMetadataEvent.metadataField == "description"
        assert self.operatingSystemMetadataEvent.modifiedKeys == ["description"]
        assert self.operatingSystemMetadataEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemMetadataEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemMetadataEvent.targetComponentName == "test component"
        assert self.operatingSystemMetadataEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemMetadataEvent.targetSystemId == 7
        assert self.operatingSystemMetadataEvent.targetId == 42
        assert self.operatingSystemMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemMetadataEvent.targetClassName == "TestTarget"
        assert self.operatingSystemMetadataEvent.targetClassId == 10
        assert self.operatingSystemMetadataEvent.targetClassCode == 256
        assert self.operatingSystemMetadataEvent.eventType == "operatingSystemMetadataEvent"
        assert self.operatingSystemMetadataEvent.event == "operating system metadata event"
        assert self.operatingSystemMetadataEvent.classType == "OperatingSystemMetadataEvent"
        assert self.operatingSystemMetadataEvent.className == "OperatingSystemMetadataEvent"
        assert self.operatingSystemMetadataEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemMetadataEvent = OperatingSystemMetadataEvent()
        assert defaultOperatingSystemMetadataEvent.id == 0
        assert defaultOperatingSystemMetadataEvent.readOnly == True
        assert defaultOperatingSystemMetadataEvent.metadataField == ""
        assert defaultOperatingSystemMetadataEvent.modifiedKeys == []
        assert defaultOperatingSystemMetadataEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemMetadataEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemMetadataEvent.targetComponentName == ""
        assert defaultOperatingSystemMetadataEvent.targetComponentType == ""
        assert defaultOperatingSystemMetadataEvent.targetSystemId == 0
        assert defaultOperatingSystemMetadataEvent.targetId == 0
        assert defaultOperatingSystemMetadataEvent.targetClassUuid == ""
        assert defaultOperatingSystemMetadataEvent.targetClassName == ""
        assert defaultOperatingSystemMetadataEvent.targetClassId == 0
        assert defaultOperatingSystemMetadataEvent.targetClassCode == 0
        assert defaultOperatingSystemMetadataEvent.eventType == "operatingSystemMetadataEvent"
        assert defaultOperatingSystemMetadataEvent.event == "operating system metadata event"
        assert defaultOperatingSystemMetadataEvent.eventCode == 0
        assert defaultOperatingSystemMetadataEvent.eventLevel == 0
        assert defaultOperatingSystemMetadataEvent.classType == "OperatingSystemMetadataEvent"
        assert defaultOperatingSystemMetadataEvent.className == "OperatingSystemMetadataEvent"
        assert defaultOperatingSystemMetadataEvent.isConform == True

        with self.assertRaises(OperatingSystemMetadataEvent):
            raise defaultOperatingSystemMetadataEvent
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemMetadataEvent
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultOperatingSystemMetadataEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultOperatingSystemMetadataEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemMetadataEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemMetadataEvent

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                OperatingSystemMetadataEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemMetadataEvent.to_dict()
        createdOperatingSystemMetadataEvent = OperatingSystemMetadataEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemMetadataEvent, OperatingSystemMetadataEvent)
        assert createdOperatingSystemMetadataEvent == self.operatingSystemMetadataEvent
        assert createdOperatingSystemMetadataEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemMetadataEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemMetadataEvent = OperatingSystemMetadataEvent.__init_from_json__(self.operatingSystemMetadataEvent.to_json())
        assert isinstance(createdOperatingSystemMetadataEvent, OperatingSystemMetadataEvent)
        assert createdOperatingSystemMetadataEvent == self.operatingSystemMetadataEvent

        with self.assertRaises(TypeError):
            OperatingSystemMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemMetadataEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemMetadataEvent = OperatingSystemMetadataEvent.__init_from_bytes__(self.operatingSystemMetadataEvent.to_bytes())
        assert isinstance(createdOperatingSystemMetadataEvent, OperatingSystemMetadataEvent)
        assert createdOperatingSystemMetadataEvent == self.operatingSystemMetadataEvent

        with self.assertRaises(TypeError):
            OperatingSystemMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemMetadataEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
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
            setattr(self.operatingSystemMetadataEvent, attributeName, newValue)
            assert getattr(self.operatingSystemMetadataEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemMetadataEvent, attributeName, badValue)
            assert getattr(self.operatingSystemMetadataEvent, attributeName) == newValue

            self.operatingSystemMetadataEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemMetadataEvent, attributeName, newValue)
            self.operatingSystemMetadataEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemMetadataEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
            value = getattr(self.operatingSystemMetadataEvent, attributeName)
            setattr(self.operatingSystemMetadataEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemMetadataEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemMetadataEvent.check_attributes_conformity() == False
            assert self.operatingSystemMetadataEvent.isConform == False
            assert str(self.operatingSystemMetadataEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemMetadataEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemMetadataEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemMetadataEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemMetadataEvent.set_target_from_instance(source) == True
        assert self.operatingSystemMetadataEvent.targetId == 55
        assert self.operatingSystemMetadataEvent.targetClassUuid == source.uuid
        assert self.operatingSystemMetadataEvent.targetClassName == source.className
        assert self.operatingSystemMetadataEvent.targetClassId == 12
        assert self.operatingSystemMetadataEvent.targetClassCode == 0x120
        assert self.operatingSystemMetadataEvent.targetComponentName == source.componentName
        assert self.operatingSystemMetadataEvent.targetComponentType == source.componentType
        assert self.operatingSystemMetadataEvent.targetSystemId == source.systemId
        assert self.operatingSystemMetadataEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemMetadataEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemMetadataEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemMetadataEvent.set_target_from_instance(source) == False

        self.operatingSystemMetadataEvent.lock()
        assert self.operatingSystemMetadataEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemMetadataEvent.set_target_from_component(source) == True
        assert self.operatingSystemMetadataEvent.targetId == 55
        assert self.operatingSystemMetadataEvent.targetClassUuid == source.uuid
        assert self.operatingSystemMetadataEvent.targetClassName == source.className
        assert self.operatingSystemMetadataEvent.targetClassId == 12
        assert self.operatingSystemMetadataEvent.targetClassCode == 0x120
        assert self.operatingSystemMetadataEvent.targetComponentName == source.componentName
        assert self.operatingSystemMetadataEvent.targetComponentType == source.componentType
        assert self.operatingSystemMetadataEvent.targetSystemId == source.systemId
        assert self.operatingSystemMetadataEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemMetadataEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemMetadataEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemMetadataEvent.set_target_from_component(source) == False

        self.operatingSystemMetadataEvent.lock()
        assert self.operatingSystemMetadataEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemMetadataEvent.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.operatingSystemMetadataEvent.metadataField == "tags"
        assert self.operatingSystemMetadataEvent.modifiedKeys == ["tags"]
        assert self.operatingSystemMetadataEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemMetadataEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemMetadataEvent.targetComponentName == "new component"
        assert self.operatingSystemMetadataEvent.targetComponentType == "soundCard"
        assert self.operatingSystemMetadataEvent.targetSystemId == 8
        assert self.operatingSystemMetadataEvent.targetId == 43
        assert self.operatingSystemMetadataEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemMetadataEvent.targetClassName == "NewTarget"
        assert self.operatingSystemMetadataEvent.targetClassId == 11
        assert self.operatingSystemMetadataEvent.targetClassCode == 257
        assert self.operatingSystemMetadataEvent.description == "updated"

        assert self.operatingSystemMetadataEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemMetadataEvent.update("not_a_dict") == False
        assert self.operatingSystemMetadataEvent.update({"readOnly": True}) == True
        assert self.operatingSystemMetadataEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemMetadataEvent.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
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
        assert data["checksum"] == self.operatingSystemMetadataEvent.checksum
        assert "checksum" not in self.operatingSystemMetadataEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemMetadataEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemMetadataEvent.to_dict()) == True
        assert target == self.operatingSystemMetadataEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemMetadataEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemMetadataEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemMetadataEvent)
        assert "metadataField: description" in text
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
        assert self.operatingSystemMetadataEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemMetadataEvent.uuid == "restored-uuid"
        assert self.operatingSystemMetadataEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemMetadataEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemMetadataEvent.checksum
        assert self.operatingSystemMetadataEvent.restore_identity({}) == False
        assert self.operatingSystemMetadataEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemMetadataEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemMetadataEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemMetadataEvent.clone()
            assert clone.uuid != self.operatingSystemMetadataEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemMetadataEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemMetadataEvent = self.build_operatingSystemMetadataEvent(readOnly=True)
        assert lockedOperatingSystemMetadataEvent.unlock() == True
        assert lockedOperatingSystemMetadataEvent.instanceVersion == 2
        assert lockedOperatingSystemMetadataEvent.unlock() == False
        assert lockedOperatingSystemMetadataEvent.instanceVersion == 2
