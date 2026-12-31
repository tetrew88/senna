"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerTagAdded
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "scenarioTriggerTagsEvent",
        "event": "scenario trigger tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger tag added event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger tag added event"
    }
