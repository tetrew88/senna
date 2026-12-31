"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerConformityChecked
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioTriggerStateEvent",
        "event": "scenario trigger conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger conformity checked event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger conformity checked event"
    }
