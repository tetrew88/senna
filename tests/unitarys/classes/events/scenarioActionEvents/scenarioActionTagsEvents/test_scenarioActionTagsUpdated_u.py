"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionTagsUpdated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "scenarioActionTagsEvent",
        "event": "scenario action tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action tags updated event",
        "classDescription": "class contained all basic information/functinality of a scenario action tags updated event"
    }
