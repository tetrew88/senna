"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerLocked
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger locked event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger locked event"
    }
