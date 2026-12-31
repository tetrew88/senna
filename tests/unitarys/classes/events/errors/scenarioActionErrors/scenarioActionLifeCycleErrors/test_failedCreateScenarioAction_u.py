"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedCreateScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleError",
        "event": "failed create scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed create scenario action error"
    }
