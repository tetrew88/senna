"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerSourceNameUpdated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "scenarioTriggerMetadataEvent",
        "event": "scenario trigger source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger source name updated event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger source name updated event"
    }
