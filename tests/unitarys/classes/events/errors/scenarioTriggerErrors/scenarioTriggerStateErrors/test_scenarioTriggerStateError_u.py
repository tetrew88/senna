"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerStateError
    target = ScenarioTriggerTarget()
    mothers = (ClassStateError, ScenarioTriggerError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioTriggerStateError",
        "event": "scenario trigger state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger state error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger state error of the core"
    }
