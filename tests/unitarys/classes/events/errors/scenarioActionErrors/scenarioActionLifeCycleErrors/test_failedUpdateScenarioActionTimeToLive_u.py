"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedUpdateScenarioActionTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioActionTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioActionTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioActionTimeToLive
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleError",
        "event": "failed update scenario action time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario action time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario action time to live error"
    }
