"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionSourceNameUpdated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "scenarioConditionMetadataEvent",
        "event": "scenario condition source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition source name updated event",
        "classDescription": "class contained all basic information/functinality of a scenario condition source name updated event"
    }
