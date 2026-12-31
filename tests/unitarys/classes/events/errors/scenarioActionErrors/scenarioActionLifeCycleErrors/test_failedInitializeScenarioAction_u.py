"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedInitializeScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleError",
        "event": "failed initialize scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed initialize scenario action error"
    }
