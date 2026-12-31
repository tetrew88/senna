"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.failedCheckScenarioActionChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioActionChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioActionChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioActionChecksum
    target = ScenarioActionTarget()
    mothers = (ScenarioActionAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioActionAccessError",
        "event": "failed check scenario action checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario action checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario action checksum error"
    }
