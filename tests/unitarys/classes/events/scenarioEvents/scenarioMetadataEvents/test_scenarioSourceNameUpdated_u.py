"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioSourceNameUpdated
    target = ScenarioTarget()
    mothers = (ScenarioMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "scenarioMetadataEvent",
        "event": "scenario source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario source name updated event",
        "classDescription": "class contained all basic information/functinality of a scenario source name updated event"
    }
