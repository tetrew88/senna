"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioOperationError
    target = ScenarioTarget()
