"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.scenarioTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTagsError
    target = ScenarioTarget()
