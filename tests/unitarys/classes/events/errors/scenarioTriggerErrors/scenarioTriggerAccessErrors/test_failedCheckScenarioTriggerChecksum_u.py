"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.failedCheckScenarioTriggerChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioTriggerChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioTriggerChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioTriggerChecksum
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioTriggerAccessError",
        "event": "failed check scenario trigger checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario trigger checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario trigger checksum error"
    }
