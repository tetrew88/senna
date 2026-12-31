"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerMetadataEvent
    target = ScenarioTriggerTarget()
