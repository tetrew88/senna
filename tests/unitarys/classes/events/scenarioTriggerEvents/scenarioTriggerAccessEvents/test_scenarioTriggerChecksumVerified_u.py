"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioTriggerChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ScenarioTriggerChecksumVerified
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioTriggerAccessEvent",
        "event": "scenario trigger checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger checksum verified event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger checksum verified event"
    }
