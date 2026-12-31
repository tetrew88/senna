"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionReadOnlyError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioConditionStateError",
        "event": "scenario condition read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario condition read only error",
        "classDescription": "class contained all basic information/functinality of a scenario condition read only error"
    }
