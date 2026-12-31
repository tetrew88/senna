"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.scenarioConditionMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionMetadataError
    target = ScenarioConditionTarget()
