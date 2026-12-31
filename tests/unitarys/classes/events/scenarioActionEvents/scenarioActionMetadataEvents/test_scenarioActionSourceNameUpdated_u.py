"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionSourceNameUpdated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "scenarioActionMetadataEvent",
        "event": "scenario action source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action source name updated event",
        "classDescription": "class contained all basic information/functinality of a scenario action source name updated event"
    }
