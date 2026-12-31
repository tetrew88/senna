"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.scenarioMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMetadataError
    target = ScenarioTarget()
