"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioStateChanged
    target = ScenarioTarget()
    mothers = (ScenarioStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioStateEvent",
        "event": "scenario state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario state changed event",
        "classDescription": "class contained all basic information/functinality of a scenario state changed event"
    }
