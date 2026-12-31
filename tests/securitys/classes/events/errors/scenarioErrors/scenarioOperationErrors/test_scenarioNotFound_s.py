"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioNotFound
    target = ScenarioTarget()
