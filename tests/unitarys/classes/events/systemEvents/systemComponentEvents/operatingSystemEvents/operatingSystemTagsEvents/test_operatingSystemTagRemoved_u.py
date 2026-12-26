"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagRemoved import *

class Test_operatingSystemTagRemoved_u(unittest.TestCase):
    """
        testing class of the OperatingSystemTagRemoved

            attribute:
                operatingSystemTagRemoved: class to test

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

    def build_operatingSystemTagRemoved(self, readOnly: bool = False):
        return OperatingSystemTagRemoved(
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
            eventType="operatingSystemTagRemoved",
            event="operating system tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagRemoved",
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
            self.operatingSystemTagRemoved = self.build_operatingSystemTagRemoved()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemTagRemoved, OperatingSystemTagRemoved)
        assert isinstance(self.operatingSystemTagRemoved, OperatingSystemTagsEvent)
        assert isinstance(self.operatingSystemTagRemoved, OperatingSystemEvent)
        assert isinstance(self.operatingSystemTagRemoved, SystemComponentTagRemoved)
        assert isinstance(self.operatingSystemTagRemoved, SystemComponentTagsEvent)
        assert isinstance(self.operatingSystemTagRemoved, SystemComponentEvent)
        assert isinstance(self.operatingSystemTagRemoved, ClassTagsEvent)
        assert isinstance(self.operatingSystemTagRemoved, ClassEvent)
        assert isinstance(self.operatingSystemTagRemoved, Event)
        assert isinstance(self.operatingSystemTagRemoved, MainClass)
        assert isinstance(self.operatingSystemTagRemoved, Exception)

        assert self.operatingSystemTagRemoved.id == 1
        assert self.operatingSystemTagRemoved.targetTag == "office"
        assert self.operatingSystemTagRemoved.tagAction == "added"
        assert self.operatingSystemTagRemoved.targetOperatingSystemRelease == "11"
        assert self.operatingSystemTagRemoved.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemTagRemoved.targetComponentName == "test component"
        assert self.operatingSystemTagRemoved.targetComponentType == "graphicCard"
        assert self.operatingSystemTagRemoved.targetSystemId == 7
        assert self.operatingSystemTagRemoved.targetId == 42
        assert self.operatingSystemTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemTagRemoved.targetClassName == "TestTarget"
        assert self.operatingSystemTagRemoved.targetClassId == 10
        assert self.operatingSystemTagRemoved.targetClassCode == 256
        assert self.operatingSystemTagRemoved.eventType == "operatingSystemTagRemoved"
        assert self.operatingSystemTagRemoved.event == "operating system tag removed"
        assert self.operatingSystemTagRemoved.classType == "OperatingSystemTagRemoved"
        assert self.operatingSystemTagRemoved.className == "OperatingSystemTagRemoved"
        assert self.operatingSystemTagRemoved.isConform == True

    def test_creation(self):
        defaultOperatingSystemTagRemoved = OperatingSystemTagRemoved()
        assert defaultOperatingSystemTagRemoved.id == 0
        assert defaultOperatingSystemTagRemoved.readOnly == True
        assert defaultOperatingSystemTagRemoved.targetTag == ""
        assert defaultOperatingSystemTagRemoved.tagAction == "removed"
        assert defaultOperatingSystemTagRemoved.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemTagRemoved.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemTagRemoved.targetComponentName == ""
        assert defaultOperatingSystemTagRemoved.targetComponentType == ""
        assert defaultOperatingSystemTagRemoved.targetSystemId == 0
        assert defaultOperatingSystemTagRemoved.targetId == 0
        assert defaultOperatingSystemTagRemoved.targetClassUuid == ""
        assert defaultOperatingSystemTagRemoved.targetClassName == ""
        assert defaultOperatingSystemTagRemoved.targetClassId == 0
        assert defaultOperatingSystemTagRemoved.targetClassCode == 0
        assert defaultOperatingSystemTagRemoved.eventType == "operatingSystemTagsEvent"
        assert defaultOperatingSystemTagRemoved.event == "operating system tag removed"
        assert defaultOperatingSystemTagRemoved.eventCode == 0
        assert defaultOperatingSystemTagRemoved.eventLevel == 0
        assert defaultOperatingSystemTagRemoved.classType == "OperatingSystemTagRemoved"
        assert defaultOperatingSystemTagRemoved.className == "OperatingSystemTagRemoved"
        assert defaultOperatingSystemTagRemoved.isConform == True

        with self.assertRaises(OperatingSystemTagRemoved):
            raise defaultOperatingSystemTagRemoved
        with self.assertRaises(OperatingSystemTagsEvent):
            raise defaultOperatingSystemTagRemoved
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemTagRemoved
        with self.assertRaises(SystemComponentTagRemoved):
            raise defaultOperatingSystemTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultOperatingSystemTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise defaultOperatingSystemTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemTagRemoved
        with self.assertRaises(Event):
            raise defaultOperatingSystemTagRemoved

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
                OperatingSystemTagRemoved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemTagRemoved.to_dict()
        createdOperatingSystemTagRemoved = OperatingSystemTagRemoved.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemTagRemoved, OperatingSystemTagRemoved)
        assert createdOperatingSystemTagRemoved == self.operatingSystemTagRemoved
        assert createdOperatingSystemTagRemoved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemTagRemoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagRemoved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemTagRemoved = OperatingSystemTagRemoved.__init_from_json__(self.operatingSystemTagRemoved.to_json())
        assert isinstance(createdOperatingSystemTagRemoved, OperatingSystemTagRemoved)
        assert createdOperatingSystemTagRemoved == self.operatingSystemTagRemoved

        with self.assertRaises(TypeError):
            OperatingSystemTagRemoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagRemoved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemTagRemoved = OperatingSystemTagRemoved.__init_from_bytes__(self.operatingSystemTagRemoved.to_bytes())
        assert isinstance(createdOperatingSystemTagRemoved, OperatingSystemTagRemoved)
        assert createdOperatingSystemTagRemoved == self.operatingSystemTagRemoved

        with self.assertRaises(TypeError):
            OperatingSystemTagRemoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagRemoved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemTagRemoved, attributeName, newValue)
            assert getattr(self.operatingSystemTagRemoved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemTagRemoved, attributeName, badValue)
            assert getattr(self.operatingSystemTagRemoved, attributeName) == newValue

            self.operatingSystemTagRemoved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemTagRemoved, attributeName, newValue)
            self.operatingSystemTagRemoved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemTagRemoved.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemTagRemoved, attributeName)
            setattr(self.operatingSystemTagRemoved, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemTagRemoved, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemTagRemoved.check_attributes_conformity() == False
            assert self.operatingSystemTagRemoved.isConform == False
            assert str(self.operatingSystemTagRemoved) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemTagRemoved, f"_{attributeName}", value)
            assert getattr(self.operatingSystemTagRemoved, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemTagRemoved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemTagRemoved.set_target_from_instance(source) == True
        assert self.operatingSystemTagRemoved.targetId == 55
        assert self.operatingSystemTagRemoved.targetClassUuid == source.uuid
        assert self.operatingSystemTagRemoved.targetClassName == source.className
        assert self.operatingSystemTagRemoved.targetClassId == 12
        assert self.operatingSystemTagRemoved.targetClassCode == 0x120
        assert self.operatingSystemTagRemoved.targetComponentName == source.componentName
        assert self.operatingSystemTagRemoved.targetComponentType == source.componentType
        assert self.operatingSystemTagRemoved.targetSystemId == source.systemId
        assert self.operatingSystemTagRemoved.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagRemoved.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagRemoved.set_target_from_instance(badSource) == False
        assert self.operatingSystemTagRemoved.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagRemoved.set_target_from_instance(source) == False

        self.operatingSystemTagRemoved.lock()
        assert self.operatingSystemTagRemoved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemTagRemoved.set_target_from_component(source) == True
        assert self.operatingSystemTagRemoved.targetId == 55
        assert self.operatingSystemTagRemoved.targetClassUuid == source.uuid
        assert self.operatingSystemTagRemoved.targetClassName == source.className
        assert self.operatingSystemTagRemoved.targetClassId == 12
        assert self.operatingSystemTagRemoved.targetClassCode == 0x120
        assert self.operatingSystemTagRemoved.targetComponentName == source.componentName
        assert self.operatingSystemTagRemoved.targetComponentType == source.componentType
        assert self.operatingSystemTagRemoved.targetSystemId == source.systemId
        assert self.operatingSystemTagRemoved.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagRemoved.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagRemoved.set_target_from_component(badSource) == False
        assert self.operatingSystemTagRemoved.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagRemoved.set_target_from_component(source) == False

        self.operatingSystemTagRemoved.lock()
        assert self.operatingSystemTagRemoved.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemTagRemoved.update({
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
        assert self.operatingSystemTagRemoved.targetTag == "home"
        assert self.operatingSystemTagRemoved.tagAction == "removed"
        assert self.operatingSystemTagRemoved.targetOperatingSystemRelease == "12"
        assert self.operatingSystemTagRemoved.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemTagRemoved.targetComponentName == "new component"
        assert self.operatingSystemTagRemoved.targetComponentType == "soundCard"
        assert self.operatingSystemTagRemoved.targetSystemId == 8
        assert self.operatingSystemTagRemoved.targetId == 43
        assert self.operatingSystemTagRemoved.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemTagRemoved.targetClassName == "NewTarget"
        assert self.operatingSystemTagRemoved.targetClassId == 11
        assert self.operatingSystemTagRemoved.targetClassCode == 257
        assert self.operatingSystemTagRemoved.description == "updated"

        assert self.operatingSystemTagRemoved.update({"unknownKey": 1}) == False
        assert self.operatingSystemTagRemoved.update("not_a_dict") == False
        assert self.operatingSystemTagRemoved.update({"readOnly": True}) == True
        assert self.operatingSystemTagRemoved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemTagRemoved.to_dict()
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
        assert data["checksum"] == self.operatingSystemTagRemoved.checksum
        assert "checksum" not in self.operatingSystemTagRemoved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemTagRemoved(readOnly=False)
        assert target.from_dict(self.operatingSystemTagRemoved.to_dict()) == True
        assert target == self.operatingSystemTagRemoved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemTagRemoved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemTagRemoved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemTagRemoved)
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
        assert self.operatingSystemTagRemoved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemTagRemoved.uuid == "restored-uuid"
        assert self.operatingSystemTagRemoved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemTagRemoved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemTagRemoved.checksum
        assert self.operatingSystemTagRemoved.restore_identity({}) == False
        assert self.operatingSystemTagRemoved.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemTagRemoved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemTagRemoved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemTagRemoved.clone()
            assert clone.uuid != self.operatingSystemTagRemoved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemTagRemoved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemTagRemoved = self.build_operatingSystemTagRemoved(readOnly=True)
        assert lockedOperatingSystemTagRemoved.unlock() == True
        assert lockedOperatingSystemTagRemoved.instanceVersion == 2
        assert lockedOperatingSystemTagRemoved.unlock() == False
        assert lockedOperatingSystemTagRemoved.instanceVersion == 2
