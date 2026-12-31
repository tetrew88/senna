"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedCheckScenarios import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckScenarios_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckScenarios

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckScenarios
    target = ScenarioMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, ScenarioMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "scenarioMonitorOperationError",
        "event": "failed check scenarios",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check scenarios error",
        "classDescription": "class contained all basic information/functinality of a failed check scenarios error"
    }
