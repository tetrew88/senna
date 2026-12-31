"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionStateEvent
    target = ScenarioConditionTarget()
    mothers = (ClassStateEvent, ScenarioConditionEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition state event",
        "classDescription": "class contained all basic information/functinality of a scenario condition state event"
    }
