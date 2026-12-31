"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionConformityChecked
    target = ScenarioActionTarget()
    mothers = (ScenarioActionStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioActionStateEvent",
        "event": "scenario action conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action conformity checked event",
        "classDescription": "class contained all basic information/functinality of a scenario action conformity checked event"
    }
