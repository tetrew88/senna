"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerStateChanged
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger state changed event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger state changed event"
    }
