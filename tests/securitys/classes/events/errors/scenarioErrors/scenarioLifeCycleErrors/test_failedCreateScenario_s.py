"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedCreateScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateScenario
    target = ScenarioTarget()
