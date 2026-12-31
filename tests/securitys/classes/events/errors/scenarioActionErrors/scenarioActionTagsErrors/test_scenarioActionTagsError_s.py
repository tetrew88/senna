"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.scenarioActionTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionTagsError
    target = ScenarioActionTarget()
