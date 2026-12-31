"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerUnlocked
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger unlocked event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger unlocked event"
    }
