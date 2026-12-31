"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.scenarioActionLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionLifeCycleError
    target = ScenarioActionTarget()
