"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioUnlocked
    target = ScenarioTarget()
    mothers = (ScenarioStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioStateEvent",
        "event": "scenario unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario unlocked event",
        "classDescription": "class contained all basic information/functinality of a scenario unlocked event"
    }
