"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerMetadataEvent
    target = ScenarioTriggerTarget()
    mothers = (ClassMetadataEvent, ScenarioTriggerEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioTriggerMetadataEvent",
        "event": "scenario trigger metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger metadata event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger metadata event"
    }
