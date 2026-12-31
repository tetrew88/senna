"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionMetadataEvent
    target = ScenarioActionTarget()
    mothers = (ClassMetadataEvent, ScenarioActionEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioActionMetadataEvent",
        "event": "scenario action metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action metadata event",
        "classDescription": "class contained all basic information/functinality of a scenario action metadata event"
    }
