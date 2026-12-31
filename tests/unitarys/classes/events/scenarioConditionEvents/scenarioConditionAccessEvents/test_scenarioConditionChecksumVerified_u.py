"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionAccessEvents.scenarioConditionChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioConditionChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ScenarioConditionChecksumVerified
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioConditionAccessEvent",
        "event": "scenario condition checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition checksum verified event",
        "classDescription": "class contained all basic information/functinality of a scenario condition checksum verified event"
    }
