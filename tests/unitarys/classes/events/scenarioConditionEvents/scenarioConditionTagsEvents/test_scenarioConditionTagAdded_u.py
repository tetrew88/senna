"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionTagAdded
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "scenarioConditionTagsEvent",
        "event": "scenario condition tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition tag added event",
        "classDescription": "class contained all basic information/functinality of a scenario condition tag added event"
    }
