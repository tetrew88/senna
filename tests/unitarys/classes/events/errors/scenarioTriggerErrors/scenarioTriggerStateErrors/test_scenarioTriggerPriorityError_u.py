"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerPriorityError
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "scenarioTriggerStateError",
        "event": "scenario trigger priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario trigger priority error",
        "classDescription": "class contained all basic information/functinality of a scenario trigger priority error"
    }
