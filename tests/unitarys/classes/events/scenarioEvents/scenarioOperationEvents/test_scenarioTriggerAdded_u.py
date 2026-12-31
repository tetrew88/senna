"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioTriggerAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerAdded
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioTriggerName": "",
        "scenarioOperation": "addTrigger",
        "eventType": "scenarioOperationEvent",
        "event": "scenario trigger added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger added event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger added event"
    }
