"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerIdentityUpdated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "scenarioTriggerMetadataEvent",
        "event": "scenario trigger identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger identity updated event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger identity updated event"
    }
