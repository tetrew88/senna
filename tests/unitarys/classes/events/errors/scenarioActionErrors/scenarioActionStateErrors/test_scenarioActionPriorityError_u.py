"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionPriorityError
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "scenarioActionStateError",
        "event": "scenario action priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario action priority error",
        "classDescription": "class contained all basic information/functinality of a scenario action priority error"
    }
