"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionUnlocked
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action unlocked event",
        "classDescription": "class contained all basic information/functinality of a scenario action unlocked event"
    }
