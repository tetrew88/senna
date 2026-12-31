"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioLocked
    target = ScenarioTarget()
    mothers = (ScenarioStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioStateEvent",
        "event": "scenario locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario locked event",
        "classDescription": "class contained all basic information/functinality of a scenario locked event"
    }
