"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionTagRemoved
    target = ScenarioActionTarget()
    mothers = (ScenarioActionTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "scenarioActionTagsEvent",
        "event": "scenario action tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action tag removed event",
        "classDescription": "class contained all basic information/functinality of a scenario action tag removed event"
    }
