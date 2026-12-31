"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedRegisterScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterScenario
    target = ScenarioTarget()
