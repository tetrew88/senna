"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.scenarioActionOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionOperationError
    target = ScenarioActionTarget()
