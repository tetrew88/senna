"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedCloneScenarioAction import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneScenarioAction_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneScenarioAction

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneScenarioAction
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleError",
        "event": "failed clone scenario action",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone scenario action error",
        "classDescription": "class contained all basic information/functinality of a failed clone scenario action error"
    }
