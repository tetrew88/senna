"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerActivated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger activated event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger activated event"
    }
