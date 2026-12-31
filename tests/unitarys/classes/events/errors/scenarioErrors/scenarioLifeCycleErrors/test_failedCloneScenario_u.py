"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedCloneScenario import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneScenario_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneScenario

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneScenario
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioLifeCycleError",
        "event": "failed clone scenario",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone scenario error",
        "classDescription": "class contained all basic information/functinality of a failed clone scenario error"
    }
