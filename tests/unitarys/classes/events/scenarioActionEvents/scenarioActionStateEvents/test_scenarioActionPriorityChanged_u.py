"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionPriorityChanged
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action priority changed event",
        "classDescription": "class contained all basic information/functinality of a scenario action priority changed event"
    }
