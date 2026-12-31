"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedUpdateScenarioTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTimeToLive
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleError,)
    defaultValues = {
        "eventType": "scenarioLifeCycleError",
        "event": "failed update scenario time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario time to live error"
    }
