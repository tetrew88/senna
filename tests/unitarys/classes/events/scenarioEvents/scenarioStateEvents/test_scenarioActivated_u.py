"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActivated
    target = ScenarioTarget()
    mothers = (ScenarioStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioStateEvent",
        "event": "scenario activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario activated event",
        "classDescription": "class contained all basic information/functinality of a scenario activated event"
    }
