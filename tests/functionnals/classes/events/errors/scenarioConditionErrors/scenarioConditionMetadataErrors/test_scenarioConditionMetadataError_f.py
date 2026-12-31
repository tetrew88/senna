"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.scenarioConditionMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionMetadataError
    target = ScenarioConditionTarget()
