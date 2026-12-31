"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConformityChecked
    target = ScenarioTarget()
    mothers = (ScenarioStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioStateEvent",
        "event": "scenario conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario conformity checked event",
        "classDescription": "class contained all basic information/functinality of a scenario conformity checked event"
    }
