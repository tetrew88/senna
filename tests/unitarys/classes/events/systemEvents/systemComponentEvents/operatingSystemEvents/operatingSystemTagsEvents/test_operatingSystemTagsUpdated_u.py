"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsUpdated import *

class Test_operatingSystemTagsUpdated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemTagsUpdated

            attribute:
                operatingSystemTagsUpdated: class to test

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

    def build_operatingSystemTagsUpdated(self, readOnly: bool = False):
        return OperatingSystemTagsUpdated(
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
            eventType="operatingSystemTagsUpdated",
            event="operating system tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagsUpdated",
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
            self.operatingSystemTagsUpdated = self.build_operatingSystemTagsUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemTagsUpdated, OperatingSystemTagsUpdated)
        assert isinstance(self.operatingSystemTagsUpdated, OperatingSystemTagsEvent)
        assert isinstance(self.operatingSystemTagsUpdated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemTagsUpdated, SystemComponentTagsUpdated)
        assert isinstance(self.operatingSystemTagsUpdated, SystemComponentTagsEvent)
        assert isinstance(self.operatingSystemTagsUpdated, SystemComponentEvent)
        assert isinstance(self.operatingSystemTagsUpdated, ClassTagsEvent)
        assert isinstance(self.operatingSystemTagsUpdated, ClassEvent)
        assert isinstance(self.operatingSystemTagsUpdated, Event)
        assert isinstance(self.operatingSystemTagsUpdated, MainClass)
        assert isinstance(self.operatingSystemTagsUpdated, Exception)

        assert self.operatingSystemTagsUpdated.id == 1
        assert self.operatingSystemTagsUpdated.targetTag == "office"
        assert self.operatingSystemTagsUpdated.tagAction == "added"
        assert self.operatingSystemTagsUpdated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemTagsUpdated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemTagsUpdated.targetComponentName == "test component"
        assert self.operatingSystemTagsUpdated.targetComponentType == "graphicCard"
        assert self.operatingSystemTagsUpdated.targetSystemId == 7
        assert self.operatingSystemTagsUpdated.targetId == 42
        assert self.operatingSystemTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemTagsUpdated.targetClassName == "TestTarget"
        assert self.operatingSystemTagsUpdated.targetClassId == 10
        assert self.operatingSystemTagsUpdated.targetClassCode == 256
        assert self.operatingSystemTagsUpdated.eventType == "operatingSystemTagsUpdated"
        assert self.operatingSystemTagsUpdated.event == "operating system tags updated"
        assert self.operatingSystemTagsUpdated.classType == "OperatingSystemTagsUpdated"
        assert self.operatingSystemTagsUpdated.className == "OperatingSystemTagsUpdated"
        assert self.operatingSystemTagsUpdated.isConform == True

    def test_creation(self):
        defaultOperatingSystemTagsUpdated = OperatingSystemTagsUpdated()
        assert defaultOperatingSystemTagsUpdated.id == 0
        assert defaultOperatingSystemTagsUpdated.readOnly == True
        assert defaultOperatingSystemTagsUpdated.targetTag == ""
        assert defaultOperatingSystemTagsUpdated.tagAction == "updated"
        assert defaultOperatingSystemTagsUpdated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemTagsUpdated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemTagsUpdated.targetComponentName == ""
        assert defaultOperatingSystemTagsUpdated.targetComponentType == ""
        assert defaultOperatingSystemTagsUpdated.targetSystemId == 0
        assert defaultOperatingSystemTagsUpdated.targetId == 0
        assert defaultOperatingSystemTagsUpdated.targetClassUuid == ""
        assert defaultOperatingSystemTagsUpdated.targetClassName == ""
        assert defaultOperatingSystemTagsUpdated.targetClassId == 0
        assert defaultOperatingSystemTagsUpdated.targetClassCode == 0
        assert defaultOperatingSystemTagsUpdated.eventType == "operatingSystemTagsEvent"
        assert defaultOperatingSystemTagsUpdated.event == "operating system tags updated"
        assert defaultOperatingSystemTagsUpdated.eventCode == 0
        assert defaultOperatingSystemTagsUpdated.eventLevel == 0
        assert defaultOperatingSystemTagsUpdated.classType == "OperatingSystemTagsUpdated"
        assert defaultOperatingSystemTagsUpdated.className == "OperatingSystemTagsUpdated"
        assert defaultOperatingSystemTagsUpdated.isConform == True

        with self.assertRaises(OperatingSystemTagsUpdated):
            raise defaultOperatingSystemTagsUpdated
        with self.assertRaises(OperatingSystemTagsEvent):
            raise defaultOperatingSystemTagsUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemTagsUpdated
        with self.assertRaises(SystemComponentTagsUpdated):
            raise defaultOperatingSystemTagsUpdated
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultOperatingSystemTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise defaultOperatingSystemTagsUpdated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemTagsUpdated
        with self.assertRaises(Event):
            raise defaultOperatingSystemTagsUpdated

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
                OperatingSystemTagsUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemTagsUpdated.to_dict()
        createdOperatingSystemTagsUpdated = OperatingSystemTagsUpdated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemTagsUpdated, OperatingSystemTagsUpdated)
        assert createdOperatingSystemTagsUpdated == self.operatingSystemTagsUpdated
        assert createdOperatingSystemTagsUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemTagsUpdated = OperatingSystemTagsUpdated.__init_from_json__(self.operatingSystemTagsUpdated.to_json())
        assert isinstance(createdOperatingSystemTagsUpdated, OperatingSystemTagsUpdated)
        assert createdOperatingSystemTagsUpdated == self.operatingSystemTagsUpdated

        with self.assertRaises(TypeError):
            OperatingSystemTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemTagsUpdated = OperatingSystemTagsUpdated.__init_from_bytes__(self.operatingSystemTagsUpdated.to_bytes())
        assert isinstance(createdOperatingSystemTagsUpdated, OperatingSystemTagsUpdated)
        assert createdOperatingSystemTagsUpdated == self.operatingSystemTagsUpdated

        with self.assertRaises(TypeError):
            OperatingSystemTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemTagsUpdated, attributeName, newValue)
            assert getattr(self.operatingSystemTagsUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemTagsUpdated, attributeName, badValue)
            assert getattr(self.operatingSystemTagsUpdated, attributeName) == newValue

            self.operatingSystemTagsUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemTagsUpdated, attributeName, newValue)
            self.operatingSystemTagsUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemTagsUpdated.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemTagsUpdated, attributeName)
            setattr(self.operatingSystemTagsUpdated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemTagsUpdated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemTagsUpdated.check_attributes_conformity() == False
            assert self.operatingSystemTagsUpdated.isConform == False
            assert str(self.operatingSystemTagsUpdated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemTagsUpdated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemTagsUpdated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemTagsUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemTagsUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemTagsUpdated.targetId == 55
        assert self.operatingSystemTagsUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemTagsUpdated.targetClassName == source.className
        assert self.operatingSystemTagsUpdated.targetClassId == 12
        assert self.operatingSystemTagsUpdated.targetClassCode == 0x120
        assert self.operatingSystemTagsUpdated.targetComponentName == source.componentName
        assert self.operatingSystemTagsUpdated.targetComponentType == source.componentType
        assert self.operatingSystemTagsUpdated.targetSystemId == source.systemId
        assert self.operatingSystemTagsUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagsUpdated.set_target_from_instance(badSource) == False
        assert self.operatingSystemTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagsUpdated.set_target_from_instance(source) == False

        self.operatingSystemTagsUpdated.lock()
        assert self.operatingSystemTagsUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemTagsUpdated.set_target_from_component(source) == True
        assert self.operatingSystemTagsUpdated.targetId == 55
        assert self.operatingSystemTagsUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemTagsUpdated.targetClassName == source.className
        assert self.operatingSystemTagsUpdated.targetClassId == 12
        assert self.operatingSystemTagsUpdated.targetClassCode == 0x120
        assert self.operatingSystemTagsUpdated.targetComponentName == source.componentName
        assert self.operatingSystemTagsUpdated.targetComponentType == source.componentType
        assert self.operatingSystemTagsUpdated.targetSystemId == source.systemId
        assert self.operatingSystemTagsUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagsUpdated.set_target_from_component(badSource) == False
        assert self.operatingSystemTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagsUpdated.set_target_from_component(source) == False

        self.operatingSystemTagsUpdated.lock()
        assert self.operatingSystemTagsUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemTagsUpdated.update({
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
        assert self.operatingSystemTagsUpdated.targetTag == "home"
        assert self.operatingSystemTagsUpdated.tagAction == "removed"
        assert self.operatingSystemTagsUpdated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemTagsUpdated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemTagsUpdated.targetComponentName == "new component"
        assert self.operatingSystemTagsUpdated.targetComponentType == "soundCard"
        assert self.operatingSystemTagsUpdated.targetSystemId == 8
        assert self.operatingSystemTagsUpdated.targetId == 43
        assert self.operatingSystemTagsUpdated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemTagsUpdated.targetClassName == "NewTarget"
        assert self.operatingSystemTagsUpdated.targetClassId == 11
        assert self.operatingSystemTagsUpdated.targetClassCode == 257
        assert self.operatingSystemTagsUpdated.description == "updated"

        assert self.operatingSystemTagsUpdated.update({"unknownKey": 1}) == False
        assert self.operatingSystemTagsUpdated.update("not_a_dict") == False
        assert self.operatingSystemTagsUpdated.update({"readOnly": True}) == True
        assert self.operatingSystemTagsUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemTagsUpdated.to_dict()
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
        assert data["checksum"] == self.operatingSystemTagsUpdated.checksum
        assert "checksum" not in self.operatingSystemTagsUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemTagsUpdated(readOnly=False)
        assert target.from_dict(self.operatingSystemTagsUpdated.to_dict()) == True
        assert target == self.operatingSystemTagsUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemTagsUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemTagsUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemTagsUpdated)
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
        assert self.operatingSystemTagsUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemTagsUpdated.uuid == "restored-uuid"
        assert self.operatingSystemTagsUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemTagsUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemTagsUpdated.checksum
        assert self.operatingSystemTagsUpdated.restore_identity({}) == False
        assert self.operatingSystemTagsUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemTagsUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemTagsUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemTagsUpdated.clone()
            assert clone.uuid != self.operatingSystemTagsUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemTagsUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemTagsUpdated = self.build_operatingSystemTagsUpdated(readOnly=True)
        assert lockedOperatingSystemTagsUpdated.unlock() == True
        assert lockedOperatingSystemTagsUpdated.instanceVersion == 2
        assert lockedOperatingSystemTagsUpdated.unlock() == False
        assert lockedOperatingSystemTagsUpdated.instanceVersion == 2
