"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionStateEvent
    target = ScenarioActionTarget()
    mothers = (ClassStateEvent, ScenarioActionEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action state event",
        "classDescription": "class contained all basic information/functinality of a scenario action state event"
    }
