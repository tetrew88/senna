"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionExtraDataUpdated
    target = ScenarioConditionTarget()
