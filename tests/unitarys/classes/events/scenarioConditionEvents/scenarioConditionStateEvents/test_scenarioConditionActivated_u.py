"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionActivated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioConditionStateEvent",
        "event": "scenario condition activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition activated event",
        "classDescription": "class contained all basic information/functinality of a scenario condition activated event"
    }
