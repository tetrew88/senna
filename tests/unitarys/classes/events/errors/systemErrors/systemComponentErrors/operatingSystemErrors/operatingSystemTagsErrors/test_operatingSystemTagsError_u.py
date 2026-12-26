"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.operatingSystemTagsError import *

class Test_operatingSystemTagsError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemTagsError

            attribute:
                operatingSystemTagsError: class to test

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

    def build_operatingSystemTagsError(self, readOnly: bool = False):
        return OperatingSystemTagsError(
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
            eventType="operatingSystemTagsError",
            event="operating system tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagsError",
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
            self.operatingSystemTagsError = self.build_operatingSystemTagsError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemTagsError, OperatingSystemTagsError)
        assert isinstance(self.operatingSystemTagsError, OperatingSystemError)
        assert isinstance(self.operatingSystemTagsError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemTagsError, SystemComponentTagsError)
        assert isinstance(self.operatingSystemTagsError, SystemComponentError)
        assert isinstance(self.operatingSystemTagsError, SystemComponentEvent)
        assert isinstance(self.operatingSystemTagsError, ClassTagsError)
        assert isinstance(self.operatingSystemTagsError, ClassTagsEvent)
        assert isinstance(self.operatingSystemTagsError, ClassError)
        assert isinstance(self.operatingSystemTagsError, ClassEvent)
        assert isinstance(self.operatingSystemTagsError, Error)
        assert isinstance(self.operatingSystemTagsError, Event)
        assert isinstance(self.operatingSystemTagsError, MainClass)
        assert isinstance(self.operatingSystemTagsError, Exception)

        assert self.operatingSystemTagsError.id == 1
        assert self.operatingSystemTagsError.tagAction == "added"
        assert self.operatingSystemTagsError.targetTag == "office"
        assert self.operatingSystemTagsError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemTagsError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemTagsError.targetComponentName == "test component"
        assert self.operatingSystemTagsError.targetComponentType == "graphicCard"
        assert self.operatingSystemTagsError.targetSystemId == 7
        assert self.operatingSystemTagsError.targetId == 42
        assert self.operatingSystemTagsError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemTagsError.targetClassName == "TestTarget"
        assert self.operatingSystemTagsError.targetClassId == 10
        assert self.operatingSystemTagsError.targetClassCode == 256
        assert self.operatingSystemTagsError.eventType == "operatingSystemTagsError"
        assert self.operatingSystemTagsError.event == "operating system tags error"
        assert self.operatingSystemTagsError.classType == "OperatingSystemTagsError"
        assert self.operatingSystemTagsError.className == "OperatingSystemTagsError"
        assert self.operatingSystemTagsError.isConform == True

    def test_creation(self):
        defaultOperatingSystemTagsError = OperatingSystemTagsError()
        assert defaultOperatingSystemTagsError.id == 0
        assert defaultOperatingSystemTagsError.readOnly == True
        assert defaultOperatingSystemTagsError.tagAction == ""
        assert defaultOperatingSystemTagsError.targetTag == ""
        assert defaultOperatingSystemTagsError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemTagsError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemTagsError.targetComponentName == ""
        assert defaultOperatingSystemTagsError.targetComponentType == ""
        assert defaultOperatingSystemTagsError.targetSystemId == 0
        assert defaultOperatingSystemTagsError.targetId == 0
        assert defaultOperatingSystemTagsError.targetClassUuid == ""
        assert defaultOperatingSystemTagsError.targetClassName == ""
        assert defaultOperatingSystemTagsError.targetClassId == 0
        assert defaultOperatingSystemTagsError.targetClassCode == 0
        assert defaultOperatingSystemTagsError.eventType == "operatingSystemTagsError"
        assert defaultOperatingSystemTagsError.event == "operating system tags error"
        assert defaultOperatingSystemTagsError.eventCode == 500
        assert defaultOperatingSystemTagsError.eventLevel == 2
        assert defaultOperatingSystemTagsError.classType == "OperatingSystemTagsError"
        assert defaultOperatingSystemTagsError.className == "OperatingSystemTagsError"
        assert defaultOperatingSystemTagsError.isConform == True

        with self.assertRaises(OperatingSystemTagsError):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(SystemComponentTagsError):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(ClassTagsError):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(ClassTagsEvent):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(Error):
            raise defaultOperatingSystemTagsError
        with self.assertRaises(Event):
            raise defaultOperatingSystemTagsError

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
                OperatingSystemTagsError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemTagsError.to_dict()
        createdOperatingSystemTagsError = OperatingSystemTagsError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemTagsError, OperatingSystemTagsError)
        assert createdOperatingSystemTagsError == self.operatingSystemTagsError
        assert createdOperatingSystemTagsError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemTagsError = OperatingSystemTagsError.__init_from_json__(self.operatingSystemTagsError.to_json())
        assert isinstance(createdOperatingSystemTagsError, OperatingSystemTagsError)
        assert createdOperatingSystemTagsError == self.operatingSystemTagsError

        with self.assertRaises(TypeError):
            OperatingSystemTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemTagsError = OperatingSystemTagsError.__init_from_bytes__(self.operatingSystemTagsError.to_bytes())
        assert isinstance(createdOperatingSystemTagsError, OperatingSystemTagsError)
        assert createdOperatingSystemTagsError == self.operatingSystemTagsError

        with self.assertRaises(TypeError):
            OperatingSystemTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTagsError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemTagsError, attributeName, newValue)
            assert getattr(self.operatingSystemTagsError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemTagsError, attributeName, badValue)
            assert getattr(self.operatingSystemTagsError, attributeName) == newValue

            self.operatingSystemTagsError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemTagsError, attributeName, newValue)
            self.operatingSystemTagsError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemTagsError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemTagsError, attributeName)
            setattr(self.operatingSystemTagsError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemTagsError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemTagsError.check_attributes_conformity() == False
            assert self.operatingSystemTagsError.isConform == False
            assert str(self.operatingSystemTagsError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemTagsError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemTagsError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemTagsError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemTagsError.set_target_from_instance(source) == True
        assert self.operatingSystemTagsError.targetId == 55
        assert self.operatingSystemTagsError.targetClassUuid == source.uuid
        assert self.operatingSystemTagsError.targetClassName == source.className
        assert self.operatingSystemTagsError.targetClassId == 12
        assert self.operatingSystemTagsError.targetClassCode == 0x120
        assert self.operatingSystemTagsError.targetComponentName == source.componentName
        assert self.operatingSystemTagsError.targetComponentType == source.componentType
        assert self.operatingSystemTagsError.targetSystemId == source.systemId
        assert self.operatingSystemTagsError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagsError.set_target_from_instance(badSource) == False
        assert self.operatingSystemTagsError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagsError.set_target_from_instance(source) == False

        self.operatingSystemTagsError.lock()
        assert self.operatingSystemTagsError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemTagsError.set_target_from_component(source) == True
        assert self.operatingSystemTagsError.targetId == 55
        assert self.operatingSystemTagsError.targetClassUuid == source.uuid
        assert self.operatingSystemTagsError.targetClassName == source.className
        assert self.operatingSystemTagsError.targetClassId == 12
        assert self.operatingSystemTagsError.targetClassCode == 0x120
        assert self.operatingSystemTagsError.targetComponentName == source.componentName
        assert self.operatingSystemTagsError.targetComponentType == source.componentType
        assert self.operatingSystemTagsError.targetSystemId == source.systemId
        assert self.operatingSystemTagsError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTagsError.set_target_from_component(badSource) == False
        assert self.operatingSystemTagsError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTagsError.set_target_from_component(source) == False

        self.operatingSystemTagsError.lock()
        assert self.operatingSystemTagsError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemTagsError.update({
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
        assert self.operatingSystemTagsError.tagAction == "removed"
        assert self.operatingSystemTagsError.targetTag == "home"
        assert self.operatingSystemTagsError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemTagsError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemTagsError.targetComponentName == "new component"
        assert self.operatingSystemTagsError.targetComponentType == "soundCard"
        assert self.operatingSystemTagsError.targetSystemId == 8
        assert self.operatingSystemTagsError.targetId == 43
        assert self.operatingSystemTagsError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemTagsError.targetClassName == "NewTarget"
        assert self.operatingSystemTagsError.targetClassId == 11
        assert self.operatingSystemTagsError.targetClassCode == 257
        assert self.operatingSystemTagsError.description == "updated"

        assert self.operatingSystemTagsError.update({"unknownKey": 1}) == False
        assert self.operatingSystemTagsError.update("not_a_dict") == False
        assert self.operatingSystemTagsError.update({"readOnly": True}) == True
        assert self.operatingSystemTagsError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemTagsError.to_dict()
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
        assert data["checksum"] == self.operatingSystemTagsError.checksum
        assert "checksum" not in self.operatingSystemTagsError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemTagsError(readOnly=False)
        assert target.from_dict(self.operatingSystemTagsError.to_dict()) == True
        assert target == self.operatingSystemTagsError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemTagsError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemTagsError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemTagsError)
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
        assert self.operatingSystemTagsError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemTagsError.uuid == "restored-uuid"
        assert self.operatingSystemTagsError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemTagsError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemTagsError.checksum
        assert self.operatingSystemTagsError.restore_identity({}) == False
        assert self.operatingSystemTagsError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemTagsError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemTagsError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemTagsError.clone()
            assert clone.uuid != self.operatingSystemTagsError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemTagsError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemTagsError = self.build_operatingSystemTagsError(readOnly=True)
        assert lockedOperatingSystemTagsError.unlock() == True
        assert lockedOperatingSystemTagsError.instanceVersion == 2
        assert lockedOperatingSystemTagsError.unlock() == False
        assert lockedOperatingSystemTagsError.instanceVersion == 2
