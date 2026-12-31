"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedExecuteScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedExecuteScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedExecuteScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedExecuteScenario
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "execute",
        "eventType": "scenarioOperationError",
        "event": "failed execute scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed execute scenario error",
        "classDescription": "class contained all basic information/functinality of a failed execute scenario error"
    }
