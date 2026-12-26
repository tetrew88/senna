"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerialized import *

class Test_operatingSystemSerialized_u(unittest.TestCase):
    """
        testing class of the OperatingSystemSerialized

            attribute:
                operatingSystemSerialized: class to test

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

    def build_operatingSystemSerialized(self, readOnly: bool = False):
        return OperatingSystemSerialized(
            id=1,
            serializationFormat="json",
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
            eventType="operatingSystemSerialized",
            event="operating system serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSerialized",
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
            self.operatingSystemSerialized = self.build_operatingSystemSerialized()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemSerialized, OperatingSystemSerialized)
        assert isinstance(self.operatingSystemSerialized, OperatingSystemSerializationEvent)
        assert isinstance(self.operatingSystemSerialized, OperatingSystemEvent)
        assert isinstance(self.operatingSystemSerialized, SystemComponentSerialized)
        assert isinstance(self.operatingSystemSerialized, SystemComponentSerializationEvent)
        assert isinstance(self.operatingSystemSerialized, SystemComponentEvent)
        assert isinstance(self.operatingSystemSerialized, ClassSerializationEvent)
        assert isinstance(self.operatingSystemSerialized, ClassEvent)
        assert isinstance(self.operatingSystemSerialized, Event)
        assert isinstance(self.operatingSystemSerialized, MainClass)
        assert isinstance(self.operatingSystemSerialized, Exception)

        assert self.operatingSystemSerialized.id == 1
        assert self.operatingSystemSerialized.serializationFormat == "json"
        assert self.operatingSystemSerialized.targetOperatingSystemRelease == "11"
        assert self.operatingSystemSerialized.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemSerialized.targetComponentName == "test component"
        assert self.operatingSystemSerialized.targetComponentType == "graphicCard"
        assert self.operatingSystemSerialized.targetSystemId == 7
        assert self.operatingSystemSerialized.targetId == 42
        assert self.operatingSystemSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemSerialized.targetClassName == "TestTarget"
        assert self.operatingSystemSerialized.targetClassId == 10
        assert self.operatingSystemSerialized.targetClassCode == 256
        assert self.operatingSystemSerialized.eventType == "operatingSystemSerialized"
        assert self.operatingSystemSerialized.event == "operating system serialized"
        assert self.operatingSystemSerialized.classType == "OperatingSystemSerialized"
        assert self.operatingSystemSerialized.className == "OperatingSystemSerialized"
        assert self.operatingSystemSerialized.isConform == True

    def test_creation(self):
        defaultOperatingSystemSerialized = OperatingSystemSerialized()
        assert defaultOperatingSystemSerialized.id == 0
        assert defaultOperatingSystemSerialized.readOnly == True
        assert defaultOperatingSystemSerialized.serializationFormat == "json"
        assert defaultOperatingSystemSerialized.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemSerialized.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemSerialized.targetComponentName == ""
        assert defaultOperatingSystemSerialized.targetComponentType == ""
        assert defaultOperatingSystemSerialized.targetSystemId == 0
        assert defaultOperatingSystemSerialized.targetId == 0
        assert defaultOperatingSystemSerialized.targetClassUuid == ""
        assert defaultOperatingSystemSerialized.targetClassName == ""
        assert defaultOperatingSystemSerialized.targetClassId == 0
        assert defaultOperatingSystemSerialized.targetClassCode == 0
        assert defaultOperatingSystemSerialized.eventType == "operatingSystemSerializationEvent"
        assert defaultOperatingSystemSerialized.event == "operating system serialized"
        assert defaultOperatingSystemSerialized.eventCode == 0
        assert defaultOperatingSystemSerialized.eventLevel == 0
        assert defaultOperatingSystemSerialized.classType == "OperatingSystemSerialized"
        assert defaultOperatingSystemSerialized.className == "OperatingSystemSerialized"
        assert defaultOperatingSystemSerialized.isConform == True

        with self.assertRaises(OperatingSystemSerialized):
            raise defaultOperatingSystemSerialized
        with self.assertRaises(OperatingSystemSerializationEvent):
            raise defaultOperatingSystemSerialized
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemSerialized
        with self.assertRaises(SystemComponentSerialized):
            raise defaultOperatingSystemSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultOperatingSystemSerialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultOperatingSystemSerialized
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemSerialized
        with self.assertRaises(Event):
            raise defaultOperatingSystemSerialized

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                OperatingSystemSerialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemSerialized.to_dict()
        createdOperatingSystemSerialized = OperatingSystemSerialized.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemSerialized, OperatingSystemSerialized)
        assert createdOperatingSystemSerialized == self.operatingSystemSerialized
        assert createdOperatingSystemSerialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemSerialized = OperatingSystemSerialized.__init_from_json__(self.operatingSystemSerialized.to_json())
        assert isinstance(createdOperatingSystemSerialized, OperatingSystemSerialized)
        assert createdOperatingSystemSerialized == self.operatingSystemSerialized

        with self.assertRaises(TypeError):
            OperatingSystemSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemSerialized = OperatingSystemSerialized.__init_from_bytes__(self.operatingSystemSerialized.to_bytes())
        assert isinstance(createdOperatingSystemSerialized, OperatingSystemSerialized)
        assert createdOperatingSystemSerialized == self.operatingSystemSerialized

        with self.assertRaises(TypeError):
            OperatingSystemSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.operatingSystemSerialized, attributeName, newValue)
            assert getattr(self.operatingSystemSerialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemSerialized, attributeName, badValue)
            assert getattr(self.operatingSystemSerialized, attributeName) == newValue

            self.operatingSystemSerialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemSerialized, attributeName, newValue)
            self.operatingSystemSerialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemSerialized.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.operatingSystemSerialized, attributeName)
            setattr(self.operatingSystemSerialized, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemSerialized, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemSerialized.check_attributes_conformity() == False
            assert self.operatingSystemSerialized.isConform == False
            assert str(self.operatingSystemSerialized) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemSerialized, f"_{attributeName}", value)
            assert getattr(self.operatingSystemSerialized, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemSerialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemSerialized.set_target_from_instance(source) == True
        assert self.operatingSystemSerialized.targetId == 55
        assert self.operatingSystemSerialized.targetClassUuid == source.uuid
        assert self.operatingSystemSerialized.targetClassName == source.className
        assert self.operatingSystemSerialized.targetClassId == 12
        assert self.operatingSystemSerialized.targetClassCode == 0x120
        assert self.operatingSystemSerialized.targetComponentName == source.componentName
        assert self.operatingSystemSerialized.targetComponentType == source.componentType
        assert self.operatingSystemSerialized.targetSystemId == source.systemId
        assert self.operatingSystemSerialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSerialized.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSerialized.set_target_from_instance(badSource) == False
        assert self.operatingSystemSerialized.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSerialized.set_target_from_instance(source) == False

        self.operatingSystemSerialized.lock()
        assert self.operatingSystemSerialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemSerialized.set_target_from_component(source) == True
        assert self.operatingSystemSerialized.targetId == 55
        assert self.operatingSystemSerialized.targetClassUuid == source.uuid
        assert self.operatingSystemSerialized.targetClassName == source.className
        assert self.operatingSystemSerialized.targetClassId == 12
        assert self.operatingSystemSerialized.targetClassCode == 0x120
        assert self.operatingSystemSerialized.targetComponentName == source.componentName
        assert self.operatingSystemSerialized.targetComponentType == source.componentType
        assert self.operatingSystemSerialized.targetSystemId == source.systemId
        assert self.operatingSystemSerialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSerialized.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSerialized.set_target_from_component(badSource) == False
        assert self.operatingSystemSerialized.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSerialized.set_target_from_component(source) == False

        self.operatingSystemSerialized.lock()
        assert self.operatingSystemSerialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemSerialized.update({
            "serializationFormat": "bytes",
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
        assert self.operatingSystemSerialized.serializationFormat == "bytes"
        assert self.operatingSystemSerialized.targetOperatingSystemRelease == "12"
        assert self.operatingSystemSerialized.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemSerialized.targetComponentName == "new component"
        assert self.operatingSystemSerialized.targetComponentType == "soundCard"
        assert self.operatingSystemSerialized.targetSystemId == 8
        assert self.operatingSystemSerialized.targetId == 43
        assert self.operatingSystemSerialized.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemSerialized.targetClassName == "NewTarget"
        assert self.operatingSystemSerialized.targetClassId == 11
        assert self.operatingSystemSerialized.targetClassCode == 257
        assert self.operatingSystemSerialized.description == "updated"

        assert self.operatingSystemSerialized.update({"unknownKey": 1}) == False
        assert self.operatingSystemSerialized.update("not_a_dict") == False
        assert self.operatingSystemSerialized.update({"readOnly": True}) == True
        assert self.operatingSystemSerialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemSerialized.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.operatingSystemSerialized.checksum
        assert "checksum" not in self.operatingSystemSerialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemSerialized(readOnly=False)
        assert target.from_dict(self.operatingSystemSerialized.to_dict()) == True
        assert target == self.operatingSystemSerialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemSerialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemSerialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemSerialized)
        assert "serializationFormat: json" in text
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
        assert self.operatingSystemSerialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemSerialized.uuid == "restored-uuid"
        assert self.operatingSystemSerialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemSerialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemSerialized.checksum
        assert self.operatingSystemSerialized.restore_identity({}) == False
        assert self.operatingSystemSerialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemSerialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemSerialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemSerialized.clone()
            assert clone.uuid != self.operatingSystemSerialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemSerialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemSerialized = self.build_operatingSystemSerialized(readOnly=True)
        assert lockedOperatingSystemSerialized.unlock() == True
        assert lockedOperatingSystemSerialized.instanceVersion == 2
        assert lockedOperatingSystemSerialized.unlock() == False
        assert lockedOperatingSystemSerialized.instanceVersion == 2
