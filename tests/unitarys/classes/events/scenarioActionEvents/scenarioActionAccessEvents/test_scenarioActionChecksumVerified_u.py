"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioActionChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ScenarioActionChecksumVerified
    target = ScenarioActionTarget()
    mothers = (ScenarioActionAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioActionAccessEvent",
        "event": "scenario action checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action checksum verified event",
        "classDescription": "class contained all basic information/functinality of a scenario action checksum verified event"
    }
