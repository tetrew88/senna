"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.scenarioActionOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionOperationError
    target = ScenarioActionTarget()
