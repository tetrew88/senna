"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionActivated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action activated event",
        "classDescription": "class contained all basic information/functinality of a scenario action activated event"
    }
