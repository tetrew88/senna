"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioTrigger import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddScenarioTrigger_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddScenarioTrigger

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddScenarioTrigger
    target = ScenarioTarget()
    mothers = (ScenarioOperationError,)
    defaultValues = {
        "scenarioOperation": "addTrigger",
        "eventType": "scenarioOperationError",
        "event": "failed add scenario trigger",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add scenario trigger error",
        "classDescription": "class contained all basic information/functinality of a failed add scenario trigger error"
    }
