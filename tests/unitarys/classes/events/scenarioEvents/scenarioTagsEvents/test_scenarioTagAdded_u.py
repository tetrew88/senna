"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTagAdded
    target = ScenarioTarget()
    mothers = (ScenarioTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "scenarioTagsEvent",
        "event": "scenario tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario tag added event",
        "classDescription": "class contained all basic information/functinality of a scenario tag added event"
    }
