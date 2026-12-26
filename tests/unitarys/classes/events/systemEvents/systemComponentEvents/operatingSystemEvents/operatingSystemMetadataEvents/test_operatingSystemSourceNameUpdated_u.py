"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemSourceNameUpdated import *

class Test_operatingSystemSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemSourceNameUpdated

            attribute:
                operatingSystemSourceNameUpdated: class to test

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

    def build_operatingSystemSourceNameUpdated(self, readOnly: bool = False):
        return OperatingSystemSourceNameUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="operatingSystemSourceNameUpdated",
            event="operating system source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSourceNameUpdated",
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
            self.operatingSystemSourceNameUpdated = self.build_operatingSystemSourceNameUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemSourceNameUpdated, OperatingSystemSourceNameUpdated)
        assert isinstance(self.operatingSystemSourceNameUpdated, OperatingSystemMetadataEvent)
        assert isinstance(self.operatingSystemSourceNameUpdated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemSourceNameUpdated, SystemComponentSourceNameUpdated)
        assert isinstance(self.operatingSystemSourceNameUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.operatingSystemSourceNameUpdated, SystemComponentEvent)
        assert isinstance(self.operatingSystemSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.operatingSystemSourceNameUpdated, ClassEvent)
        assert isinstance(self.operatingSystemSourceNameUpdated, Event)
        assert isinstance(self.operatingSystemSourceNameUpdated, MainClass)
        assert isinstance(self.operatingSystemSourceNameUpdated, Exception)

        assert self.operatingSystemSourceNameUpdated.id == 1
        assert self.operatingSystemSourceNameUpdated.modifiedKeys == ["description"]
        assert self.operatingSystemSourceNameUpdated.metadataField == "description"
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemSourceNameUpdated.targetComponentName == "test component"
        assert self.operatingSystemSourceNameUpdated.targetComponentType == "graphicCard"
        assert self.operatingSystemSourceNameUpdated.targetSystemId == 7
        assert self.operatingSystemSourceNameUpdated.targetId == 42
        assert self.operatingSystemSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemSourceNameUpdated.targetClassName == "TestTarget"
        assert self.operatingSystemSourceNameUpdated.targetClassId == 10
        assert self.operatingSystemSourceNameUpdated.targetClassCode == 256
        assert self.operatingSystemSourceNameUpdated.eventType == "operatingSystemSourceNameUpdated"
        assert self.operatingSystemSourceNameUpdated.event == "operating system source name updated"
        assert self.operatingSystemSourceNameUpdated.classType == "OperatingSystemSourceNameUpdated"
        assert self.operatingSystemSourceNameUpdated.className == "OperatingSystemSourceNameUpdated"
        assert self.operatingSystemSourceNameUpdated.isConform == True

    def test_creation(self):
        defaultOperatingSystemSourceNameUpdated = OperatingSystemSourceNameUpdated()
        assert defaultOperatingSystemSourceNameUpdated.id == 0
        assert defaultOperatingSystemSourceNameUpdated.readOnly == True
        assert defaultOperatingSystemSourceNameUpdated.modifiedKeys == []
        assert defaultOperatingSystemSourceNameUpdated.metadataField == "sourceName"
        assert defaultOperatingSystemSourceNameUpdated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemSourceNameUpdated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemSourceNameUpdated.targetComponentName == ""
        assert defaultOperatingSystemSourceNameUpdated.targetComponentType == ""
        assert defaultOperatingSystemSourceNameUpdated.targetSystemId == 0
        assert defaultOperatingSystemSourceNameUpdated.targetId == 0
        assert defaultOperatingSystemSourceNameUpdated.targetClassUuid == ""
        assert defaultOperatingSystemSourceNameUpdated.targetClassName == ""
        assert defaultOperatingSystemSourceNameUpdated.targetClassId == 0
        assert defaultOperatingSystemSourceNameUpdated.targetClassCode == 0
        assert defaultOperatingSystemSourceNameUpdated.eventType == "operatingSystemMetadataEvent"
        assert defaultOperatingSystemSourceNameUpdated.event == "operating system source name updated"
        assert defaultOperatingSystemSourceNameUpdated.eventCode == 0
        assert defaultOperatingSystemSourceNameUpdated.eventLevel == 0
        assert defaultOperatingSystemSourceNameUpdated.classType == "OperatingSystemSourceNameUpdated"
        assert defaultOperatingSystemSourceNameUpdated.className == "OperatingSystemSourceNameUpdated"
        assert defaultOperatingSystemSourceNameUpdated.isConform == True

        with self.assertRaises(OperatingSystemSourceNameUpdated):
            raise defaultOperatingSystemSourceNameUpdated
        with self.assertRaises(OperatingSystemMetadataEvent):
            raise defaultOperatingSystemSourceNameUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemSourceNameUpdated
        with self.assertRaises(SystemComponentSourceNameUpdated):
            raise defaultOperatingSystemSourceNameUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultOperatingSystemSourceNameUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultOperatingSystemSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemSourceNameUpdated
        with self.assertRaises(Event):
            raise defaultOperatingSystemSourceNameUpdated

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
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
                OperatingSystemSourceNameUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemSourceNameUpdated.to_dict()
        createdOperatingSystemSourceNameUpdated = OperatingSystemSourceNameUpdated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemSourceNameUpdated, OperatingSystemSourceNameUpdated)
        assert createdOperatingSystemSourceNameUpdated == self.operatingSystemSourceNameUpdated
        assert createdOperatingSystemSourceNameUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSourceNameUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemSourceNameUpdated = OperatingSystemSourceNameUpdated.__init_from_json__(self.operatingSystemSourceNameUpdated.to_json())
        assert isinstance(createdOperatingSystemSourceNameUpdated, OperatingSystemSourceNameUpdated)
        assert createdOperatingSystemSourceNameUpdated == self.operatingSystemSourceNameUpdated

        with self.assertRaises(TypeError):
            OperatingSystemSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSourceNameUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemSourceNameUpdated = OperatingSystemSourceNameUpdated.__init_from_bytes__(self.operatingSystemSourceNameUpdated.to_bytes())
        assert isinstance(createdOperatingSystemSourceNameUpdated, OperatingSystemSourceNameUpdated)
        assert createdOperatingSystemSourceNameUpdated == self.operatingSystemSourceNameUpdated

        with self.assertRaises(TypeError):
            OperatingSystemSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSourceNameUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("modifiedKeys", ["tags"], "bad_list"),
            ("metadataField", "tags", 123),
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
            setattr(self.operatingSystemSourceNameUpdated, attributeName, newValue)
            assert getattr(self.operatingSystemSourceNameUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemSourceNameUpdated, attributeName, badValue)
            assert getattr(self.operatingSystemSourceNameUpdated, attributeName) == newValue

            self.operatingSystemSourceNameUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemSourceNameUpdated, attributeName, newValue)
            self.operatingSystemSourceNameUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemSourceNameUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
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
            value = getattr(self.operatingSystemSourceNameUpdated, attributeName)
            setattr(self.operatingSystemSourceNameUpdated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemSourceNameUpdated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemSourceNameUpdated.check_attributes_conformity() == False
            assert self.operatingSystemSourceNameUpdated.isConform == False
            assert str(self.operatingSystemSourceNameUpdated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemSourceNameUpdated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemSourceNameUpdated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemSourceNameUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemSourceNameUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemSourceNameUpdated.targetId == 55
        assert self.operatingSystemSourceNameUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemSourceNameUpdated.targetClassName == source.className
        assert self.operatingSystemSourceNameUpdated.targetClassId == 12
        assert self.operatingSystemSourceNameUpdated.targetClassCode == 0x120
        assert self.operatingSystemSourceNameUpdated.targetComponentName == source.componentName
        assert self.operatingSystemSourceNameUpdated.targetComponentType == source.componentType
        assert self.operatingSystemSourceNameUpdated.targetSystemId == source.systemId
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSourceNameUpdated.set_target_from_instance(badSource) == False
        assert self.operatingSystemSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSourceNameUpdated.set_target_from_instance(source) == False

        self.operatingSystemSourceNameUpdated.lock()
        assert self.operatingSystemSourceNameUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemSourceNameUpdated.set_target_from_component(source) == True
        assert self.operatingSystemSourceNameUpdated.targetId == 55
        assert self.operatingSystemSourceNameUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemSourceNameUpdated.targetClassName == source.className
        assert self.operatingSystemSourceNameUpdated.targetClassId == 12
        assert self.operatingSystemSourceNameUpdated.targetClassCode == 0x120
        assert self.operatingSystemSourceNameUpdated.targetComponentName == source.componentName
        assert self.operatingSystemSourceNameUpdated.targetComponentType == source.componentType
        assert self.operatingSystemSourceNameUpdated.targetSystemId == source.systemId
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSourceNameUpdated.set_target_from_component(badSource) == False
        assert self.operatingSystemSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSourceNameUpdated.set_target_from_component(source) == False

        self.operatingSystemSourceNameUpdated.lock()
        assert self.operatingSystemSourceNameUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemSourceNameUpdated.update({
            "modifiedKeys": ["tags"],
            "metadataField": "tags",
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
        assert self.operatingSystemSourceNameUpdated.modifiedKeys == ["tags"]
        assert self.operatingSystemSourceNameUpdated.metadataField == "tags"
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemSourceNameUpdated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemSourceNameUpdated.targetComponentName == "new component"
        assert self.operatingSystemSourceNameUpdated.targetComponentType == "soundCard"
        assert self.operatingSystemSourceNameUpdated.targetSystemId == 8
        assert self.operatingSystemSourceNameUpdated.targetId == 43
        assert self.operatingSystemSourceNameUpdated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemSourceNameUpdated.targetClassName == "NewTarget"
        assert self.operatingSystemSourceNameUpdated.targetClassId == 11
        assert self.operatingSystemSourceNameUpdated.targetClassCode == 257
        assert self.operatingSystemSourceNameUpdated.description == "updated"

        assert self.operatingSystemSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.operatingSystemSourceNameUpdated.update("not_a_dict") == False
        assert self.operatingSystemSourceNameUpdated.update({"readOnly": True}) == True
        assert self.operatingSystemSourceNameUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemSourceNameUpdated.to_dict()
        assert data["modifiedKeys"] == ["description"]
        assert data["metadataField"] == "description"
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
        assert data["checksum"] == self.operatingSystemSourceNameUpdated.checksum
        assert "checksum" not in self.operatingSystemSourceNameUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemSourceNameUpdated(readOnly=False)
        assert target.from_dict(self.operatingSystemSourceNameUpdated.to_dict()) == True
        assert target == self.operatingSystemSourceNameUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemSourceNameUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemSourceNameUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemSourceNameUpdated)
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
        assert self.operatingSystemSourceNameUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemSourceNameUpdated.uuid == "restored-uuid"
        assert self.operatingSystemSourceNameUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemSourceNameUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemSourceNameUpdated.checksum
        assert self.operatingSystemSourceNameUpdated.restore_identity({}) == False
        assert self.operatingSystemSourceNameUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemSourceNameUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemSourceNameUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemSourceNameUpdated.clone()
            assert clone.uuid != self.operatingSystemSourceNameUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemSourceNameUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemSourceNameUpdated = self.build_operatingSystemSourceNameUpdated(readOnly=True)
        assert lockedOperatingSystemSourceNameUpdated.unlock() == True
        assert lockedOperatingSystemSourceNameUpdated.instanceVersion == 2
        assert lockedOperatingSystemSourceNameUpdated.unlock() == False
        assert lockedOperatingSystemSourceNameUpdated.instanceVersion == 2
