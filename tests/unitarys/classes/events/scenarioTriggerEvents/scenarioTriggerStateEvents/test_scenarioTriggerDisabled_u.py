"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerDisabled
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger disabled event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger disabled event"
    }
