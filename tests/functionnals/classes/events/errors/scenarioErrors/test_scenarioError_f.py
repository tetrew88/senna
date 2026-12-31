"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioError
    target = ScenarioTarget()
