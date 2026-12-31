"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioStateEvent
    target = ScenarioTarget()
    mothers = (ClassStateEvent, ScenarioEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioStateEvent",
        "event": "scenario state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario state event",
        "classDescription": "class contained all basic information/functinality of a scenario state event"
    }
