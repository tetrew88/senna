"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioError
    target = ScenarioTarget()
