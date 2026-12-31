"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionLocked
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action locked event",
        "classDescription": "class contained all basic information/functinality of a scenario action locked event"
    }
