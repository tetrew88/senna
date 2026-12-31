"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedInitializeScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeScenario
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioLifeCycleError",
        "event": "failed initialize scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize scenario error",
        "classDescription": "class contained all basic information/functinality of a failed initialize scenario error"
    }
