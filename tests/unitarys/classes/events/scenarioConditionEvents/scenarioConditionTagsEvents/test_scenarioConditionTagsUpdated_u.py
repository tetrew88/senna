"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionTagsUpdated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "scenarioConditionTagsEvent",
        "event": "scenario condition tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition tags updated event",
        "classDescription": "class contained all basic information/functinality of a scenario condition tags updated event"
    }
