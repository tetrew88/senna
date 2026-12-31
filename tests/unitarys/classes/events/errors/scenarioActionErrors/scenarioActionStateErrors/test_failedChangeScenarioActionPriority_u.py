"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedChangeScenarioActionPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioActionPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioActionPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioActionPriority
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioActionStateError",
        "event": "failed change scenario action priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario action priority error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario action priority error"
    }
