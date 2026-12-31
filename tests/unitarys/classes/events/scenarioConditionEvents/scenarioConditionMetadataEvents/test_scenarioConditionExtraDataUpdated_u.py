"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionExtraDataUpdated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "scenarioConditionMetadataEvent",
        "event": "scenario condition extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition extra data updated event",
        "classDescription": "class contained all basic information/functinality of a scenario condition extra data updated event"
    }
