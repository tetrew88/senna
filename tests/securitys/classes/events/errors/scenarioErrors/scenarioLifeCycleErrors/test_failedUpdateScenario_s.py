"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedUpdateScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenario
    target = ScenarioTarget()
