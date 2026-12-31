"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionStateError
    target = ScenarioActionTarget()
    mothers = (ClassStateError, ScenarioActionError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioActionStateError",
        "event": "scenario action state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action state error",
        "classDescription": "class contained all basic information/functinality of all scenario action state error of the core"
    }
