"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioAlreadyExists
    target = ScenarioTarget()
