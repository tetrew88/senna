"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerExtraDataUpdated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "scenarioTriggerMetadataEvent",
        "event": "scenario trigger extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger extra data updated event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger extra data updated event"
    }
