"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.scenarioConditionStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionStateError
    target = ScenarioConditionTarget()
    mothers = (ClassStateError, ScenarioConditionError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioConditionStateError",
        "event": "scenario condition state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition state error",
        "classDescription": "class contained all basic information/functinality of all scenario condition state error of the core"
    }
