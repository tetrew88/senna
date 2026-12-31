"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTagsEvent
    target = ScenarioTarget()
    mothers = (ClassTagsEvent, ScenarioEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioTagsEvent",
        "event": "scenario tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario tags event",
        "classDescription": "class contained all basic information/functinality of a scenario tags event"
    }
