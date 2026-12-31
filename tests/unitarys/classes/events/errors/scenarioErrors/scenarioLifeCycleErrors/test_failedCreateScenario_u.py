"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedCreateScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateScenario
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioLifeCycleError",
        "event": "failed create scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create scenario error",
        "classDescription": "class contained all basic information/functinality of a failed create scenario error"
    }
