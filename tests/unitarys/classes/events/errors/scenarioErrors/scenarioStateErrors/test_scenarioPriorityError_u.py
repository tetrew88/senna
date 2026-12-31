"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioPriorityError
    target = ScenarioTarget()
    mothers = (ScenarioStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "scenarioStateError",
        "event": "scenario priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario priority error",
        "classDescription": "class contained all basic information/functinality of a scenario priority error"
    }
