"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.scenarioActionExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionExpiredError
    target = ScenarioActionTarget()
