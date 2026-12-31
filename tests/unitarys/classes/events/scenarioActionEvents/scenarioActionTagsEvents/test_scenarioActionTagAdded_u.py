"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionTagAdded
    target = ScenarioActionTarget()
    mothers = (ScenarioActionTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "scenarioActionTagsEvent",
        "event": "scenario action tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action tag added event",
        "classDescription": "class contained all basic information/functinality of a scenario action tag added event"
    }
