"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.scenarioActionMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionMetadataError
    target = ScenarioActionTarget()
