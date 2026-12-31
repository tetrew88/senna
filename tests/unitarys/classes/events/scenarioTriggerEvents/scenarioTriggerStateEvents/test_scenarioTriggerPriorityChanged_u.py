"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerPriorityChanged
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger priority changed event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger priority changed event"
    }
