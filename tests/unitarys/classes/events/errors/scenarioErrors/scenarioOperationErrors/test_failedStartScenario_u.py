"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedStartScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartScenario
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "start",
        "eventType": "scenarioOperationError",
        "event": "failed start scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start scenario error",
        "classDescription": "class contained all basic information/functinality of a failed start scenario error"
    }
