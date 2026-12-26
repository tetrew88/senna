"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagAdded import *

class Test_operatingSystemTagAdded_u(unittest.TestCase):
    """
        testing class of the OperatingSystemTagAdded

            attribute:
                operatingSystemTagAdded: class to test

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

    def build_operatingSystemTagAdded(self, readOnly: bool = False):
        return OperatingSystemTagAdded(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="operatingSystemTagAdded",
            event="operating system tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagAdded",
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
            self.operatingSystemTagAdded = self.build_operatingSystemTagAdded()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemTagAdded, OperatingSystemTagAdded)
        assert isinstance(self.operatingSystemTagAdded, OperatingSystemTagsEvent)
        assert isinstance(self.operatingSystemTagAdded, OperatingSystemEvent)
        assert isinstance(self.operatingSystemTagAdded, SystemComponentTagAdded)
        assert isinstance(self.operatingSystemTagAdded, SystemComponentTagsEvent)
        assert isinstance(self.operatingSystemTagAdded, SystemComponentEvent)
        assert isinstance(self.operatingSystemTagAdded, ClassTagsEvent)
        assert isinstance(self.operatingSystemTagAdded, ClassEvent)
        assert isinstance(self.operatingSystemTagAdded, Event)
        assert isinstance(self.operatingSystemTagAdded, MainClass)
        assert isinstance(self.operatingSystemTagAdded, Exception)

        assert self.operatingSystemTagAdded.id == 1
        assert self.operatingSystemTagAdded.targetTag == "office"
        assert self.operatingSystemTagAdded.tagAction == "added"
        assert self.operatingSystemTagAdded.targetOperatingSystemRelease == "11"
        assert self.operatingSystemTagAdded.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemTagAdded.targetComponentName == "test component"
        assert self.operatingSystemTagAdded.targetComponentType == "graphicCard"
        assert self.operatingSystemTagAdded.targetSystemId == 7
        assert self.operatingSystemTagAdded.targetId == 42
        assert self.operatingSystemTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemTagAdded.targetClassName == "TestTarget"
        assert self.operatingSystemTagAdded.targetClassId == 10
        assert self.operatingSystemTagAdded.targetClassCode == 256
        assert self.operatingSystemTagAdded.eventType == "operatingSystemTagAdded"
        assert self.operatingSystemTagAdded.event == "operating system tag added"
        assert self.operatingSystemTagAdded.classType == "OperatingSystemTagAdded"
        assert self.operatingSystemTagAdded.className == "OperatingSystemTagAdded"
        assert self.operatingSystemTagAdded.isConform == True

    def test_creation(self):
        defaultOperatingSystemTagAdded = OperatingSystemTagAdded()
        assert defaultOperatingSystemTagAdded.id == 0
        assert defaultOperatingSystemTagAdded.readOnly == True
        assert defaultOperatingSystemTagAdded.targetTag == ""
        assert defaultOperatingSystemTagAdded.tagAction == "added"
        assert defaultOperatingSystemTagAdded.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemTagAdded.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemTagAdded.targetComponentName == ""
        assert defaultOperatingSystemTagAdded.targetComponentType == ""
        assert defaultOperatingSystemTagAdded.targetSystemId == 0
        assert defaultOperatingSystemTagAdded.targetId == 0
        assert defaultOperatingSystemTagAdded.targetClassUuid == ""
        assert defaultOperatingSystemTagAdded.targetClassName == ""
        assert defaultOperatingSystemTagAdded.targetClassId == 0
        assert defaultOperatingSystemTagAdded.targetClassCode == 0
        assert defaultOperatingSystemTagAdded.eventType == "operatingSystemTagsEvent"
        assert defaultOperatingSystemTagAdded.event == "operating system tag added"
        assert defaultOperatingSystemTagAdded.eventCode == 0
        assert defaultOperatingSystemTagAdded.eventLevel == 0
        assert defaultOperatingSystemTagAdded.classType == "OperatingSystemTagAdded"
        assert defaultOperatingSystemTagAdded.className == "OperatingSystemTagAdded"
        assert defaultOperatingSystemTagAdded.isConform == True

        with self.assertRaises(OperatingSystemTagAdded):
            raise defaultOperatingSystemTagAdded
        with self.assertRaises(OperatingSystemTagsEvent):
            raise defaultOperatingSystemTagAdded
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemTagAdded
        with self.assertRaises(SystemComponentTagAdded):
            raise defaultOperatingSystemTagAdded
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultOperatingSystemTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise defaultOperatingSystemTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemTagAdded
        with self.assertRaises(Event):
            raise defaultOperatingSystemTagAdded

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                OperatingSystemTagAdded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemTagAdded.to_dict()
        createdOperatingSystemTagAdded = OperatingSystemTagAdded.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemTagAdded, OperatingSystemTagAdded)
        assert createdOperatingSystemTagAdded == self.operatingSystemTagAdded
        assert createdOperatingSystemTagAdded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemTagAdded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagAdded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemTagAdded = OperatingSystemTagAdded.__init_from_json__(self.operatingSystemTagAdded.to_json())
        assert isinstance(createdOperatingSystemTagAdded, OperatingSystemTagAdded)
        assert createdOperatingSystemTagAdded == self.operatingSystemTagAdded

        with self.assertRaises(TypeError):
            OperatingSystemTagAdded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagAdded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemTagAdded = OperatingSystemTagAdded.__init_from_bytes__(self.operatingSystemTagAdded.to_bytes())
        assert isinstance(createdOperatingSystemTagAdded, OperatingSystemTagAdded)
        assert createdOperatingSystemTagAdded == self.operatingSystemTagAdded

        with self.assertRaises(TypeError):
            OperatingSystemTagAdded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagAdded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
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
            setattr(self.operatingSystemTagAdded, attributeName, newValue)
            assert getattr(self.operatingSystemTagAdded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemTagAdded, attributeName, badValue)
            assert getattr(self.operatingSystemTagAdded, attributeName) == newValue

            self.operatingSystemTagAdded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemTagAdded, attributeName, newValue)
            self.operatingSystemTagAdded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemTagAdded.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
            value = getattr(self.operatingSystemTagAdded, attributeName)
            setattr(self.operatingSystemTagAdded, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemTagAdded, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemTagAdded.check_attributes_conformity() == False
            assert self.operatingSystemTagAdded.isConform == False
            assert str(self.operatingSystemTagAdded) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemTagAdded, f"_{attributeName}", value)
            assert getattr(self.operatingSystemTagAdded, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemTagAdded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemTagAdded.set_target_from_instance(source) == True
        assert self.operatingSystemTagAdded.targetId == 55
        assert self.operatingSystemTagAdded.targetClassUuid == source.uuid
        assert self.operatingSystemTagAdded.targetClassName == source.className
        assert self.operatingSystemTagAdded.targetClassId == 12
        assert self.operatingSystemTagAdded.targetClassCode == 0x120
        assert self.operatingSystemTagAdded.targetComponentName == source.componentName
        assert self.operatingSystemTagAdded.targetComponentType == source.componentType
        assert self.operatingSystemTagAdded.targetSystemId == source.systemId
        assert self.operatingSystemTagAdded.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagAdded.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagAdded.set_target_from_instance(badSource) == False
        assert self.operatingSystemTagAdded.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagAdded.set_target_from_instance(source) == False

        self.operatingSystemTagAdded.lock()
        assert self.operatingSystemTagAdded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemTagAdded.set_target_from_component(source) == True
        assert self.operatingSystemTagAdded.targetId == 55
        assert self.operatingSystemTagAdded.targetClassUuid == source.uuid
        assert self.operatingSystemTagAdded.targetClassName == source.className
        assert self.operatingSystemTagAdded.targetClassId == 12
        assert self.operatingSystemTagAdded.targetClassCode == 0x120
        assert self.operatingSystemTagAdded.targetComponentName == source.componentName
        assert self.operatingSystemTagAdded.targetComponentType == source.componentType
        assert self.operatingSystemTagAdded.targetSystemId == source.systemId
        assert self.operatingSystemTagAdded.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagAdded.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagAdded.set_target_from_component(badSource) == False
        assert self.operatingSystemTagAdded.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagAdded.set_target_from_component(source) == False

        self.operatingSystemTagAdded.lock()
        assert self.operatingSystemTagAdded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemTagAdded.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.operatingSystemTagAdded.targetTag == "home"
        assert self.operatingSystemTagAdded.tagAction == "removed"
        assert self.operatingSystemTagAdded.targetOperatingSystemRelease == "12"
        assert self.operatingSystemTagAdded.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemTagAdded.targetComponentName == "new component"
        assert self.operatingSystemTagAdded.targetComponentType == "soundCard"
        assert self.operatingSystemTagAdded.targetSystemId == 8
        assert self.operatingSystemTagAdded.targetId == 43
        assert self.operatingSystemTagAdded.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemTagAdded.targetClassName == "NewTarget"
        assert self.operatingSystemTagAdded.targetClassId == 11
        assert self.operatingSystemTagAdded.targetClassCode == 257
        assert self.operatingSystemTagAdded.description == "updated"

        assert self.operatingSystemTagAdded.update({"unknownKey": 1}) == False
        assert self.operatingSystemTagAdded.update("not_a_dict") == False
        assert self.operatingSystemTagAdded.update({"readOnly": True}) == True
        assert self.operatingSystemTagAdded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemTagAdded.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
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
        assert data["checksum"] == self.operatingSystemTagAdded.checksum
        assert "checksum" not in self.operatingSystemTagAdded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemTagAdded(readOnly=False)
        assert target.from_dict(self.operatingSystemTagAdded.to_dict()) == True
        assert target == self.operatingSystemTagAdded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemTagAdded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemTagAdded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemTagAdded)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.operatingSystemTagAdded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemTagAdded.uuid == "restored-uuid"
        assert self.operatingSystemTagAdded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemTagAdded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemTagAdded.checksum
        assert self.operatingSystemTagAdded.restore_identity({}) == False
        assert self.operatingSystemTagAdded.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemTagAdded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemTagAdded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemTagAdded.clone()
            assert clone.uuid != self.operatingSystemTagAdded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemTagAdded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemTagAdded = self.build_operatingSystemTagAdded(readOnly=True)
        assert lockedOperatingSystemTagAdded.unlock() == True
        assert lockedOperatingSystemTagAdded.instanceVersion == 2
        assert lockedOperatingSystemTagAdded.unlock() == False
        assert lockedOperatingSystemTagAdded.instanceVersion == 2
