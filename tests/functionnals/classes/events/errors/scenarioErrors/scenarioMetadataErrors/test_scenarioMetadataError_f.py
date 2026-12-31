"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.scenarioMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMetadataError
    target = ScenarioTarget()
