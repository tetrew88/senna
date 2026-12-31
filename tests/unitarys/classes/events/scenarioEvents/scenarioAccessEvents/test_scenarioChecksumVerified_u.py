"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioAccessEvents.scenarioChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ScenarioChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ScenarioChecksumVerified
    target = ScenarioTarget()
    mothers = (ScenarioAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioAccessEvent",
        "event": "scenario checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario checksum verified event",
        "classDescription": "class contained all basic information/functinality of a scenario checksum verified event"
    }
