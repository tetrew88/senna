"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerStateEvent
    target = ScenarioTriggerTarget()
    mothers = (ClassStateEvent, ScenarioTriggerEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger state event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger state event"
    }
