"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioStateError
    target = ScenarioTarget()
    mothers = (ClassStateError, ScenarioError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioStateError",
        "event": "scenario state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario state error",
        "classDescription": "class contained all basic information/functinality of all scenario state error of the core"
    }
