"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionIdentityUpdated
    target = ScenarioConditionTarget()
