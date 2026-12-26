"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemNotConform import *

class Test_operatingSystemNotConform_u(unittest.TestCase):
    """
        testing class of the OperatingSystemNotConform

            attribute:
                operatingSystemNotConform: class to test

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

    def build_operatingSystemNotConform(self, readOnly: bool = False):
        return OperatingSystemNotConform(
            id=1,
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
            eventType="operatingSystemNotConform",
            event="operating system not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemNotConform",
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
            self.operatingSystemNotConform = self.build_operatingSystemNotConform()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemNotConform, OperatingSystemNotConform)
        assert isinstance(self.operatingSystemNotConform, OperatingSystemError)
        assert isinstance(self.operatingSystemNotConform, OperatingSystemEvent)
        assert isinstance(self.operatingSystemNotConform, SystemComponentNotConform)
        assert isinstance(self.operatingSystemNotConform, SystemComponentError)
        assert isinstance(self.operatingSystemNotConform, SystemComponentEvent)
        assert isinstance(self.operatingSystemNotConform, ClassNotConform)
        assert isinstance(self.operatingSystemNotConform, ClassError)
        assert isinstance(self.operatingSystemNotConform, ClassEvent)
        assert isinstance(self.operatingSystemNotConform, Error)
        assert isinstance(self.operatingSystemNotConform, Event)
        assert isinstance(self.operatingSystemNotConform, MainClass)
        assert isinstance(self.operatingSystemNotConform, Exception)

        assert self.operatingSystemNotConform.id == 1
        assert self.operatingSystemNotConform.targetOperatingSystemRelease == "11"
        assert self.operatingSystemNotConform.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemNotConform.targetComponentName == "test component"
        assert self.operatingSystemNotConform.targetComponentType == "graphicCard"
        assert self.operatingSystemNotConform.targetSystemId == 7
        assert self.operatingSystemNotConform.targetId == 42
        assert self.operatingSystemNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemNotConform.targetClassName == "TestTarget"
        assert self.operatingSystemNotConform.targetClassId == 10
        assert self.operatingSystemNotConform.targetClassCode == 256
        assert self.operatingSystemNotConform.eventType == "operatingSystemNotConform"
        assert self.operatingSystemNotConform.event == "operating system not conform"
        assert self.operatingSystemNotConform.classType == "OperatingSystemNotConform"
        assert self.operatingSystemNotConform.className == "OperatingSystemNotConform"
        assert self.operatingSystemNotConform.isConform == True

    def test_creation(self):
        defaultOperatingSystemNotConform = OperatingSystemNotConform()
        assert defaultOperatingSystemNotConform.id == 0
        assert defaultOperatingSystemNotConform.readOnly == True
        assert defaultOperatingSystemNotConform.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemNotConform.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemNotConform.targetComponentName == ""
        assert defaultOperatingSystemNotConform.targetComponentType == ""
        assert defaultOperatingSystemNotConform.targetSystemId == 0
        assert defaultOperatingSystemNotConform.targetId == 0
        assert defaultOperatingSystemNotConform.targetClassUuid == ""
        assert defaultOperatingSystemNotConform.targetClassName == ""
        assert defaultOperatingSystemNotConform.targetClassId == 0
        assert defaultOperatingSystemNotConform.targetClassCode == 0
        assert defaultOperatingSystemNotConform.eventType == "operatingSystemError"
        assert defaultOperatingSystemNotConform.event == "operating system not conform"
        assert defaultOperatingSystemNotConform.eventCode == 422
        assert defaultOperatingSystemNotConform.eventLevel == 3
        assert defaultOperatingSystemNotConform.classType == "OperatingSystemNotConform"
        assert defaultOperatingSystemNotConform.className == "OperatingSystemNotConform"
        assert defaultOperatingSystemNotConform.isConform == True

        with self.assertRaises(OperatingSystemNotConform):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(SystemComponentNotConform):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(ClassNotConform):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(Error):
            raise defaultOperatingSystemNotConform
        with self.assertRaises(Event):
            raise defaultOperatingSystemNotConform

        for attributeName, badValue in [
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
                OperatingSystemNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemNotConform.to_dict()
        createdOperatingSystemNotConform = OperatingSystemNotConform.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemNotConform, OperatingSystemNotConform)
        assert createdOperatingSystemNotConform == self.operatingSystemNotConform
        assert createdOperatingSystemNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemNotConform = OperatingSystemNotConform.__init_from_json__(self.operatingSystemNotConform.to_json())
        assert isinstance(createdOperatingSystemNotConform, OperatingSystemNotConform)
        assert createdOperatingSystemNotConform == self.operatingSystemNotConform

        with self.assertRaises(TypeError):
            OperatingSystemNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemNotConform = OperatingSystemNotConform.__init_from_bytes__(self.operatingSystemNotConform.to_bytes())
        assert isinstance(createdOperatingSystemNotConform, OperatingSystemNotConform)
        assert createdOperatingSystemNotConform == self.operatingSystemNotConform

        with self.assertRaises(TypeError):
            OperatingSystemNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.operatingSystemNotConform, attributeName, newValue)
            assert getattr(self.operatingSystemNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemNotConform, attributeName, badValue)
            assert getattr(self.operatingSystemNotConform, attributeName) == newValue

            self.operatingSystemNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemNotConform, attributeName, newValue)
            self.operatingSystemNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.operatingSystemNotConform, attributeName)
            setattr(self.operatingSystemNotConform, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemNotConform, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemNotConform.check_attributes_conformity() == False
            assert self.operatingSystemNotConform.isConform == False
            assert str(self.operatingSystemNotConform) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemNotConform, f"_{attributeName}", value)
            assert getattr(self.operatingSystemNotConform, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemNotConform.set_target_from_instance(source) == True
        assert self.operatingSystemNotConform.targetId == 55
        assert self.operatingSystemNotConform.targetClassUuid == source.uuid
        assert self.operatingSystemNotConform.targetClassName == source.className
        assert self.operatingSystemNotConform.targetClassId == 12
        assert self.operatingSystemNotConform.targetClassCode == 0x120
        assert self.operatingSystemNotConform.targetComponentName == source.componentName
        assert self.operatingSystemNotConform.targetComponentType == source.componentType
        assert self.operatingSystemNotConform.targetSystemId == source.systemId
        assert self.operatingSystemNotConform.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemNotConform.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemNotConform.set_target_from_instance(badSource) == False
        assert self.operatingSystemNotConform.targetId == 55

        source._componentName = 123
        assert self.operatingSystemNotConform.set_target_from_instance(source) == False

        self.operatingSystemNotConform.lock()
        assert self.operatingSystemNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemNotConform.set_target_from_component(source) == True
        assert self.operatingSystemNotConform.targetId == 55
        assert self.operatingSystemNotConform.targetClassUuid == source.uuid
        assert self.operatingSystemNotConform.targetClassName == source.className
        assert self.operatingSystemNotConform.targetClassId == 12
        assert self.operatingSystemNotConform.targetClassCode == 0x120
        assert self.operatingSystemNotConform.targetComponentName == source.componentName
        assert self.operatingSystemNotConform.targetComponentType == source.componentType
        assert self.operatingSystemNotConform.targetSystemId == source.systemId
        assert self.operatingSystemNotConform.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemNotConform.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemNotConform.set_target_from_component(badSource) == False
        assert self.operatingSystemNotConform.targetId == 55

        source._componentName = 123
        assert self.operatingSystemNotConform.set_target_from_component(source) == False

        self.operatingSystemNotConform.lock()
        assert self.operatingSystemNotConform.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemNotConform.update({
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
        assert self.operatingSystemNotConform.targetOperatingSystemRelease == "12"
        assert self.operatingSystemNotConform.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemNotConform.targetComponentName == "new component"
        assert self.operatingSystemNotConform.targetComponentType == "soundCard"
        assert self.operatingSystemNotConform.targetSystemId == 8
        assert self.operatingSystemNotConform.targetId == 43
        assert self.operatingSystemNotConform.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemNotConform.targetClassName == "NewTarget"
        assert self.operatingSystemNotConform.targetClassId == 11
        assert self.operatingSystemNotConform.targetClassCode == 257
        assert self.operatingSystemNotConform.description == "updated"

        assert self.operatingSystemNotConform.update({"unknownKey": 1}) == False
        assert self.operatingSystemNotConform.update("not_a_dict") == False
        assert self.operatingSystemNotConform.update({"readOnly": True}) == True
        assert self.operatingSystemNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemNotConform.to_dict()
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
        assert data["checksum"] == self.operatingSystemNotConform.checksum
        assert "checksum" not in self.operatingSystemNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemNotConform(readOnly=False)
        assert target.from_dict(self.operatingSystemNotConform.to_dict()) == True
        assert target == self.operatingSystemNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemNotConform)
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
        assert self.operatingSystemNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemNotConform.uuid == "restored-uuid"
        assert self.operatingSystemNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemNotConform.checksum
        assert self.operatingSystemNotConform.restore_identity({}) == False
        assert self.operatingSystemNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemNotConform.clone()
            assert clone.uuid != self.operatingSystemNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemNotConform = self.build_operatingSystemNotConform(readOnly=True)
        assert lockedOperatingSystemNotConform.unlock() == True
        assert lockedOperatingSystemNotConform.instanceVersion == 2
        assert lockedOperatingSystemNotConform.unlock() == False
        assert lockedOperatingSystemNotConform.instanceVersion == 2
