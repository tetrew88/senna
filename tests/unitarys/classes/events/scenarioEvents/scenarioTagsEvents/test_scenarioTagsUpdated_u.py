"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTagsUpdated
    target = ScenarioTarget()
    mothers = (ScenarioTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "scenarioTagsEvent",
        "event": "scenario tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario tags updated event",
        "classDescription": "class contained all basic information/functinality of a scenario tags updated event"
    }
