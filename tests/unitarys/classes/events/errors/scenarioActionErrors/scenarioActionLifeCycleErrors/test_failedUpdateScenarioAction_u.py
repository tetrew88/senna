"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedUpdateScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleError",
        "event": "failed update scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario action error"
    }
