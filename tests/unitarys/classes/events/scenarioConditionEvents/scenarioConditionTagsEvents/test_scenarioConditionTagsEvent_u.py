"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionTagsEvent
    target = ScenarioConditionTarget()
    mothers = (ClassTagsEvent, ScenarioConditionEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioConditionTagsEvent",
        "event": "scenario condition tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition tags event",
        "classDescription": "class contained all basic information/functinality of a scenario condition tags event"
    }
