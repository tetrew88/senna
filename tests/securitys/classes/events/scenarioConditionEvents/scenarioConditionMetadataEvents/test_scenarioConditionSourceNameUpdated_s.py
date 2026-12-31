"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionSourceNameUpdated
    target = ScenarioConditionTarget()
