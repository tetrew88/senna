"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.failedCheckScenarioMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarioMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarioMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarioMonitorChecksum
    target = ScenarioMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, ScenarioMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "scenarioMonitorAccessError",
        "event": "failed check scenario monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenario monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check scenario monitor checksum error"
    }
