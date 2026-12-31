"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionPriorityError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "scenarioConditionStateError",
        "event": "scenario condition priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario condition priority error",
        "classDescription": "class contained all basic information/functinality of a scenario condition priority error"
    }
