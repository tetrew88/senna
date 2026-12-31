"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionTagsEvent
    target = ScenarioActionTarget()
    mothers = (ClassTagsEvent, ScenarioActionEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioActionTagsEvent",
        "event": "scenario action tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action tags event",
        "classDescription": "class contained all basic information/functinality of a scenario action tags event"
    }
