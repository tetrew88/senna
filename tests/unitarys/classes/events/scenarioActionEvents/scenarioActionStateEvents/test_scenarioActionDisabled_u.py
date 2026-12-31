"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionDisabled
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action disabled event",
        "classDescription": "class contained all basic information/functinality of a scenario action disabled event"
    }
