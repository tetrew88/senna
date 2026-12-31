"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerDescriptionUpdated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "scenarioTriggerMetadataEvent",
        "event": "scenario trigger description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger description updated event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger description updated event"
    }
