"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.failedCheckScenarioConditionChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioConditionChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioConditionChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioConditionChecksum
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioConditionAccessError",
        "event": "failed check scenario condition checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario condition checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario condition checksum error"
    }
