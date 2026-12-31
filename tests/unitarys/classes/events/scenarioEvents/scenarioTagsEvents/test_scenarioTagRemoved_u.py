"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTagRemoved
    target = ScenarioTarget()
    mothers = (ScenarioTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "scenarioTagsEvent",
        "event": "scenario tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario tag removed event",
        "classDescription": "class contained all basic information/functinality of a scenario tag removed event"
    }
