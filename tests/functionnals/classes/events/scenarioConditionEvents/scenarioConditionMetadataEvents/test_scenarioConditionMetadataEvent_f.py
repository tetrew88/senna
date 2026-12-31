"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionMetadataEvent
    target = ScenarioConditionTarget()
