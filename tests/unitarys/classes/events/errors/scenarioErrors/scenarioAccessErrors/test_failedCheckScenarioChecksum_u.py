"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.failedCheckScenarioChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioChecksum
    target = ScenarioTarget()
    mothers = (ScenarioAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioAccessError",
        "event": "failed check scenario checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario checksum error"
    }
