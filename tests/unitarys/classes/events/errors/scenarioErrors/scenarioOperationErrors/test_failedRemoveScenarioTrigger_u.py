"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveScenarioTrigger
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "removeTrigger",
        "eventType": "scenarioOperationError",
        "event": "failed remove scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed remove scenario trigger error"
    }
