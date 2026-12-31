"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionStateChanged
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action state changed event",
        "classDescription": "class contained all basic information/functinality of a scenario action state changed event"
    }
