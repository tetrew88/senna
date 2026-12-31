"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedUpdateScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenario
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioLifeCycleError",
        "event": "failed update scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario error"
    }
