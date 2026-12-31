"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioPriorityChanged
    target = ScenarioTarget()
    mothers = (ScenarioStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "scenarioStateEvent",
        "event": "scenario priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario priority changed event",
        "classDescription": "class contained all basic information/functinality of a scenario priority changed event"
    }
