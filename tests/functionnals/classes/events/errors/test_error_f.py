"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.error import *

class Test_error_f(unittest.TestCase):
    """
        functional testing class of the Error

            test scenarios:
                1. Error lifecycle (creation -> update -> treat -> untreat -> lock -> unlock)
                2. Exception raising & hierarchical catching behavior (Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 201,
            "eventId": 9001,
            "eventType": "systemError",
            "event": "Database connection timeout",
            "subEvent": "dbTimeoutError",
            "eventCode": 504,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "Error",
            "description": "Critical database timeout error",
            "extraData": {"host": "10.0.0.12", "port": 5432, "retry": 3},
            "classId": 30,
            "classLevel": 3,
            "classCode": 0x504,
            "className": "DatabaseTimeoutError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Database error class",
            "tags": ["error", "database", "critical"],
            "sourceName": "db_service",
            "timeToLive": 600,
            "priority": 3
        }

    def test_scenario_error_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = Error(**self.baseData)
            assert err.isConform == True
            assert err.id == 201
            assert err.eventId == 9001
            assert err.processed == False

            # Acquittement / traitement de l'erreur par un gestionnaire d'incidents
            assert err.treat() == True
            assert err.processed == True
            assert err.instanceVersion == 2

            # Réouverture de l'erreur (untreat) si le problème persiste
            assert err.untreat() == True
            assert err.processed == False
            assert err.instanceVersion == 3

        # Escalade de l'erreur via update()
        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({
                "eventLevel": 3,
                "eventCode": 500,
                "subEvent": "dbFatalError",
                "processed": True
            }) == True
            assert err.eventLevel == 3
            assert err.eventCode == 500
            assert err.subEvent == "dbFatalError"
            assert err.processed == True

        # Verrouillage (readOnly) pour archivage d'audit
        assert err.lock() == True
        assert err.untreat() == False
        assert err.treat() == False
        assert err.update({"eventLevel": 1}) == False

        with self.assertRaises(PermissionError):
            err.processed = False

        # Déverrouillage puis reprise du contrôle
        assert err.unlock() == True
        assert err.untreat() == True
        assert err.processed == False

    def test_scenario_exception_raising_and_catching(self):
        err = Error(**self.baseData)

        # 1. Capture ciblée via Error
        try:
            raise err
        except Error as caughtError:
            assert caughtError.id == 201
            assert caughtError.eventId == 9001
            assert caughtError.event == "Database connection timeout"
            assert caughtError.args == ("Database connection timeout",)
            assert "event: Database connection timeout" in str(caughtError)

        # 2. Capture polymorphique via Event
        with self.assertRaises(Event):
            raise err

        # 3. Capture générique via Exception
        with self.assertRaises(Exception):
            raise err

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceErr = Error(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        assert isinstance(exportedDict, dict)
        assert isinstance(exportedJson, str)
        assert isinstance(exportedBytes, bytes)

        # Reconstruction via méthodes statiques (__init_from_*)
        fromDictErr = Error.__init_from_dict__(exportedDict)
        fromJsonErr = Error.__init_from_json__(exportedJson)
        fromBytesErr = Error.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, Error)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceErr.id
            assert reconstructed.eventId == sourceErr.eventId
            assert reconstructed.eventType == sourceErr.eventType
            assert reconstructed.event == sourceErr.event
            assert reconstructed.eventDatetimeIsoFormat == sourceErr.eventDatetimeIsoFormat

        # Hydratation d'une instance existante via from_bytes
        targetErr = Error(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = Error(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = Error(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        # Altération du code d'erreur ou du statut en transit
        tamperedDict = transmittedDict.copy()
        tamperedDict["eventCode"] = 200
        tamperedErr = Error(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = Error(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr.id == original.id
            assert cloneErr.eventId == original.eventId
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        # Traitement du clone et extraction des différences
        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.treat()
            cloneErr.eventCode = 500

            differences = original.diff(cloneErr)
            assert "processed" in differences
            assert differences["processed"] == {"old": False, "new": True}
            assert "eventCode" in differences
            assert differences["eventCode"] == {"old": 504, "new": 500}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return Error(
            eventId=1,
            eventType="error_identity",
            event="error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="Error_identity",
            description="instance of error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="Error_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all error of the core_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_scenario_transmission_then_clone(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()

        received = source

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = Error.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = Error.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = Error(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
