"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioDisabled
    target = ScenarioTarget()
    mothers = (ScenarioStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioStateEvent",
        "event": "scenario disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario disabled event",
        "classDescription": "class contained all basic information/functinality of a scenario disabled event"
    }
