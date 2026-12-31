"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionTagRemoved
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "scenarioConditionTagsEvent",
        "event": "scenario condition tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition tag removed event",
        "classDescription": "class contained all basic information/functinality of a scenario condition tag removed event"
    }
