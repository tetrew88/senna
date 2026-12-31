"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.scenarioActionMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionMetadataError
    target = ScenarioActionTarget()
