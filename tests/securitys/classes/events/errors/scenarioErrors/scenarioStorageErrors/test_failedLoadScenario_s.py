"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedLoadScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadScenario
    target = ScenarioTarget()
