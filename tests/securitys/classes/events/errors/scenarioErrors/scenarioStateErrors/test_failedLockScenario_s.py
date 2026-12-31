"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedLockScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockScenario
    target = ScenarioTarget()
