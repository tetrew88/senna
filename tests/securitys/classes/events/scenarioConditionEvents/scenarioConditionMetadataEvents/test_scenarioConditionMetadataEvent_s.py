"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionMetadataEvent
    target = ScenarioConditionTarget()
