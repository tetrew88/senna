"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionLockedError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioConditionStateError",
        "event": "scenario condition locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of scenario condition locked error",
        "classDescription": "class contained all basic information/functinality of a scenario condition locked error"
    }
